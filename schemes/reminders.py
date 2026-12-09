import hashlib
from dataclasses import dataclass, replace
from datetime import date, timedelta
from itertools import chain

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.mail import EmailMultiAlternatives
from django.db import transaction
from django.template.loader import render_to_string
from django.urls import reverse
from django.utils import timezone

from .models import (
    Contribution,
    InrSettlementCompletion,
    Redemption,
    SchemeAccount,
    SchemeInstalmentPeriod,
    SchemeReminder,
    SchemeReminderDeliveryAttempt,
)
from .selectors import (
    get_allocation_exception_contributions,
    get_completed_redemptions_for_date,
    get_scheme_reminder_owner_emails,
    get_upcoming_eligibility_accounts,
    get_upcoming_monthly_completion_accounts,
    eligibility_reminder_terms,
)


@dataclass(frozen=True)
class SchemeReminderCandidate:
    kind: str
    audience: str
    recipient_email: str
    scheme_account: SchemeAccount
    event_date: date
    contribution: Contribution | None = None
    redemption: Redemption | None = None
    eligibility_lead_days: int | None = None
    inr_completion: InrSettlementCompletion | None = None
    monthly_period: SchemeInstalmentPeriod | None = None

    @property
    def idempotency_key(self):
        identity = "|".join(
            [
                "scheme-reminder-v1",
                self.kind,
                self.audience,
                self.recipient_email.strip().lower(),
                str(self.scheme_account.pk),
                str(self.contribution.pk if self.contribution else ""),
                str(self.redemption.pk if self.redemption else ""),
                str(self.eligibility_lead_days or ""),
                self.event_date.isoformat(),
            ]
        )
        # Preserve every pre-existing reminder identity across this migration.
        if self.inr_completion is not None:
            identity += "|inr-completion|" + str(self.inr_completion.pk)
        return hashlib.sha256(identity.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class SchemeReminderPlan:
    candidates: tuple[SchemeReminderCandidate, ...]
    owner_recipient_count: int
    invalid_customer_recipient_count: int


@dataclass(frozen=True)
class SchemeReminderDeliveryResult:
    reminder: SchemeReminder | None
    outcome: str


def _customer_recipient(scheme_account):
    customer = scheme_account.customer
    user = customer.user
    customer_email = customer.email.strip().lower()
    user_email = user.email.strip().lower()
    if not user.is_active or not customer_email or customer_email != user_email:
        return None
    return customer_email


def _candidate(
    *,
    kind,
    audience,
    recipient_email,
    scheme_account,
    event_date,
    contribution=None,
    redemption=None,
    eligibility_lead_days=None,
    inr_completion=None,
):
    return SchemeReminderCandidate(
        kind=kind,
        audience=audience,
        recipient_email=recipient_email,
        scheme_account=scheme_account,
        event_date=event_date,
        contribution=contribution,
        redemption=redemption,
        eligibility_lead_days=eligibility_lead_days,
        inr_completion=inr_completion,
    )


def build_scheme_reminder_plan(*, as_of):
    from .independent_reminders import upcoming_independent_accounts
    owner_emails = get_scheme_reminder_owner_emails()
    candidates = []
    invalid_customer_recipients = 0

    if (settings.SCHEME_REMINDER_CUSTOMER_PAYMENT_UPDATES
            and as_of == timezone.localdate()):
        from .payment_notifications import payment_notification_candidates
        for kind, payment, event_date in payment_notification_candidates(now=timezone.now()):
            recipient = _customer_recipient(payment.scheme_account)
            if recipient:
                candidates.append(_candidate(kind=kind, audience=SchemeReminder.Audience.CUSTOMER,
                    recipient_email=recipient, scheme_account=payment.scheme_account,
                    event_date=event_date, contribution=payment))
            else:
                invalid_customer_recipients += 1

    if settings.SCHEME_REMINDER_CUSTOMER_MONTHLY_PAYMENTS:
        from .monthly_payment_reminders import monthly_payment_reminder_periods
        for period in monthly_payment_reminder_periods(as_of=as_of):
            recipient = _customer_recipient(period.scheme_account)
            if recipient:
                candidates.append(SchemeReminderCandidate(
                    kind=SchemeReminder.Kind.MONTHLY_PAYMENT_DUE,
                    audience=SchemeReminder.Audience.CUSTOMER,
                    recipient_email=recipient,
                    scheme_account=period.scheme_account,
                    event_date=period.ends_before - timedelta(days=1),
                    monthly_period=period,
                ))
            else:
                invalid_customer_recipients += 1

    if (
        settings.SCHEME_REMINDER_CUSTOMER_ELIGIBILITY
        or settings.SCHEME_REMINDER_OWNER_ELIGIBILITY
    ):
        accounts = chain(
            get_upcoming_eligibility_accounts(as_of=as_of, lead_days=settings.SCHEME_REMINDER_ELIGIBILITY_DAYS),
            get_upcoming_monthly_completion_accounts(as_of=as_of, lead_days=settings.SCHEME_REMINDER_ELIGIBILITY_DAYS),
            upcoming_independent_accounts(as_of=as_of, lead_days=settings.SCHEME_REMINDER_ELIGIBILITY_DAYS),
        )
        for account in accounts:
            terms = eligibility_reminder_terms(account, as_of=as_of)
            if terms is None:
                continue
            kind, event_date = terms
            lead_days = (event_date - as_of).days
            if lead_days not in settings.SCHEME_REMINDER_ELIGIBILITY_DAYS:
                continue
            if settings.SCHEME_REMINDER_CUSTOMER_ELIGIBILITY:
                recipient = _customer_recipient(account)
                if recipient:
                    candidates.append(
                        _candidate(
                            kind=kind,
                            audience=SchemeReminder.Audience.CUSTOMER,
                            recipient_email=recipient,
                            scheme_account=account,
                            event_date=event_date,
                            eligibility_lead_days=lead_days,
                        )
                    )
                else:
                    invalid_customer_recipients += 1
            if settings.SCHEME_REMINDER_OWNER_ELIGIBILITY:
                for recipient in owner_emails:
                    candidates.append(
                        _candidate(
                            kind=kind,
                            audience=SchemeReminder.Audience.OWNER,
                            recipient_email=recipient,
                            scheme_account=account,
                            event_date=event_date,
                            eligibility_lead_days=lead_days,
                        )
                    )

    if settings.SCHEME_REMINDER_OWNER_ALLOCATION_EXCEPTIONS:
        for contribution in get_allocation_exception_contributions():
            detected_at = (
                contribution.allocation_attempted_at
                or contribution.paid_at
                or contribution.created_at
            )
            for recipient in owner_emails:
                candidates.append(
                    _candidate(
                        kind=SchemeReminder.Kind.ALLOCATION_EXCEPTION,
                        audience=SchemeReminder.Audience.OWNER,
                        recipient_email=recipient,
                        scheme_account=contribution.scheme_account,
                        contribution=contribution,
                        event_date=timezone.localdate(detected_at),
                    )
                )

    if (
        settings.SCHEME_REMINDER_CUSTOMER_REDEMPTIONS
        or settings.SCHEME_REMINDER_OWNER_REDEMPTIONS
    ):
        for redemption in get_completed_redemptions_for_date(as_of=as_of):
            account = redemption.scheme_account
            event_date = timezone.localdate(redemption.completed_at)
            if settings.SCHEME_REMINDER_CUSTOMER_REDEMPTIONS:
                recipient = _customer_recipient(account)
                if recipient:
                    candidates.append(
                        _candidate(
                            kind=SchemeReminder.Kind.COMPLETED_REDEMPTION,
                            audience=SchemeReminder.Audience.CUSTOMER,
                            recipient_email=recipient,
                            scheme_account=account,
                            redemption=redemption,
                            event_date=event_date,
                        )
                    )
                else:
                    invalid_customer_recipients += 1
            if settings.SCHEME_REMINDER_OWNER_REDEMPTIONS:
                for recipient in owner_emails:
                    candidates.append(
                        _candidate(
                            kind=SchemeReminder.Kind.COMPLETED_REDEMPTION,
                            audience=SchemeReminder.Audience.OWNER,
                            recipient_email=recipient,
                            scheme_account=account,
                            redemption=redemption,
                            event_date=event_date,
                        )
                    )

    if settings.SCHEME_REMINDER_CUSTOMER_REDEMPTIONS or settings.SCHEME_REMINDER_OWNER_REDEMPTIONS:
        from .inr_reminder_selectors import completed_inr_events
        for completion in completed_inr_events(as_of=as_of):
            account = completion.proposal.scheme_account
            recipients = []
            if settings.SCHEME_REMINDER_CUSTOMER_REDEMPTIONS:
                recipient = _customer_recipient(account)
                if recipient:
                    recipients.append((SchemeReminder.Audience.CUSTOMER, recipient))
                else:
                    invalid_customer_recipients += 1
            if settings.SCHEME_REMINDER_OWNER_REDEMPTIONS:
                recipients.extend((SchemeReminder.Audience.OWNER, email) for email in owner_emails)
            for audience, recipient in recipients:
                candidates.append(_candidate(kind=SchemeReminder.Kind.COMPLETED_INR_SETTLEMENT,
                    audience=audience, recipient_email=recipient, scheme_account=account,
                    event_date=timezone.localdate(completion.event.created_at), inr_completion=completion))

    return SchemeReminderPlan(
        candidates=tuple(candidates),
        owner_recipient_count=len(owner_emails),
        invalid_customer_recipient_count=invalid_customer_recipients,
    )


def _action_url(candidate):
    if candidate.kind == SchemeReminder.Kind.PAYMENT_RECORDED:
        path = reverse("schemes:contribution_receipt", args=[candidate.contribution.pk])
    elif candidate.kind == SchemeReminder.Kind.PAYMENT_PENDING:
        path = reverse("schemes:payment_status", args=[candidate.contribution.pk])
    elif candidate.audience == SchemeReminder.Audience.CUSTOMER:
        path = reverse(
            "schemes:my_scheme_detail",
            args=[candidate.scheme_account.scheme_number],
        )
    elif candidate.kind == SchemeReminder.Kind.COMPLETED_INR_SETTLEMENT:
        path = reverse("schemes:configured_settlement", args=[candidate.inr_completion.proposal.closure_id])
    elif candidate.kind in (SchemeReminder.Kind.UPCOMING_ELIGIBILITY, SchemeReminder.Kind.UPCOMING_MONTHLY_COMPLETION):
        path = reverse("schemes:redemption_eligibility")
    elif candidate.kind == SchemeReminder.Kind.ALLOCATION_EXCEPTION:
        path = reverse("schemes:exception_queue")
    else:
        path = reverse("schemes:redemption_list")
    return f"{settings.SCHEME_REMINDER_BASE_URL}{path}"


def _build_message(candidate):
    from .enrolment_contracts import policy_description
    independent_notice = candidate.scheme_account.agreement_schema_version == 2 and candidate.kind in (
        SchemeReminder.Kind.UPCOMING_ELIGIBILITY, SchemeReminder.Kind.UPCOMING_MONTHLY_COMPLETION)
    context = {
        "independent_notice": independent_notice,
        "policy_terms": policy_description(candidate.scheme_account.configuration_snapshot) if independent_notice else (),
        "audience": candidate.audience,
        "kind": candidate.kind,
        "customer_name": candidate.scheme_account.customer.full_name,
        "scheme_number": candidate.scheme_account.scheme_number,
        "eligible_from": candidate.scheme_account.eligible_from,
        "completion_date": candidate.event_date,
        "required_payments": (candidate.scheme_account.required_count_snapshot if independent_notice
                              else candidate.scheme_account.agreed_months),
        "eligibility_lead_days": candidate.eligibility_lead_days,
        "contribution_id": candidate.contribution.pk if candidate.contribution else None,
        "redemption_number": (
            candidate.redemption.redemption_number if candidate.redemption else None
        ),
        "redemption_completed_at": (
            candidate.redemption.completed_at if candidate.redemption else None
        ),
        "action_url": _action_url(candidate),
        "inr_completion": candidate.inr_completion,
        "monthly_payment_amount": candidate.monthly_period.amount if candidate.monthly_period else None,
        "monthly_payment_due_on": candidate.event_date,
        "plan_name": candidate.scheme_account.display_plan_name,
        "payment_amount": candidate.contribution.amount if candidate.contribution else None,
    }
    subject = render_to_string(
        "schemes/email/scheme_reminder_subject.txt",
        context,
    )
    subject = " ".join(subject.splitlines()).strip()
    text_body = render_to_string(
        "schemes/email/scheme_reminder_message.txt",
        context,
    ).strip()
    html_body = render_to_string(
        "schemes/email/scheme_reminder_message.html",
        context,
    ).strip()
    message = EmailMultiAlternatives(
        subject=subject,
        body=text_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[candidate.recipient_email],
        headers={
            "X-PM-TrackLinks": "None",
            "X-PM-TrackOpens": "false",
            "X-PM-Tag": "scheme-reminder",
        },
    )
    message.attach_alternative(html_body, "text/html")
    return message


def reminder_candidate_state(candidate):
    reminder = SchemeReminder.objects.filter(
        idempotency_key=candidate.idempotency_key,
    ).prefetch_related(
        "delivery_attempts",
    ).first()
    if reminder is None:
        return "PENDING"
    attempts = list(reminder.delivery_attempts.all())
    if any(
        attempt.outcome == SchemeReminderDeliveryAttempt.Outcome.ACCEPTED
        for attempt in attempts
    ):
        return "ALREADY_SENT"
    if len(attempts) >= settings.SCHEME_REMINDER_RETRY_LIMIT:
        return "RETRY_EXHAUSTED"
    return "PENDING"


@transaction.atomic
def deliver_scheme_reminder(candidate, *, as_of=None):
    """Account-first locking serializes qualification changes with dispatch.

    Re-evaluate before any email/attempt is created. SMTP acceptance cannot be
    atomically committed with PostgreSQL: this does not promise exactly-once mail.
    """
    from .instalments import AGREEMENT_TIMEZONE

    account = SchemeAccount.objects.select_for_update().get(pk=candidate.scheme_account.pk)
    candidate = replace(candidate, scheme_account=account)
    eligibility_kinds = (SchemeReminder.Kind.UPCOMING_ELIGIBILITY, SchemeReminder.Kind.UPCOMING_MONTHLY_COMPLETION)
    allowed = settings.SCHEME_REMINDERS_ENABLED
    if account.agreement_schema_version == 2:
        from .independent_reminders import reminder_workflow_available
        allowed = allowed and reminder_workflow_available(account)
    if candidate.audience == SchemeReminder.Audience.CUSTOMER:
        allowed = allowed and _customer_recipient(account) == candidate.recipient_email
    elif candidate.audience == SchemeReminder.Audience.OWNER:
        allowed = allowed and candidate.recipient_email in get_scheme_reminder_owner_emails()
    else:
        allowed = False
    if candidate.kind != SchemeReminder.Kind.COMPLETED_INR_SETTLEMENT:
        allowed = allowed and candidate.inr_completion is None
    if candidate.kind in (SchemeReminder.Kind.PAYMENT_RECORDED, SchemeReminder.Kind.PAYMENT_PENDING):
        from .payment_notifications import payment_notification_candidates
        allowed = (allowed and settings.SCHEME_REMINDER_CUSTOMER_PAYMENT_UPDATES
                   and candidate.audience == SchemeReminder.Audience.CUSTOMER
                   and candidate.contribution is not None and candidate.redemption is None
                   and candidate.eligibility_lead_days is None and candidate.monthly_period is None
                   and (as_of is None or as_of == timezone.localdate()))
        if allowed:
            entry = next(payment_notification_candidates(now=timezone.now(),
                contribution_id=candidate.contribution.pk, account_id=account.pk), None)
            allowed = (entry is not None and entry[0] == candidate.kind and entry[2] == candidate.event_date)
            if allowed:
                candidate = replace(candidate, contribution=entry[1])
    elif candidate.kind == SchemeReminder.Kind.MONTHLY_PAYMENT_DUE:
        from .monthly_payment_reminders import monthly_payment_reminder_periods
        today = timezone.localdate(timezone=AGREEMENT_TIMEZONE)
        allowed = (allowed and settings.SCHEME_REMINDER_CUSTOMER_MONTHLY_PAYMENTS
                   and candidate.audience == SchemeReminder.Audience.CUSTOMER
                   and candidate.contribution is None and candidate.redemption is None
                   and candidate.eligibility_lead_days is None and candidate.monthly_period is not None
                   and (as_of is None or as_of == today))
        if allowed:
            period = next(monthly_payment_reminder_periods(as_of=today, account_id=account.pk), None)
            allowed = (period is not None and period.pk == candidate.monthly_period.pk
                       and period.ends_before - timedelta(days=1) == candidate.event_date)
            candidate = replace(candidate, monthly_period=period)
    elif candidate.kind in eligibility_kinds:
        today = timezone.localdate(timezone=AGREEMENT_TIMEZONE)
        # Explicit legacy date replay remains available. Monthly evidence is a
        # current projection, so even a confirmed CLI override cannot replay it.
        processing_date = today if (account.agreement_schema_version == 2 or candidate.kind == SchemeReminder.Kind.UPCOMING_MONTHLY_COMPLETION) else (as_of or today)
        allowed = allowed and (
            settings.SCHEME_REMINDER_CUSTOMER_ELIGIBILITY if candidate.audience == SchemeReminder.Audience.CUSTOMER
            else settings.SCHEME_REMINDER_OWNER_ELIGIBILITY)
        allowed = allowed and (
            candidate.eligibility_lead_days in settings.SCHEME_REMINDER_ELIGIBILITY_DAYS
            and (candidate.event_date - processing_date).days == candidate.eligibility_lead_days
            and eligibility_reminder_terms(account, as_of=processing_date) == (candidate.kind, candidate.event_date)
            and candidate.contribution is None and candidate.redemption is None)
    elif candidate.kind == SchemeReminder.Kind.ALLOCATION_EXCEPTION:
        contribution = None
        if candidate.contribution is not None:
            contribution = get_allocation_exception_contributions().filter(
                pk=candidate.contribution.pk, scheme_account=account,
            ).first()
        detected_at = None if contribution is None else (
            contribution.allocation_attempted_at or contribution.paid_at or contribution.created_at)
        allowed = allowed and (
            settings.SCHEME_REMINDER_OWNER_ALLOCATION_EXCEPTIONS
            and candidate.audience == SchemeReminder.Audience.OWNER
            and candidate.redemption is None and candidate.eligibility_lead_days is None
            and detected_at is not None
            and timezone.localdate(detected_at) == candidate.event_date)
        candidate = replace(candidate, contribution=contribution)
    elif candidate.kind == SchemeReminder.Kind.COMPLETED_REDEMPTION:
        redemption = None
        if candidate.redemption is not None:
            redemption = get_completed_redemptions_for_date(as_of=candidate.event_date).filter(
                pk=candidate.redemption.pk, scheme_account=account,
            ).first()
        audience_enabled = (
            settings.SCHEME_REMINDER_CUSTOMER_REDEMPTIONS
            if candidate.audience == SchemeReminder.Audience.CUSTOMER
            else settings.SCHEME_REMINDER_OWNER_REDEMPTIONS)
        allowed = allowed and (
            audience_enabled and redemption is not None
            and candidate.contribution is None and candidate.eligibility_lead_days is None)
        candidate = replace(candidate, redemption=redemption)
    elif candidate.kind == SchemeReminder.Kind.COMPLETED_INR_SETTLEMENT:
        from .inr_reminder_selectors import completed_inr_events
        completion = None
        if candidate.inr_completion is not None:
            completion = next(completed_inr_events(as_of=candidate.event_date, account=account,
                completion_id=candidate.inr_completion.pk), None)
        audience_enabled = (settings.SCHEME_REMINDER_CUSTOMER_REDEMPTIONS
            if candidate.audience == SchemeReminder.Audience.CUSTOMER else settings.SCHEME_REMINDER_OWNER_REDEMPTIONS)
        allowed = allowed and (audience_enabled and completion is not None
            and candidate.contribution is None and candidate.redemption is None
            and candidate.eligibility_lead_days is None)
        candidate = replace(candidate, inr_completion=completion)
    else:
        allowed = False
    if not allowed:
        return SchemeReminderDeliveryResult(reminder=None, outcome="SKIPPED")
    reminder, created = SchemeReminder.objects.get_or_create(
        idempotency_key=candidate.idempotency_key,
        defaults={
            "kind": candidate.kind,
            "audience": candidate.audience,
            "recipient_email": candidate.recipient_email,
            "scheme_account": candidate.scheme_account,
            "contribution": candidate.contribution,
            "redemption": candidate.redemption,
            "inr_completion": candidate.inr_completion,
            "event_date": candidate.event_date,
            "eligibility_lead_days": candidate.eligibility_lead_days,
        },
    )
    reminder = SchemeReminder.objects.select_for_update().get(pk=reminder.pk)
    expected = (
        reminder.kind == candidate.kind
        and reminder.audience == candidate.audience
        and reminder.recipient_email.lower() == candidate.recipient_email.lower()
        and reminder.scheme_account_id == candidate.scheme_account.pk
        and reminder.contribution_id
        == (candidate.contribution.pk if candidate.contribution else None)
        and reminder.redemption_id
        == (candidate.redemption.pk if candidate.redemption else None)
        and reminder.event_date == candidate.event_date
        and reminder.inr_completion_id == (candidate.inr_completion.pk if candidate.inr_completion else None)
        and reminder.eligibility_lead_days == candidate.eligibility_lead_days
    )
    if not expected:
        raise ValidationError("The reminder idempotency identity is inconsistent.")
    if created:
        reminder.full_clean()

    attempts = list(reminder.delivery_attempts.all())
    if any(
        attempt.outcome == SchemeReminderDeliveryAttempt.Outcome.ACCEPTED
        for attempt in attempts
    ):
        return SchemeReminderDeliveryResult(reminder=reminder, outcome="ALREADY_SENT")
    if len(attempts) >= settings.SCHEME_REMINDER_RETRY_LIMIT:
        return SchemeReminderDeliveryResult(
            reminder=reminder,
            outcome="RETRY_EXHAUSTED",
        )

    message = _build_message(candidate)
    try:
        accepted_count = message.send(fail_silently=False)
        if accepted_count != 1:
            raise RuntimeError("The email backend did not accept the reminder.")
    except Exception as error:
        attempt = SchemeReminderDeliveryAttempt(
            reminder=reminder,
            outcome=SchemeReminderDeliveryAttempt.Outcome.FAILED,
            backend=settings.EMAIL_BACKEND,
            accepted_count=0,
            error_code=type(error).__name__[:100],
        )
        attempt.full_clean()
        attempt.save()
        return SchemeReminderDeliveryResult(reminder=reminder, outcome="FAILED")

    attempt = SchemeReminderDeliveryAttempt(
        reminder=reminder,
        outcome=SchemeReminderDeliveryAttempt.Outcome.ACCEPTED,
        backend=settings.EMAIL_BACKEND,
        accepted_count=accepted_count,
        error_code="",
    )
    attempt.full_clean()
    attempt.save()
    return SchemeReminderDeliveryResult(reminder=reminder, outcome="SENT")
