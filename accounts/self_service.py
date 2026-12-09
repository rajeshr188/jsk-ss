import logging
import secrets
from datetime import timedelta

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.mail import EmailMessage
from django.core.validators import validate_email
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.urls import reverse
from django.utils import timezone
from django.utils.crypto import constant_time_compare
from django.views.decorators.debug import sensitive_variables

from schemes.models import Customer
from schemes.selectors import get_public_scheme_plans
from schemes.services import create_customer

from .models import CustomerRegistration, CustomerRegistrationAttempt, CustomUser, SelfServiceRegistration
from .services import _customer_mobile_exists, _identity_digest, _token_digest, lock_registration_identity

logger = logging.getLogger(__name__)
SESSION_KEY = "self_service_registration"
RECOVERY_MESSAGE = "Use your existing sign-in, password reset or showroom setup link if you have already requested access."


def selected_plan(plan_id):
    if plan_id and settings.CUSTOMER_ENROLMENT_REQUESTS_ENABLED:
        return get_public_scheme_plans().filter(pk=plan_id).first()
    return None


def enrolment_destination(plan_id):
    plan = selected_plan(plan_id)
    if plan is not None:
        return reverse("schemes:scheme_enrolment_request_create", args=[plan.pk])
    return reverse("pricing")


def _identity_is_reserved(email, mobile=None):
    registration_filter = Q(email__iexact=email)
    if mobile:
        registration_filter |= Q(mobile_number=mobile)
    return (
        CustomUser.objects.filter(email__iexact=email).exists()
        or Customer.objects.filter(email__iexact=email).exists()
        or (mobile and _customer_mobile_exists(mobile))
        or CustomerRegistration.objects.filter(registration_filter).filter(
            Q(status=CustomerRegistration.Status.AWAITING_OWNER_APPROVAL)
            | Q(
                status=CustomerRegistration.Status.PENDING_EMAIL_VERIFICATION,
                email_verification_expires_at__gt=timezone.now(),
            )
        ).exists()
    )


@transaction.atomic
def start_registration(*, email, plan_id, source_ip, google_subject="", google_verified=False):
    email = email.strip().lower()
    validate_email(email)
    email_digest = _identity_digest(email)
    source_digest = _identity_digest(source_ip or "unknown")
    now = timezone.now()
    SelfServiceRegistration.objects.filter(expires_at__lte=now, customer_user__isnull=True).delete()
    lock_registration_identity(f"email:{email_digest}", f"source:{source_digest}")
    CustomerRegistrationAttempt.objects.filter(
        attempted_at__lt=now - timedelta(hours=settings.PUBLIC_REGISTRATION_ATTEMPT_RETENTION_HOURS),
    ).delete()
    attempts = CustomerRegistrationAttempt.objects.filter(attempted_at__gte=now - timedelta(hours=1))
    limit = settings.PUBLIC_REGISTRATION_ATTEMPTS_PER_HOUR
    if (
        attempts.filter(email_digest=email_digest).count() >= limit
        or attempts.filter(source_ip_digest=source_digest).count() >= limit
    ):
        return None, None

    reserved = _identity_is_reserved(email) or (
        google_subject and SocialAccount.objects.filter(provider="google", uid=google_subject).exists()
    )
    CustomerRegistrationAttempt.objects.create(
        email_digest=email_digest,
        source_ip_digest=source_digest,
        mobile_digest="",
        outcome=CustomerRegistrationAttempt.Outcome.IGNORED if reserved else CustomerRegistrationAttempt.Outcome.CREATED,
    )
    if reserved:
        return None, None

    raw_token = secrets.token_urlsafe(32)
    registration = SelfServiceRegistration.objects.create(
        email=email,
        google_subject=google_subject,
        plan_id=plan_id,
        token_digest=_token_digest(raw_token),
        expires_at=now + timedelta(hours=settings.PUBLIC_REGISTRATION_EMAIL_EXPIRY_HOURS),
        verified_at=now if google_verified else None,
    )
    return registration, None if google_verified else raw_token


def send_verification(request, registration, raw_token):
    url = request.build_absolute_uri(reverse("self_service_verify", args=[registration.pk, raw_token]))
    try:
        EmailMessage(
            "Verify your Jai Sri Krishna Jewellery email",
            f"Use this link to verify your email and finish setting up your login.\n\n{url}\n\n"
            "If you did not request a login, you can ignore this email.",
            settings.DEFAULT_FROM_EMAIL,
            [registration.email],
            headers={"X-PM-TrackLinks": "None", "X-PM-TrackOpens": "false"},
        ).send()
    except Exception:
        logger.warning("Self-service verification email could not be sent")


def send_enrolment_guide(*, recipient, url):
    try:
        accepted = EmailMessage(
            "Your login is ready. Choose a savings plan",
            "Welcome to Jai Sri Krishna Jewellery.\n\n"
            "1. Sign in and compare the available savings plans.\n"
            "2. Choose a plan and submit an application. The showroom reviews each application separately.\n"
            "3. After approval, open My plans to see your agreement and payment options. "
            "No payment is due while you wait for approval.\n\n"
            f"Find your next step: {url}",
            settings.DEFAULT_FROM_EMAIL,
            [recipient],
            headers={"X-PM-TrackLinks": "None", "X-PM-TrackOpens": "false"},
        ).send()
        if accepted != 1:
            logger.warning("Self-service enrolment guide was not accepted")
    except Exception:
        logger.warning("Self-service enrolment guide could not be sent")


def pending_registrations():
    return SelfServiceRegistration.objects.filter(
        customer_user__isnull=True, expires_at__gt=timezone.now(),
    )


def token_matches(registration, raw_token):
    return bool(
        registration
        and not registration.verified_at
        and constant_time_compare(registration.token_digest, _token_digest(raw_token))
    )


@transaction.atomic
def verify_email(registration_id, raw_token):
    registration = pending_registrations().select_for_update().filter(pk=registration_id).first()
    if not token_matches(registration, raw_token):
        return None
    registration.verified_at = timezone.now()
    registration.save(update_fields=["verified_at"])
    return registration


def grant_browser_access(request, registration):
    request.session.cycle_key()
    request.session[SESSION_KEY] = str(registration.pk)


@sensitive_variables("password")
def complete_registration(registration_id, *, full_name, mobile_number, address, password):
    try:
        with transaction.atomic():
            registration = pending_registrations().select_for_update().filter(
                pk=registration_id, verified_at__isnull=False,
            ).first()
            if registration is None:
                raise ValidationError("This signup has expired. Start again to get a fresh link.")
            if registration.google_subject and not settings.CUSTOMER_GOOGLE_LOGIN_ENABLED:
                raise ValidationError("Google signup is unavailable. Start again using email.")
            lock_registration_identity(
                f"email:{_identity_digest(registration.email)}",
                f"mobile:{_identity_digest(mobile_number)}",
            )
            if _identity_is_reserved(registration.email, mobile_number):
                raise ValidationError(RECOVERY_MESSAGE)

            customer = create_customer(
                full_name=full_name, email=registration.email, mobile_number=mobile_number,
                address=address, password=password,
            )
            EmailAddress.objects.create(user=customer.user, email=registration.email, verified=True, primary=True)
            if registration.google_subject:
                SocialAccount.objects.create(user=customer.user, provider="google", uid=registration.google_subject)

            registration.customer_user = customer.user
            registration.terms_version = settings.PUBLIC_REGISTRATION_TERMS_VERSION
            registration.privacy_version = settings.PUBLIC_REGISTRATION_PRIVACY_VERSION
            registration.completed_at = timezone.now()
            registration.email = ""
            registration.google_subject = ""
            registration.save(update_fields=[
                "customer_user", "terms_version", "privacy_version", "completed_at", "email", "google_subject",
            ])
            return customer.user, registration.plan_id
    except IntegrityError as error:
        raise ValidationError(RECOVERY_MESSAGE) from error
