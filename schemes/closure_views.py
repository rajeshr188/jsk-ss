"""Private agreement closure preparation and unfunded cancellation."""
import uuid
from decimal import Decimal

from django import forms
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.mail import send_mail
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_http_methods

from .closures import (
    cancel_unused_agreement, cancel_unused_agreement_directly, request_scheme_closure,
    review_scheme_closure, start_owner_settlement, stop_owner_collection,
)
from .closure_selectors import (
    closure_payment_review, closure_requests, require_no_money_attempts, require_unused_agreement, validate_closure_history,
)
from .eligibility import is_redemption_eligible
from .models import SchemeAccount
from .owner_dispositions import record_legacy_owner_disposition, showroom_refund_principal
from .permissions import owner_required
from .selectors import get_outstanding_entitlement


class ClosureForm(forms.Form):
    reason = forms.CharField(max_length=2000, widget=forms.Textarea(attrs={"rows": 3}),
        help_text="Explain the request or decision. This does not confirm jewellery delivery or a refund.")
    authorization_reference = forms.CharField(max_length=254, required=False,
        help_text="Owner-assisted requests/withdrawals require a retained reference to actual customer authorization. Do not enter passwords or payment secrets.")
    idempotency_key = forms.UUIDField(initial=uuid.uuid4, widget=forms.HiddenInput)
    action = forms.ChoiceField(choices=[], required=False)
    expected_sequence = forms.IntegerField(min_value=1, required=False, widget=forms.HiddenInput)
    request_id = forms.UUIDField(required=False, widget=forms.HiddenInput)

    def __init__(self, *args, owner, target=None, **kwargs):
        super().__init__(*args, **kwargs)
        if not owner:
            self.fields.pop("authorization_reference")
        if target is None:
            self.fields.pop("action")
            self.fields.pop("expected_sequence")
            self.fields.pop("request_id")
            if owner:
                self.fields["authorization_reference"].required = True
        else:
            choices = [("NOTE", "Add review note")] if owner else []
            if target.status == "PENDING":
                choices += [("ACCEPT", "Accept for closure — block new payments"), ("REJECT", "Reject before acceptance")] if owner else []
                choices += [("WITHDRAW", "Withdraw before acceptance")]
            self.fields["action"].choices = choices
            self.fields["action"].required = True
            self.fields["expected_sequence"].required = True
            self.fields["expected_sequence"].initial = target.events.count()
            self.fields["request_id"].required = True
            self.fields["request_id"].initial = target.pk


@never_cache
@owner_required
@require_GET
def closure_queue(request):
    page = Paginator(closure_requests().filter(status__in=["PENDING", "ACCEPTED"]), 25).get_page(request.GET.get("page"))
    return render(request, "schemes/closure_queue.html", {"page_obj": page})


class UnusedCancellationForm(forms.Form):
    request_id = forms.UUIDField(widget=forms.HiddenInput)
    expected_sequence = forms.IntegerField(min_value=1, widget=forms.HiddenInput)
    idempotency_key = forms.UUIDField(initial=uuid.uuid4, widget=forms.HiddenInput)
    reason = forms.CharField(max_length=2000, widget=forms.Textarea(attrs={"rows": 3}))
    confirm_unused_cancellation = forms.BooleanField(
        label="Cancel this unused agreement permanently; keep the customer's login and records.",
        help_text="The server rechecks all history. This is not a refund or jewellery settlement; a new saving cycle needs a new agreement.")


class DirectCancellationForm(UnusedCancellationForm):
    request_id = None
    expected_sequence = None


class NoMoneyClosureForm(UnusedCancellationForm):
    request_id = forms.UUIDField(required=False, widget=forms.HiddenInput)
    expected_sequence = forms.IntegerField(required=False, min_value=1, widget=forms.HiddenInput)
    confirm_unused_cancellation = forms.BooleanField(
        label="Close this agreement and keep the payment attempt history.",
    )


class StartSettlementForm(forms.Form):
    idempotency_key = forms.UUIDField(initial=uuid.uuid4, widget=forms.HiddenInput)
    reason = forms.CharField(max_length=2000, widget=forms.Textarea(attrs={"rows": 2}))
    authorization_reference = forms.CharField(max_length=254, label="Customer authorization reference",
        help_text="Record the reference for consent obtained at the showroom or through a verified customer contact.")
    confirm_start = forms.BooleanField(label="I confirm the customer authorized closure. This stops new contributions.")


class StopPaymentsForm(forms.Form):
    idempotency_key = forms.UUIDField(initial=uuid.uuid4, widget=forms.HiddenInput)
    reason = forms.CharField(max_length=2000, widget=forms.Textarea(attrs={"rows": 2}))


class LegacyHandoverForm(StopPaymentsForm):
    expected_balance = forms.DecimalField(max_digits=18, decimal_places=6, widget=forms.HiddenInput)
    reference = forms.CharField(max_length=120, label="Invoice or sales reference")
    confirmed = forms.BooleanField(label="I confirm the showroom handed over the jewellery for the full recorded balance.")


class LegacyRefundForm(LegacyHandoverForm):
    reference = forms.CharField(max_length=120, label="Refund receipt reference")
    refunded_on = forms.DateField(label="Date the customer received the refund", widget=forms.DateInput(attrs={"type": "date"}))
    refund_amount = forms.DecimalField(label="Amount already returned (INR)", max_digits=14, decimal_places=2,
        min_value=Decimal("0.01"))
    confirmed = forms.BooleanField(label="I confirm the showroom already returned the full amount to the customer.")


def _cancel_notice(account, *, with_attempts=False):
    if not account.customer.user.is_active or not account.customer.email:
        return False
    attempt_note = "The payment attempts remain on record. " if with_attempts else ""
    return bool(send_mail(
        "Your savings agreement was closed",
        f"Your savings agreement {account.scheme_number} was closed by the showroom. "
        f"{attempt_note}"
        "No payment was received and no jewellery settlement or refund was recorded. Your login and any other "
        "agreements are unchanged. Contact the showroom if you have questions.",
        settings.DEFAULT_FROM_EMAIL, [account.customer.email], fail_silently=True,
    ))


@never_cache
@login_required
@require_http_methods(["GET", "POST"])
def closure_workspace(request, scheme_number):
    owner = request.user.is_superuser or request.user.role == "OWNER"
    if not request.user.is_active or (not owner and request.user.role != "CUSTOMER"):
        raise PermissionDenied
    accounts = SchemeAccount.objects.select_related("customer__user", "metal_grade", "configuration_snapshot", "plan")
    if not owner:
        accounts = accounts.filter(customer__user=request.user).filter(
            Q(configuration_snapshot__isnull=False) | Q(status=SchemeAccount.Status.CANCELLED)
            | Q(closure_requests__source="OWNER_DIRECT"),
        ).distinct()
    account = get_object_or_404(accounts, scheme_number=scheme_number)
    configured = bool(account.configuration_snapshot_id)
    history = closure_requests().filter(scheme_account=account)
    target = history.filter(status__in=["PENDING", "ACCEPTED"]).first()
    # Replays/competing decisions must be checked against the original request,
    # never reinterpreted as creation after somebody else closes a request.
    if request.method == "POST" and request.POST.get("request_id"):
        try:
            target_id = uuid.UUID(request.POST["request_id"])
        except ValueError:
            raise PermissionDenied from None
        target = get_object_or_404(history, pk=target_id)
    operation = request.POST.get("operation", "") if request.method == "POST" else ""
    cancellation_post = operation == "cancel_unused"
    direct_post = operation in {"cancel_direct", "close_no_money"}
    with_attempts = operation == "close_no_money"
    for_payment_review = operation == "hold_for_payment_review"
    settlement_post = operation == "start_settlement" or for_payment_review
    owner_stop = operation in ("stop_payments", "prepare_owner_redemption")
    legacy_handover = operation == "record_legacy_handover"
    legacy_refund = operation == "record_legacy_refund"
    if operation and not (direct_post or cancellation_post or settlement_post or owner_stop or legacy_handover or legacy_refund):
        raise PermissionDenied
    if operation and not owner:
        raise PermissionDenied
    if request.method == "POST" and not configured and not (
            operation == "stop_payments" or legacy_handover or legacy_refund or (direct_post and target is None)):
        raise PermissionDenied
    can_submit = configured and account.status not in ("REDEEMED", "CANCELLED") and (target is None or target.status == "PENDING" or (owner and target.status == "ACCEPTED"))
    form = ClosureForm(request.POST if request.method == "POST" and not operation else None, owner=owner, target=target)
    cancel_form = UnusedCancellationForm(request.POST if cancellation_post else None, auto_id="cancel_%s", initial={
        "request_id": target.pk if target else None,
        "expected_sequence": target.events.count() if target else None,
    })
    direct_form = DirectCancellationForm(request.POST if direct_post and not with_attempts else None, auto_id="direct_%s")
    no_money_form = NoMoneyClosureForm(request.POST if with_attempts else None, auto_id="no_money_%s",
        initial={"request_id": target.pk, "expected_sequence": target.events.count()} if target else None)
    settlement_form = StartSettlementForm(request.POST if settlement_post else None, auto_id="settlement_%s")
    stop_form = StopPaymentsForm(request.POST if owner_stop else None, auto_id="stop_%s")
    handover_form = LegacyHandoverForm(request.POST if legacy_handover else None, auto_id="handover_%s")
    refund_form = LegacyRefundForm(request.POST if legacy_refund else None, auto_id="refund_%s")
    if owner_stop:
        if stop_form.is_valid():
            try:
                if operation == "prepare_owner_redemption" and (not configured or not account.metal_grade_id):
                    raise ValidationError("Use the settlement action for this agreement type.")
                request_row = stop_owner_collection(account_id=account.pk, actor=request.user, **stop_form.cleaned_data)
            except ValidationError as error:
                stop_form.add_error(None, error)
            else:
                messages.success(request, "New payments stopped. The recorded balance is unchanged.")
                if operation == "prepare_owner_redemption":
                    return redirect("schemes:configured_settlement", request_id=request_row.pk)
                return redirect("schemes:closure_workspace", scheme_number=account.scheme_number)
    elif legacy_handover or legacy_refund:
        selected = refund_form if legacy_refund else handover_form
        if selected.is_valid():
            try:
                record_legacy_owner_disposition(account_id=account.pk, actor=request.user, **selected.cleaned_data)
            except ValidationError as error:
                selected.add_error(None, error)
            else:
                messages.success(request, "The completed showroom transaction was recorded and the agreement closed.")
                return redirect("schemes:closure_workspace", scheme_number=account.scheme_number)
    elif direct_post:
        selected = no_money_form if with_attempts else direct_form
        if selected.is_valid():
            try:
                values = {key: selected.cleaned_data[key] for key in ("reason", "idempotency_key")}
                if selected.cleaned_data.get("request_id"):
                    cancel_unused_agreement(request_id=target.pk, actor=request.user,
                        expected_sequence=selected.cleaned_data["expected_sequence"], with_attempts=True, **values)
                    created = False
                else:
                    _, created = cancel_unused_agreement_directly(account_id=account.pk, actor=request.user,
                        with_attempts=with_attempts, **values)
            except ValidationError as error:
                selected.add_error(None, error)
            else:
                messages.success(request, "Agreement closed. Customer login and agreement history are retained.")
                if created and not _cancel_notice(account, with_attempts=with_attempts):
                    messages.warning(request, "The cancellation is recorded. Please notify the customer directly.")
                return redirect("schemes:closure_workspace", scheme_number=account.scheme_number)
    elif settlement_post:
        if settlement_form.is_valid():
            values = settlement_form.cleaned_data.copy()
            values.pop("confirm_start")
            try:
                closing = start_owner_settlement(account_id=account.pk, actor=request.user,
                    for_payment_review=for_payment_review, **values)
            except ValidationError as error:
                settlement_form.add_error(None, error)
            else:
                if for_payment_review:
                    messages.success(request, "Closure review started. New contributions are stopped while the payment is investigated.")
                    return redirect("schemes:closure_workspace", scheme_number=account.scheme_number)
                messages.success(request, "Closure authorized. Review the exact balance and record fulfilment to finish.")
                return redirect("schemes:configured_settlement", request_id=closing.pk)
    elif cancellation_post:
        if target is None:
            cancel_form.add_error(None, "Select an accepted closure first.")
        elif cancel_form.is_valid():
            values = cancel_form.cleaned_data.copy()
            values.pop("confirm_unused_cancellation")
            try:
                cancel_unused_agreement(actor=request.user, **values)
            except ValidationError as error:
                cancel_form.add_error(None, error)
            else:
                messages.success(request, "Unused agreement cancelled. No redemption or refund was created; customer login and records are retained.")
                return redirect("schemes:closure_workspace", scheme_number=account.scheme_number)
    elif request.method == "POST":
        if not can_submit:
            form.add_error(None, "This closure is no longer open for that action. Reload to review its history.")
        elif form.is_valid():
            values = form.cleaned_data.copy()
            try:
                if target:
                    request_id = values.pop("request_id")
                    review_scheme_closure(request_id=request_id, actor=request.user, **values)
                else:
                    request_scheme_closure(account_id=account.pk, actor=request.user, **values)
            except ValidationError as error:
                form.add_error(None, error)
            else:
                messages.success(request, "Closure evidence recorded. No settlement, refund or account cancellation has been performed.")
                return redirect("schemes:closure_workspace", scheme_number=account.scheme_number)
    integrity_error = False
    if target:
        try:
            validate_closure_history(target)
        except ValidationError:
            integrity_error = True
    unused = False
    no_money = False
    balance = None
    payments = closure_payment_review(account) if owner else {}
    payment_attention = any(payments.get(key) for key in ("pending_payments", "allocation_gaps", "unresolved_webhooks"))
    if owner:
        try:
            balance = get_outstanding_entitlement(account)
        except ValidationError:
            integrity_error = True
        if not integrity_error and account.status in ("ACTIVE", "REDEMPTION_ELIGIBLE"):
            try:
                require_unused_agreement(account)
            except ValidationError:
                if (target is None or (configured and target.status == "ACCEPTED")) and payments["payment_history"]:
                    try:
                        require_no_money_attempts(account)
                    except ValidationError:
                        pass
                    else:
                        no_money = True
            else:
                unused = True
    actionable = owner and account.status in ("ACTIVE", "REDEMPTION_ELIGIBLE") and not integrity_error
    legacy_metal = actionable and not configured and account.metal_grade_id and balance is not None and balance > 0
    can_record_legacy_handover = legacy_metal and not payment_attention and is_redemption_eligible(
        eligible_from=account.eligible_from, as_of=timezone.localdate(),
    )
    refund_principal = showroom_refund_principal(account) if legacy_metal and not payment_attention else None
    can_record_legacy_refund = refund_principal and not account.redemptions.exists()
    handover_form.initial["expected_balance"] = balance
    refund_form.initial.update(expected_balance=balance, refund_amount=refund_principal)
    return render(request, "schemes/closure_workspace.html", {"scheme_account": account, "history": history,
        "target": target, "form": form, "can_submit": can_submit, "owner_view": owner, "balance": balance,
        "direct_form": direct_form, "settlement_form": settlement_form, "no_money_form": no_money_form,
        "can_close_no_money": no_money,
        "closed_without_money": account.closed_without_money,
        "configured": configured, "stop_form": stop_form, "handover_form": handover_form, "refund_form": refund_form,
        "can_stop_payments": actionable and (target is None or target.status == "PENDING"),
        "can_prepare_owner_redemption": (actionable and configured and account.metal_grade_id
            and balance is not None and balance > 0 and not payment_attention),
        "can_record_legacy_handover": can_record_legacy_handover,
        "can_record_legacy_refund": can_record_legacy_refund,
        "hold_for_payment_review": for_payment_review or (owner and target is None and can_submit
            and payments["payment_history"] and not no_money and (payment_attention or not balance)),
        "can_cancel_direct": owner and unused and target is None,
        "can_start_settlement": owner and target is None and can_submit and balance is not None and balance > 0
            and not integrity_error and not payment_attention,
        "cancel_form": cancel_form,
        "can_cancel": owner and configured and target is not None and ((unused and target.status == "ACCEPTED") or cancellation_post),
        "integrity_error": integrity_error, "payment_review": {
            name.replace("_", " ").capitalize(): value for name, value in payments.items()},
        "payment_attention": payment_attention,
        "pending_checkouts": account.contributions.filter(
            status="PENDING", payment_gateway="razorpay", gateway_order_id__isnull=False,
        ).exclude(gateway_order_id="").only("pk").order_by("pk")[:5] if owner and payments["pending_payments"] else (),
        "uncertain_checkouts": account.contributions.filter(
            optional_order_request__isnull=False, optional_order_request__binding__isnull=True,
        ).only("pk").order_by("pk")[:5] if owner and payments["payment_history"] else ()})
