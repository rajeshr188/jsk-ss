from io import StringIO

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount
from django.contrib.sessions.models import Session
from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse

from schemes.models import AuditEvent
from schemes.tests.test_audit_exceptions import make_customer, make_owner


class CustomerOperationsTests(TestCase):
    def setUp(self):
        self.owner = make_owner()
        self.customer = make_customer()
        self.client.force_login(self.owner)
        self.action_url = reverse("schemes:customer_operations", args=[self.customer.pk])
        self.list_url = reverse("schemes:customer_list")

    def change(self, action):
        return self.client.post(self.action_url, {"action": action, "reason": "Reviewed with the customer"})

    def test_archive_is_reversible_and_separate_from_login(self):
        self.assertEqual(self.change("archive").status_code, 302)
        self.customer.refresh_from_db()
        self.assertIsNotNone(self.customer.archived_at)
        self.assertTrue(self.customer.user.is_active)
        self.assertNotContains(self.client.get(self.list_url), self.customer.customer_number)
        self.assertContains(self.client.get(self.list_url + "?status=archived"), self.customer.customer_number)
        self.change("restore")
        self.customer.refresh_from_db()
        self.assertIsNone(self.customer.archived_at)
        self.assertEqual(AuditEvent.objects.filter(action="CUSTOMER_OPERATIONS").count(), 2)

    def test_owner_disables_login_and_revokes_sessions_without_archiving(self):
        customer_client = Client()
        customer_client.force_login(self.customer.user)
        key = customer_client.session.session_key
        self.assertEqual(customer_client.post(self.action_url, {"action": "disable_login"}).status_code, 403)
        self.assertEqual(self.change("disable_login").status_code, 302)
        self.assertFalse(Session.objects.filter(session_key=key).exists())
        self.customer.refresh_from_db()
        self.assertFalse(self.customer.user.is_active)
        self.assertIsNone(self.customer.archived_at)
        self.assertIsNotNone(self.customer.owner_login_suspended_at)
        self.change("enable_login")
        self.customer.refresh_from_db()
        self.assertTrue(self.customer.user.is_active)
        self.assertIsNone(self.customer.owner_login_suspended_at)

    def test_suspension_retains_google_binding_without_flagging_an_unexplained_inactive_link(self):
        user = self.customer.user
        EmailAddress.objects.update_or_create(user=user, email=user.email, defaults={"verified": True, "primary": True})
        link = SocialAccount.objects.create(user=user, provider="google", uid="suspended-customer-fixture")
        self.change("disable_login")
        self.assertTrue(SocialAccount.objects.filter(pk=link.pk).exists())
        output = StringIO()
        call_command("check_customer_google_login", stdout=output)
        self.assertIn("inactive_links=0", output.getvalue())
