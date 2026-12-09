"""Read current payment evidence for customer email candidates."""
from datetime import timedelta

from django.core.exceptions import ValidationError
from django.db.models import Q
from django.utils import timezone

from .models import Contribution, SchemeReminder
from .selectors import get_contribution_receipt_summary


def payment_notification_candidates(*, now, contribution_id=None, account_id=None):
    recent = now - timedelta(days=1)
    payments = Contribution.objects.select_related(
        "scheme_account__customer__user", "scheme_account__plan", "scheme_account__configuration_snapshot",
        "metal_allocation", "cash_receipt", "inr_principal_receipt",
    ).filter(
        Q(payment_gateway="razorpay", gateway_mode="live", payment_channel="RAZORPAY")
        | Q(payment_gateway="in_store_cash", payment_channel="IN_STORE_CASH", cash_receipt__isnull=False),
    ).filter(
        Q(status="PAID", paid_at__gte=recent, paid_at__lte=now)
        | Q(status="PENDING", payment_gateway="razorpay", checkout_expires_at__gte=recent,
            checkout_expires_at__lte=now - timedelta(hours=1), gateway_order_id__isnull=False) & ~Q(gateway_order_id=""),
    ).exclude(scheme_account__status__in=["CANCELLED", "REDEEMED"]).order_by("pk")
    if contribution_id is not None:
        payments = payments.filter(pk=contribution_id, scheme_account_id=account_id)
    for payment in payments:
        if payment.status == Contribution.Status.PENDING:
            yield SchemeReminder.Kind.PAYMENT_PENDING, payment, timezone.localdate(payment.checkout_expires_at)
            continue
        if payment.scheme_account.savings_mode in ("GOLD", "SILVER"):
            allocation = getattr(payment, "metal_allocation", None)
            if allocation is None or allocation.metal_grade_id != payment.scheme_account.metal_grade_id:
                continue
        try:
            get_contribution_receipt_summary(payment)
        except ValidationError:
            continue
        yield SchemeReminder.Kind.PAYMENT_RECORDED, payment, timezone.localdate(payment.paid_at)
