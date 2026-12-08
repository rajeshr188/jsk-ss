"""Read-only closure review. Nothing here authorizes financial settlement."""
from django.core.exceptions import ValidationError
from django.db.models import Q
from django.utils import timezone

from schemes.payment_refund_selectors import unresolved_payment_events

from .models import SchemeBenefitAward, SchemeClosureRequest, PaymentWebhookEvent


def accepted_closure(account):
    return SchemeClosureRequest.objects.filter(
        scheme_account_id=account.pk).filter(Q(status="ACCEPTED") | Q(events__action="ACCEPT")).exists()


def require_no_accepted_closure(account):
    if account.status == "CANCELLED":
        raise ValidationError("This unused agreement is cancelled and cannot accept new payments.")
    if accepted_closure(account):
        raise ValidationError("Closure has been accepted. New contributions and checkout resumption are blocked; existing payments still require reconciliation.")


def closure_requests():
    return SchemeClosureRequest.objects.select_related(
        "scheme_account__customer", "scheme_account__metal_grade", "requested_by"
    ).prefetch_related("events")


def closure_payment_review(account):
    """Current investigation counts, NEVER an unused/settleable verdict.

    Expired/abandoned orders can still capture. Retain every order/history for B2/B3;
    zero balances or zero counters cannot authorize cancellation or full settlement.
    """
    payments = account.contributions.all()
    orders = payments.exclude(gateway_order_id="").filter(gateway_order_id__isnull=False)
    events = PaymentWebhookEvent.objects.filter(
        Q(contribution__in=payments) | Q(gateway_order_id__in=orders.values("gateway_order_id"))
    )
    events = unresolved_payment_events(events)
    missing_entitlement = (Q(status="PAID", inr_principal_receipt__isnull=True)
        if account.savings_mode == "INR_CREDIT" else Q(status="PAID", metal_allocation__isnull=True))
    return {
        "payment_history": payments.count(),
        "pending_payments": payments.filter(status="PENDING").count(),
        "allocation_gaps": payments.filter(Q(status="PAID_UNALLOCATED") | missing_entitlement).count(),
        "unresolved_webhooks": events.count(),
        "provider_order_history": orders.count(),
        "redemption_history": account.redemptions.count(),
    }


def validate_closure_history(request):
    if (not request.scheme_account.configuration_snapshot_id
            and request.source not in ("OWNER_UNUSED", "OWNER_NO_MONEY", "OWNER_DIRECT")):
        raise ValidationError("This closure type requires a configured agreement.")
    # Load immutable event-source links together. Keep the state-machine and
    # source validators below unchanged, including detection of missing links.
    events = list(request.events.select_related(
        "settlement__redemption__scheme_account", "settlement__closure", "settlement_correction__reversal", "owner_disposition",
        "inr_completion__proposal__scheme_account", "inr_resolution__proposal__scheme_account",
        "inr_completion__proposal__closure", "inr_resolution__proposal__closure",
    ).order_by("sequence"))
    state = None
    current_settlement = None
    for number, event in enumerate(events, 1):
        if event.sequence != number or not event.reason.strip() or not event.actor_label.strip():
            raise ValidationError("Closure evidence sequence or attribution requires review.")
        if number == 1:
            if request.source in ("OWNER_UNUSED", "OWNER_NO_MONEY"):
                expected_action = "CLOSE_UNPAID" if request.source == "OWNER_NO_MONEY" else "CANCEL"
                if (len(events) != 1 or event.action != expected_action or event.resulting_status != "CANCELLED"
                        or event.actor_id != request.requested_by_id or event.reason != request.reason
                        or event.actor_label != request.actor_label or event.idempotency_key != request.idempotency_key
                        or event.authorization_reference or request.authorization_reference):
                    raise ValidationError("Direct unused cancellation evidence requires review.")
                state = "CANCELLED"
                continue
            if (event.action != "REQUESTED" or event.resulting_status != "PENDING"
                or event.actor_id != request.requested_by_id or event.reason != request.reason
                or event.authorization_reference != request.authorization_reference):
                raise ValidationError("Closure request evidence requires review.")
            state = "PENDING"
        elif event.action == "NOTE" and state in ("PENDING", "ACCEPTED"):
            resolution = getattr(event, "inr_resolution", None)
            if resolution:
                from .inr_correction_selectors import validate_inr_resolution
                if state != "ACCEPTED":
                    raise ValidationError("INR correction requires an accepted closure.")
                validate_inr_resolution(resolution)
        elif state == "PENDING" and event.action in ("ACCEPT", "WITHDRAW", "REJECT"):
            state = {"ACCEPT": "ACCEPTED", "WITHDRAW": "WITHDRAWN", "REJECT": "REJECTED"}[event.action]
        elif state == "ACCEPTED" and event.action in ("CANCEL", "CLOSE_UNPAID"):
            if event.authorization_reference:
                raise ValidationError("Cancellation must retain the original closure authorization, not replace it.")
            state = "CANCELLED"
        elif state == "ACCEPTED" and event.action == "SETTLE":
            from .settlement_selectors import validate_configured_settlement
            current_settlement = getattr(event, "settlement", None)
            inr_completion = getattr(event, "inr_completion", None)
            owner_disposition = getattr(event, "owner_disposition", None)
            if sum(source is not None for source in (current_settlement, inr_completion, owner_disposition)) != 1:
                raise ValidationError("Full settlement source evidence is missing.")
            if owner_disposition:
                from .owner_dispositions import validate_legacy_owner_disposition
                validate_legacy_owner_disposition(owner_disposition, event, request)
                current_settlement = owner_disposition
            elif inr_completion:
                from .inr_settlement_selectors import validate_inr_completion
                validate_inr_completion(inr_completion)
                current_settlement = inr_completion
            else:
                validate_configured_settlement(current_settlement)
            state = "SETTLED"
        elif state == "SETTLED" and event.action == "REVERSE":
            if request.scheme_account.savings_mode == "INR_CREDIT":
                from .inr_correction_selectors import validate_inr_resolution
                resolution = getattr(event, "inr_resolution", None)
                if resolution is None or resolution.proposal_id != current_settlement.proposal_id:
                    raise ValidationError("INR full-return sequence requires review.")
                validate_inr_resolution(resolution)
            else:
                correction = getattr(event, "settlement_correction", None)
                if correction is None or correction.settlement_id != current_settlement.pk:
                    raise ValidationError("Settlement reversal sequence requires review.")
            state = "ACCEPTED"
        else:
            raise ValidationError("Closure lifecycle evidence requires review.")
        if event.resulting_status != state:
            raise ValidationError("Closure event state is inconsistent.")
    if not events or request.status != state:
        raise ValidationError("Closure state does not match retained evidence.")
    if state == "SETTLED" and (request.scheme_account.status != "REDEEMED" or hasattr(current_settlement, "correction")):
        raise ValidationError("Completed settlement does not match its agreement or reversal state.")
    if state == "SETTLED" and request.scheme_account.savings_mode == "INR_CREDIT" and current_settlement.proposal.retired:
        raise ValidationError("Retired INR disposition cannot remain settled.")
    if state == "ACCEPTED" and current_settlement and request.scheme_account.status != "CLOSURE_PENDING":
        raise ValidationError("Reversed settlement must remain closed to new payments pending full settlement.")
    if state == "CANCELLED":
        if request.scheme_account.status != "CANCELLED":
            raise ValidationError("Cancellation evidence does not match agreement status.")
        if events[-1].action == "CLOSE_UNPAID":
            require_no_money_attempts(request.scheme_account, closed=True)
        else:
            require_unused_agreement(request.scheme_account)
    return len(events)


def _has_settlement_or_instalment_history(account):
    from .models import InstalmentReservation, InstalmentReview

    return (account.redemptions.exists()
        or InstalmentReservation.objects.filter(period__scheme_account=account).exists()
        or InstalmentReview.objects.filter(period__scheme_account=account).exists()
        or account.outage_resolutions.exists())


def require_no_money_attempts(account, *, closed=False):
    """Admit only local attempts or failed practice attempts with no provider identity."""
    attempts = list(account.contributions.select_related(
        "optional_order_request", "checkout_order_request", "metal_allocation",
        "inr_principal_receipt", "cash_receipt",
    ).order_by("pk"))
    if (not attempts or _has_settlement_or_instalment_history(account) or account.inr_settlements.exists()
            or SchemeBenefitAward.objects.filter(scheme_account=account).exists()):
        raise ValidationError("This agreement needs a separate history review.")
    if PaymentWebhookEvent.objects.filter(contribution__scheme_account=account).exists():
        raise ValidationError("Provider events require payment review.")
    for attempt in attempts:
        if (attempt.paid_at or attempt.gateway_order_id or attempt.gateway_signature or hasattr(attempt, "metal_allocation")
                or hasattr(attempt, "inr_principal_receipt") or hasattr(attempt, "cash_receipt")
                or hasattr(attempt, "optional_order_request") or hasattr(attempt, "checkout_order_request")):
            raise ValidationError("Payment or provider history requires review. Checkout expiry does not cancel a provider order.")
        local_failure = attempt.payment_gateway == "mock" and attempt.payment_channel == "MOCK" and attempt.status == "FAILED"
        practice_failure = (
            not account.configuration_snapshot_id and attempt.payment_gateway == "razorpay"
            and attempt.payment_channel == "RAZORPAY" and attempt.gateway_mode == "test"
            and attempt.status == "FAILED" and not attempt.gateway_reference
        )
        local_checkout = (
            account.agreement_schema_version == 2 and account.configuration_snapshot.instalment_policy == "NONE"
            and attempt.payment_gateway == "razorpay" and attempt.payment_channel == "RAZORPAY"
            and attempt.gateway_mode == "live" and not attempt.gateway_reference
            and attempt.status == ("ABANDONED" if closed else "PENDING")
            and attempt.checkout_expires_at and attempt.checkout_expires_at <= timezone.now()
        )
        if not (local_failure or practice_failure or local_checkout):
            raise ValidationError("This attempt cannot be proven to have stayed local. Review the payment first.")
    return attempts


def require_unused_agreement(account):
    """Strict V1 proof, called under the agreement lock for cancellation.

    No net-balance inference: ANY attempt (including test, failed, abandoned or
    reversed), redemption, reservation or period investigation needs a separate
    disposition. Empty scheduled periods and closure notes themselves are allowed.
    Financial children are protected by their contribution/redemption foreign keys.
    """
    if account.contributions.exists() or _has_settlement_or_instalment_history(account):
        raise ValidationError("This agreement has payment, settlement or instalment-review history. It cannot be cancelled as unused; retain it for separate resolution and settlement review.")
