import uuid
from datetime import timedelta
from decimal import Decimal
from io import StringIO

from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from schemes.closure_selectors import validate_closure_history
from schemes.models import Contribution, Redemption
from schemes.owner_dispositions import record_legacy_owner_disposition
from schemes.selectors import get_metal_balance, get_owner_liability_summary, get_scheme_statement
from schemes.services import (
    complete_redemption, publish_scheme_rate, record_in_store_cash_contribution,
    reverse_redemption, validate_contribution_allowed,
)
from schemes.tests.test_audit_exceptions import make_account, make_owner, make_plan
from schemes.tests.test_scheme_closures import ClosureFixture


@override_settings(IN_STORE_CASH_CONTRIBUTIONS_ENABLED=True)
class LegacyOwnerDispositionTests(TestCase):
    def setUp(self):
        self.owner = make_owner()
        plan = make_plan()
        plan.allow_contributions_after_eligibility = True
        plan.save(update_fields=["allow_contributions_after_eligibility"])
        self.account = make_account(mode="GOLD", owner=self.owner, plan=plan)
        rate = publish_scheme_rate(metal_grade=self.account.metal_grade,
            rate_per_gram=Decimal("10000"), published_by=self.owner)
        self.payment = record_in_store_cash_contribution(scheme_account=self.account, amount=Decimal("500"),
            expected_scheme_rate_id=rate.pk, received_by=self.owner, idempotency_key=uuid.uuid4())
        self.client.force_login(self.owner)
        self.url = reverse("schemes:closure_workspace", args=[self.account.scheme_number])

    def values(self, **changes):
        return dict(account_id=self.account.pk, actor=self.owner, reason="Completed at showroom",
            reference="SHOWROOM-TEST-001", expected_balance=Decimal("0.050000"),
            idempotency_key=uuid.uuid4(), confirmed=True) | changes

    def test_owner_can_stop_new_payments_and_later_record_full_handover(self):
        self.assertRedirects(self.client.post(self.url, {"operation": "stop_payments",
            "idempotency_key": uuid.uuid4(), "reason": "Awaiting handover"}), self.url)
        self.account.refresh_from_db()
        self.assertEqual(get_metal_balance(self.account), Decimal("0.05"))
        self.assertFalse(Redemption.objects.exists())
        with self.assertRaises(ValidationError):
            validate_contribution_allowed(self.account, Decimal("500"))
        self.assertRedirects(self.client.get(reverse("schemes:redemption_create", args=[self.account.scheme_number])), self.url)
        response = self.client.post(self.url, {"operation": "record_legacy_handover",
            "reason": "Jewellery collected", "reference": "INV-500",
            "expected_balance": "0.050000", "confirmed": "on", "idempotency_key": uuid.uuid4()})
        self.assertRedirects(response, self.url)
        self.account.refresh_from_db()
        redemption = self.account.redemptions.get()
        self.assertEqual(self.account.status, "REDEEMED")
        self.assertEqual(redemption.settlement_type, Redemption.SettlementType.JEWELLERY_PURCHASE)
        self.assertEqual(redemption.owner_closure_event.request.source, "OWNER_DIRECT")
        self.assertEqual(validate_closure_history(redemption.owner_closure_event.request), 3)
        self.assertEqual(get_metal_balance(self.account), 0)

    def test_completed_refund_debits_the_metal_ledger_once_and_labels_the_statement(self):
        values = self.values(refund_amount=Decimal("500"), refunded_on=timezone.localdate())
        with self.assertRaises(ValidationError):
            record_legacy_owner_disposition(**(values | {"refund_amount": Decimal("499")}))
        with self.assertRaises(ValidationError):
            record_legacy_owner_disposition(**(values | {"refunded_on": timezone.localdate() - timedelta(days=1)}))
        with self.assertRaises(ValidationError):
            record_legacy_owner_disposition(**(values | {"actor": self.account.customer.user}))
        record = record_legacy_owner_disposition(**values)
        self.assertEqual(record_legacy_owner_disposition(**values).pk, record.pk)
        self.account.refresh_from_db()
        self.payment.refresh_from_db()
        self.assertEqual(self.payment.status, Contribution.Status.PAID)
        self.assertEqual(self.account.effective_status_label, "Closed after refund")
        self.assertEqual(record.showroom_refund_amount, Decimal("500"))
        self.assertEqual(record.settlement_type, Redemption.SettlementType.SHOWROOM_REFUND)
        statement = get_scheme_statement(self.account)
        self.assertEqual(statement.remaining_entitlement, 0)
        self.assertIn("Completed showroom refund", [row.description for row in statement.entries])
        self.assertEqual(sum(row.quantity for row in get_owner_liability_summary().metal_grades), 0)
        self.assertContains(self.client.get(self.url), "Closed after refund")
        call_command("check_scheme_closures", stdout=StringIO())
        self.client.force_login(self.account.customer.user)
        customer_page = self.client.get(reverse("schemes:my_scheme_detail", args=[self.account.scheme_number]))
        self.assertContains(customer_page, "Refund completed")
        self.assertContains(customer_page, "Amount refunded")
        self.assertContains(customer_page, record.external_reference)
        self.assertNotContains(customer_page, "Settlement records")

    def test_customer_can_expand_preserved_legacy_redemption_correction(self):
        partial = complete_redemption(scheme_account=self.account, settlement_type=Redemption.SettlementType.JEWELLERY_PURCHASE,
            amount=Decimal("0.020000"), processed_by=self.owner, idempotency_key=uuid.uuid4(),
            external_reference="OLD-INVOICE")
        reverse_redemption(redemption=partial, processed_by=self.owner, reason="Historical entry corrected")
        self.client.force_login(self.account.customer.user)
        response = self.client.get(reverse("schemes:my_scheme_detail", args=[self.account.scheme_number]))
        self.assertContains(response, '<summary class="fw-semibold">Settlement records</summary>')
        self.assertContains(response, "Historical entry corrected")
        self.assertContains(response, "OLD-INVOICE")
        self.assertNotContains(response, "Redemption completed")


@override_settings(IN_STORE_CASH_CONTRIBUTIONS_ENABLED=True)
class ConfiguredOwnerHandoverTests(ClosureFixture, TestCase):
    def test_owner_records_handover_without_customer_request_or_reference(self):
        self.cash()
        page_url = reverse("schemes:my_scheme_detail", args=[self.account.scheme_number])
        self.client.force_login(self.account.customer.user)
        open_agreement = self.client.get(page_url)
        self.assertNotContains(open_agreement, "Settlement records")
        self.assertNotContains(open_agreement, "Redemption completed")
        self.client.force_login(self.owner)
        owner_url = reverse("schemes:closure_workspace", args=[self.account.scheme_number])
        start = self.client.post(owner_url, {"operation": "prepare_owner_redemption",
            "reason": "Prepare in-store handover", "idempotency_key": uuid.uuid4()})
        self.assertEqual(start.status_code, 302)
        self.assertEqual(self.account.closure_requests.get().source, "OWNER_DIRECT")
        preview = self.client.get(start.url)
        self.assertNotContains(preview, 'name="authorization_reference"')
        token = preview.context["form"].initial["preview_token"]
        self.assertRedirects(self.client.post(start.url, {"preview_token": token, "invoice_reference": "INV-900",
            "reason": "Jewellery delivered", "confirmed": "on", "idempotency_key": uuid.uuid4()}), start.url)
        self.account.refresh_from_db()
        self.assertEqual(self.account.status, "REDEEMED")
        self.assertEqual(self.account.redemptions.get().external_reference, "INV-900")
        self.client.force_login(self.account.customer.user)
        completed = self.client.get(page_url)
        self.assertContains(completed, "Redemption completed")
        self.assertContains(completed, "Invoice reference")
        self.assertContains(completed, "INV-900")
        self.assertNotContains(completed, "Settlement records")
