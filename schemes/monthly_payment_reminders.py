"""Find due, payable instalments on the current agreement-local date."""
from datetime import timedelta

from django.db.models import Exists, OuterRef
from django.utils import timezone

from .instalments import AGREEMENT_TIMEZONE
from .models import Contribution, SchemeInstalmentPeriod
from .selectors import get_customer_payment_availability


def monthly_payment_reminder_periods(*, as_of, account_id=None):
    if as_of != timezone.localdate(timezone=AGREEMENT_TIMEZONE):
        return
    # ends_before is exclusive. The reminder window begins three days before
    # the last payable day, or on the period start if it opened more recently.
    periods = SchemeInstalmentPeriod.objects.filter(
        starts_on__lte=as_of, ends_before__gt=as_of,
        ends_before__lte=as_of + timedelta(days=4),
        scheme_account__status="ACTIVE",
        scheme_account__configuration_snapshot__instalment_policy="MONTHLY_COMPLETION",
    ).exclude(Exists(Contribution.objects.filter(
        scheme_account_id=OuterRef("scheme_account_id"), status__in=["PENDING", "PAID_UNALLOCATED"],
    ))).select_related(
        "scheme_account__customer__user", "scheme_account__configuration_snapshot",
        "scheme_account__plan", "scheme_account__metal_grade",
    ).order_by("ends_before", "scheme_account_id")
    if account_id is not None:
        periods = periods.filter(scheme_account_id=account_id)
    for period in periods:
        if get_customer_payment_availability(period.scheme_account).allowed:
            yield period
