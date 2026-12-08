from io import StringIO

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount
from django.contrib.sessions.models import Session
from django.core.exceptions import ValidationError
from django.core import mail
from django.core.management import call_command
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from accounts.deletion import remove_simple_customer
from accounts.models import CustomerAccountDeletionRequest
from schemes.tests.test_audit_exceptions import make_account, make_customer, make_owner


@override_settings(CUSTOMER_ACCOUNT_DELETION_ENABLED=True, CUSTOMER_ACCOUNT_DELETION_POLICY_VERSION="test-policy")
class SimpleCustomerRemovalTests(TestCase):
    def setUp(self):
        self.owner = make_owner()
        self.customer = make_customer(email="simple-removal@example.net")

    def remove(self, **changes):
        return remove_simple_customer(**(dict(customer_id=self.customer.pk, actor=self.owner,
            reason="Verified customer in the showroom", identity_confirmed=True) | changes))

    def test_simple_customer_is_removed_and_retries_keep_one_decision(self):
        user = self.customer.user
        EmailAddress.objects.update_or_create(user=user, email=user.email, defaults={"verified": True, "primary": True})
        SocialAccount.objects.create(user=user, provider="google", uid="local-google-fixture")
        client = Client()
        client.force_login(user)
        session_key = client.session.session_key
        original_email = user.email
        request, decision = self.remove()
        second, second_decision = self.remove()
        self.customer.refresh_from_db()
        user.refresh_from_db()
        self.assertEqual((request.pk, decision.pk), (second.pk, second_decision.pk))
        self.assertEqual(request.source, "OWNER_VERIFIED")
        self.assertEqual(request.status, "COMPLETED_WITH_RETENTION")
        self.assertEqual(decision.disposition["retain_profile_fields"], [])
        self.assertEqual(decision.notice.recipient_email, original_email)
        self.assertEqual(self.customer.full_name, "Removed customer")
        self.assertIsNotNone(self.customer.archived_at)
        self.assertFalse(user.is_active)
        self.assertFalse(user.has_usable_password())
        self.assertFalse(Session.objects.filter(session_key=session_key).exists())
        self.assertFalse(EmailAddress.objects.filter(user=user).exists())
        self.assertFalse(SocialAccount.objects.filter(user=user).exists())
        call_command("check_customer_account_deletions", stdout=StringIO())

    def test_funded_or_unused_agreement_still_requires_full_review(self):
        account = make_account(owner=self.owner, mode="GOLD")
        with self.assertRaisesMessage(ValidationError, "detailed privacy review"):
            self.remove(customer_id=account.customer_id)
        self.assertFalse(CustomerAccountDeletionRequest.objects.exists())

    def test_fast_removal_requires_customer_confirmation_and_owner_reauthentication(self):
        with self.assertRaises(ValidationError):
            self.remove(identity_confirmed=False)
        url = reverse("customer_remove_simple", args=[self.customer.pk])
        self.client.force_login(self.customer.user)
        self.assertEqual(self.client.get(url).status_code, 403)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(url).status_code, 302)
        self.assertFalse(CustomerAccountDeletionRequest.objects.exists())

    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_owner_can_complete_from_short_form_with_one_confirmation(self):
        self.client.force_login(self.owner)
        self.client.post(reverse("account_reauthenticate"), {"password": "OwnerPass123!"})
        url = reverse("customer_remove_simple", args=[self.customer.pk])
        self.assertContains(self.client.get(url), "Remove customer account")
        values = {"reason": "Verified customer in the showroom", "identity_confirmed": "on"}
        for _ in range(2):
            response = self.client.post(url, values)
            self.assertEqual(response.status_code, 302)
            self.assertContains(self.client.get(response.url), "Completed")
        self.assertEqual(len(mail.outbox), 1)
