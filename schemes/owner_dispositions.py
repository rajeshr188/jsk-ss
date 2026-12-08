"""Owner-recorded legacy jewellery handovers and completed showroom refunds."""
from datetime import date
from decimal import Decimal, InvalidOperation
from uuid import uuid5

from django.core.exceptions import ValidationError
from django.db import transaction
from django.db.models import Q, Sum
from django.utils import timezone

from .closure_selectors import closure_payment_review, validate_closure_history
from .closures import _account, _actor, _key, _matching, _text, stop_owner_collection
from .models import AuditEvent, Contribution, Redemption, SchemeAccount, SchemeClosureEvent, SchemeClosureRequest


def validate_legacy_owner_disposition(disposition, event, request):
    account = request.scheme_account
    if (account.configuration_snapshot_id or disposition.owner_closure_event_id != event.pk
            or disposition.scheme_account_id != account.pk or disposition.idempotency_key != event.idempotency_key
            or disposition.processed_by_id != event.actor_id or disposition.external_reference != event.authorization_reference
            or disposition.notes != event.reason or hasattr(disposition, "reversal")
            or disposition.settlement_type not in ("JEWELLERY_PURCHASE", "SHOWROOM_REFUND")):
        raise ValidationError("Owner disposition evidence requires review.")
    disposition.full_clean()


def _refundable_payments(account):
    return account.contributions.filter(status=Contribution.Status.PAID).filter(
        Q(payment_gateway="razorpay", gateway_mode="live", payment_channel="RAZORPAY")
        | Q(payment_gateway="in_store_cash", gateway_mode="", payment_channel="IN_STORE_CASH")
    )


def showroom_refund_principal(account):
    """Real recorded principal only. Practice credits confer no cash refund."""
    return _refundable_payments(account).aggregate(amount=Sum("amount", default=Decimal("0.00")))["amount"]


@transaction.atomic
def record_legacy_owner_disposition(*, account_id, actor, reason, reference,
    expected_balance, idempotency_key, confirmed, refunded_on=None, refund_amount=None):
    from .selectors import get_outstanding_entitlement
    from .services import _actor_label, _reference, complete_redemption, record_audit_event

    account = _account(account_id, allow_legacy=True)
    actor, owner = _actor(actor, account)
    if not owner or confirmed is not True:
        raise ValidationError("An active owner must confirm the completed showroom transaction.")
    if account.configuration_snapshot_id or account.savings_mode not in ("GOLD", "SILVER"):
        raise ValidationError("Use the settlement screen for this agreement type.")
    reason = _text(reason, 2000, "the transaction reason")
    reference = _text(reference, 120, "the invoice or refund receipt reference")
    key = _key(idempotency_key)
    refund = refunded_on is not None or refund_amount is not None
    kind = "SHOWROOM_REFUND" if refund else "JEWELLERY_PURCHASE"
    if refund and (type(refunded_on) is not date or refunded_on > timezone.localdate()):
        raise ValidationError("Enter the date the showroom actually returned the funds.")
    try:
        balance = Decimal(str(expected_balance))
        if refund:
            refund_amount = Decimal(str(refund_amount))
    except (InvalidOperation, TypeError, ValueError):
        raise ValidationError("Enter valid customer balance and refund amounts.") from None
    if not balance.is_finite() or (refund and (not refund_amount.is_finite() or refund_amount <= 0)):
        raise ValidationError("Enter valid customer balance and refund amounts.")
    existing = Redemption.objects.filter(idempotency_key=key).first()
    if existing:
        _matching(existing, dict(scheme_account_id=account.pk, processed_by_id=actor.pk,
            settlement_type=kind, external_reference=reference, notes=reason, entitlement_amount=balance,
            showroom_refunded_on=refunded_on, showroom_refund_amount=refund_amount))
        if existing.owner_closure_event_id is None:
            raise ValidationError("This key belongs to another settlement workflow.")
        validate_closure_history(existing.owner_closure_event.request)
        return existing
    if account.status not in ("ACTIVE", "REDEMPTION_ELIGIBLE"):
        raise ValidationError("Only an open metal agreement can be settled.")
    review = closure_payment_review(account)
    if any(review[field] for field in ("pending_payments", "allocation_gaps", "unresolved_webhooks")):
        raise ValidationError("Resolve the open payment or missing allocation before closing.")
    if balance <= 0 or balance != get_outstanding_entitlement(account):
        raise ValidationError("The recorded balance changed or is empty. Reload before closing.")
    if refund and (account.redemptions.exists() or refund_amount != showroom_refund_principal(account)):
        raise ValidationError("The refund must cover all real paid principal on an agreement without prior redemptions.")
    if refund and _refundable_payments(account).filter(paid_at__date__gt=refunded_on).exists():
        raise ValidationError("The completed refund date must follow the payments it returns.")

    request = stop_owner_collection(account_id=account.pk, actor=actor, reason=reason,
        idempotency_key=uuid5(key, "owner-disposition-hold"))
    sequence = validate_closure_history(request)
    event = SchemeClosureEvent(request=request, sequence=sequence + 1, action="SETTLE",
        resulting_status="SETTLED", actor=actor, actor_label=_actor_label(actor), reason=reason,
        authorization_reference=reference, idempotency_key=key)
    event.full_clean()
    event.save()
    if refund:
        disposition = Redemption(redemption_number=_reference("RED", Redemption, "redemption_number"),
            idempotency_key=key, scheme_account=account, owner_closure_event=event, settlement_type=kind,
            metal_grade=account.metal_grade, external_reference=reference, notes=reason, processed_by=actor,
            showroom_refunded_on=refunded_on, showroom_refund_amount=refund_amount,
            **{"gold_quantity" if account.savings_mode == "GOLD" else "silver_quantity": balance})
        disposition.full_clean()
        disposition.save()
        record_audit_event(action=AuditEvent.Action.REDEMPTION, actor=actor, scheme_account=account,
            redemption=disposition, reason=reason,
            details={"settlement_type": kind, "refund_amount_inr": str(disposition.showroom_refund_amount),
                "refunded_on": str(refunded_on), "grade": account.metal_grade.code, "closed_grams": str(balance)})
        account.status = SchemeAccount.Status.REDEEMED
        account.save(update_fields=["status", "updated_at"])
    else:
        disposition = complete_redemption(scheme_account=account, settlement_type=kind, amount=balance,
            processed_by=actor, idempotency_key=key, external_reference=reference,
            notes=reason, audit_reason=reason, owner_closure_event=event)
    SchemeClosureRequest.objects.filter(pk=request.pk).update(status="SETTLED")
    request.refresh_from_db()
    validate_closure_history(request)
    return disposition
