from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.adapter import get_adapter
from allauth.socialaccount.providers.base import AuthProcess
from django import forms
from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.forms import SetPasswordMixin
from django.core.exceptions import ValidationError
from django.db import transaction
from django.http import Http404
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_http_methods, require_POST

from .models import CustomUser
from .self_service import (
    SESSION_KEY, complete_registration, enrolment_destination, grant_browser_access,
    pending_registrations, selected_plan, send_enrolment_guide, send_verification, start_registration, token_matches, verify_email,
)
from .services import normalize_indian_mobile
from .views import _source_ip

GOOGLE_EMAIL_SESSION_KEY = "self_service_google_email"


class RegistrationEmailForm(forms.Form):
    email = forms.EmailField(max_length=254, widget=forms.EmailInput(attrs={"autocomplete": "email"}))
    website = forms.CharField(required=False, widget=forms.HiddenInput)


class RegistrationProfileForm(SetPasswordMixin, forms.Form):
    full_name = forms.CharField(max_length=200, widget=forms.TextInput(attrs={"autocomplete": "name"}))
    mobile_number = forms.CharField(
        max_length=20, label="Mobile number",
        widget=forms.TextInput(attrs={"inputmode": "tel", "autocomplete": "tel"}),
    )
    address = forms.CharField(
        min_length=8, max_length=2000, label="Postal address",
        widget=forms.Textarea(attrs={"rows": 3, "autocomplete": "street-address"}),
    )
    password1, password2 = SetPasswordMixin.create_password_fields()
    accept_policies = forms.BooleanField(label="I accept the Terms and Privacy Policy")
    policy_version = forms.CharField(widget=forms.HiddenInput)

    def __init__(self, *args, email, **kwargs):
        self.user = CustomUser(email=email, username=email)
        super().__init__(*args, **kwargs)

    def clean_mobile_number(self):
        return normalize_indian_mobile(self.cleaned_data["mobile_number"])

    def clean(self):
        super().clean()
        self.validate_passwords()
        self.validate_password_for_user(self.user)
        if self.cleaned_data.get("policy_version") != policy_version():
            raise ValidationError("The policies changed. Reload this page and review the current policies.")
        return self.cleaned_data


def policy_version():
    return f"{settings.PUBLIC_REGISTRATION_TERMS_VERSION}|{settings.PUBLIC_REGISTRATION_PRIVACY_VERSION}"


def _require_enabled(request):
    if not settings.CUSTOMER_SELF_SERVICE_REGISTRATION_ENABLED:
        raise Http404
    if request.user.is_authenticated:
        return redirect("schemes:post_login")
    return None


def _signup_page(request, **context):
    return render(request, "account/self_service_registration.html", context)


@never_cache
@require_http_methods(["GET", "POST"])
def registration_start(request, plan_id=None):
    if response := _require_enabled(request):
        return response
    plan = selected_plan(plan_id)
    if plan_id is not None and plan is None:
        raise Http404
    form = RegistrationEmailForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        if not form.cleaned_data["website"]:
            registration, raw_token = start_registration(
                email=form.cleaned_data["email"], plan_id=plan_id, source_ip=_source_ip(request),
            )
            if registration:
                send_verification(request, registration, raw_token)
        return redirect("self_service_submitted")
    return _signup_page(request, stage="start", form=form, plan=plan)


@never_cache
@require_POST
def registration_google(request, plan_id=None):
    if response := _require_enabled(request):
        return response
    if not settings.CUSTOMER_GOOGLE_LOGIN_ENABLED:
        raise Http404
    if plan_id is not None and selected_plan(plan_id) is None:
        raise Http404
    provider = get_adapter(request).get_provider(request, "google")
    return provider.redirect(
        request, AuthProcess.LOGIN, next_url=enrolment_destination(plan_id),
        data={"jsk_self_service": True, "plan_id": plan_id},
    )


def finish_google_callback(request, sociallogin, state_data):
    """Called only after allauth validates Google and the server-side OAuth state."""
    if request.user.is_authenticated or not settings.CUSTOMER_SELF_SERVICE_REGISTRATION_ENABLED:
        raise ImmediateHttpResponse(redirect("account_login"))
    claims = sociallogin.account.extra_data
    email = claims.get("email")
    subject = sociallogin.account.uid
    if not isinstance(email, str) or not email or len(email) > 254 or not subject or len(subject) > 191:
        raise ImmediateHttpResponse(redirect("self_service_start"))
    google_verified = (
        (claims.get("email_verified") is True or claims.get("verified_email") is True)
        and (email.lower().endswith("@gmail.com") or bool(claims.get("hd")))
    )
    try:
        registration, raw_token = start_registration(
            email=email, plan_id=state_data.get("plan_id"), source_ip=_source_ip(request),
            google_subject=subject, google_verified=google_verified,
        )
    except ValidationError:
        raise ImmediateHttpResponse(redirect("self_service_start")) from None
    if registration and google_verified:
        grant_browser_access(request, registration)
        raise ImmediateHttpResponse(redirect("self_service_complete"))
    if registration:
        request.session[GOOGLE_EMAIL_SESSION_KEY] = str(registration.pk)
        send_verification(request, registration, raw_token)
    raise ImmediateHttpResponse(redirect("self_service_submitted"))


@never_cache
@require_http_methods(["GET"])
def registration_submitted(request):
    if response := _require_enabled(request):
        return response
    return _signup_page(request, stage="submitted")


@never_cache
@require_http_methods(["GET", "POST"])
def registration_verify(request, registration_id, token):
    if response := _require_enabled(request):
        return response
    registration = pending_registrations().filter(pk=registration_id).first()
    if not token_matches(registration, token):
        return _signup_page(request, stage="expired")
    if registration.google_subject and request.session.get(GOOGLE_EMAIL_SESSION_KEY) != str(registration_id):
        return _signup_page(request, stage="google_browser")
    if request.method == "POST":
        registration = verify_email(registration_id, token)
        if registration:
            if registration.google_subject:
                request.session.pop(GOOGLE_EMAIL_SESSION_KEY, None)
            grant_browser_access(request, registration)
            return redirect("self_service_complete")
    else:
        return _signup_page(request, stage="verify")
    return _signup_page(request, stage="expired")


@never_cache
@sensitive_post_parameters("password1", "password2")
@require_http_methods(["GET", "POST"])
def registration_complete(request):
    if response := _require_enabled(request):
        return response
    registration_id = request.session.get(SESSION_KEY)
    registration = pending_registrations().filter(pk=registration_id, verified_at__isnull=False).first()
    if registration is None:
        return _signup_page(request, stage="expired")
    form = RegistrationProfileForm(
        request.POST or None, email=registration.email, initial={"policy_version": policy_version()},
    )
    if request.method == "POST" and form.is_valid():
        try:
            user, plan_id = complete_registration(
                registration_id, full_name=form.cleaned_data["full_name"], mobile_number=form.cleaned_data["mobile_number"],
                address=form.cleaned_data["address"], password=form.cleaned_data["password1"],
            )
        except ValidationError as error:
            form.add_error(None, error)
        else:
            request.session.pop(SESSION_KEY, None)
            login(request, user, backend="django.contrib.auth.backends.ModelBackend")
            destination = enrolment_destination(plan_id)
            if (settings.CUSTOMER_SELF_SERVICE_WELCOME_EMAIL_ENABLED
                    and settings.CUSTOMER_ENROLMENT_REQUESTS_ENABLED):
                url = request.build_absolute_uri(destination)
                transaction.on_commit(lambda: send_enrolment_guide(recipient=user.email, url=url))
            return redirect(destination)
    return _signup_page(request, stage="complete", form=form, plan=selected_plan(registration.plan_id), email=registration.email)
