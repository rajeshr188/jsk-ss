from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone

from accounts.models import CustomerAccountDeletionRequest
from accounts.services import _revoke_user_sessions
from .models import AuditEvent, Customer, SchemeEnrolmentRequest
from .services import _validate_owner, record_audit_event


@transaction.atomic
def update_customer_operations(*, customer_id, actor, action, reason):
    user_model = get_user_model()
    actor = user_model.objects.filter(pk=getattr(actor, "pk", None)).first()
    _validate_owner(actor)
    if action not in {"archive", "restore", "disable_login", "enable_login"}:
        raise ValidationError("Choose a customer operation.")
    if not isinstance(reason, str) or not 1 <= len(reason.strip()) <= 1000:
        raise ValidationError("Enter a reason of at most 1,000 characters.")
    customer = Customer.objects.select_for_update().get(pk=customer_id)
    user = user_model.objects.select_for_update().get(pk=customer.user_id)
    if user.role != user_model.Role.CUSTOMER or user.is_staff or user.is_superuser or user.privacy_erased_at:
        raise ValidationError("This customer record requires privacy or account review.")
    if CustomerAccountDeletionRequest.objects.filter(
        customer=customer, status__in=CustomerAccountDeletionRequest.OPEN_STATUSES,
    ).exists():
        raise ValidationError("Use the open account privacy review for this customer.")

    now = timezone.now()
    revoked = 0
    if action in {"archive", "restore"}:
        archiving = action == "archive"
        if bool(customer.archived_at) == archiving:
            return False
        if archiving and (
            customer.scheme_accounts.exclude(status__in=["REDEEMED", "CANCELLED"]).exists()
            or SchemeEnrolmentRequest.objects.filter(customer=customer, status="PENDING_OWNER_REVIEW").exists()
        ):
            raise ValidationError("Review open agreements and pending enrolment requests before archiving.")
        customer.archived_at = now if archiving else None
        customer.save(update_fields=["archived_at", "updated_at"])
    else:
        disabling = action == "disable_login"
        if disabling and not user.is_active:
            return False
        if not disabling and (user.is_active or not customer.owner_login_suspended_at):
            raise ValidationError("Only a login disabled from this workspace can be re-enabled here.")
        customer.owner_login_suspended_at = now if disabling else None
        customer.save(update_fields=["owner_login_suspended_at", "updated_at"])
        user.is_active = not disabling
        user.save(update_fields=["is_active"])
        if disabling:
            revoked = _revoke_user_sessions(user)

    record_audit_event(action=AuditEvent.Action.CUSTOMER_OPERATIONS, actor=actor, reason=reason,
        details={"customer_id": customer.pk, "operation": action, "revoked_sessions": revoked})
    return True
