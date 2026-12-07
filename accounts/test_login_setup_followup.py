from datetime import timedelta

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount
from django.core import mail
from django.db import connection
from django.db.migrations.loader import MigrationLoader
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from accounts.models import CustomerInvitation, GoogleSignInFollowUp
from accounts.selectors import get_activation_attention, google_signin_followups_due
from accounts.services import issue_customer_invitation
from accounts.test_plan_applications import APPLICATION_SETTINGS, ApplicationFixtures
from accounts.test_social_auth import GOOGLE_SETTINGS
from schemes.models import Contribution, SchemeAccount


@override_settings(**(APPLICATION_SETTINGS | GOOGLE_SETTINGS))
class LoginSetupFollowUpTests(ApplicationFixtures, TestCase):
    def setUp(self):
        super().setUp()
        self.account, _ = self.approve(self.ready())
        self.user = self.account.customer.user
        self.invitation, self.raw_token = issue_customer_invitation(user=self.user, created_by=self.owner)
        self.dismiss = reverse("schemes:owner_dismiss_login_setup", args=[self.invitation.pk])
        self.queue = reverse("schemes:owner_activation_queue")

    def expire(self):
        CustomerInvitation.objects.filter(pk=self.invitation.pk).update(
            expires_at=timezone.now() - timedelta(minutes=1))

    def activate(self):
        activate = reverse("customer_invitation_accept", args=[self.invitation.pk, self.raw_token])
        password = "fictional-setup-followup-password"
        self.assertEqual(self.client.post(activate, {"new_password1": password, "new_password2": password}).status_code, 302)
        self.assertTrue(self.client.login(email=self.user.email, password=password))

    def test_expired_setup_dismissal_is_audited_and_preserves_the_agreement(self):
        self.expire()
        self.client.force_login(self.owner)
        before = SchemeAccount.objects.values().get(pk=self.account.pk)
        self.assertContains(self.client.get(self.queue), "Dismiss expired setup")
        page = self.client.get(self.dismiss)
        self.assertContains(page, "Confirm dismissal")
        self.assertIn("no-store", page.headers["Cache-Control"])
        self.assertTrue(get_activation_attention().exists())
        self.assertEqual(self.client.post(self.dismiss, {"reason": ""}).status_code, 200)
        initial_mail_count = len(mail.outbox)
        for reason in ["Customer declined the setup link", "Stale retry"]:
            self.assertRedirects(self.client.post(self.dismiss, {"reason": reason}), self.queue)
        self.invitation.refresh_from_db()
        self.assertEqual(self.invitation.dismissal_reason, "Customer declined the setup link")
        self.assertEqual(self.invitation.dismissed_by_id, self.owner.pk)
        self.assertGreaterEqual(self.invitation.revoked_at, self.invitation.expires_at)
        self.assertFalse(get_activation_attention().exists())
        self.assertEqual(SchemeAccount.objects.values().get(pk=self.account.pk), before)
        self.assertEqual(len(mail.outbox), initial_mail_count)
        self.assertFalse(Contribution.objects.exists())
        replacement, _ = issue_customer_invitation(user=self.user, created_by=self.owner)
        self.assertNotEqual(replacement.pk, self.invitation.pk)

    def test_live_replaced_or_unauthorized_invitation_cannot_be_dismissed(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.post(self.dismiss, {"reason": "Unauthorized"}).status_code, 403)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(self.dismiss).status_code, 404)
        self.assertContains(self.client.post(self.dismiss, {"reason": "Live link"}), "Only the latest expired setup")
        self.expire()
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.force_login(self.owner)
        self.assertEqual(csrf_client.post(self.dismiss, {"reason": "No CSRF"}).status_code, 403)
        issue_customer_invitation(user=self.user, created_by=self.owner)
        self.assertContains(self.client.post(self.dismiss, {"reason": "Old link"}), "Only the latest expired setup")
        self.invitation.refresh_from_db()
        self.assertEqual(self.invitation.dismissal_reason, "")

    def test_google_prompt_and_owner_followup_stop_once_linked(self):
        self.assertFalse(google_signin_followups_due().exists())
        self.activate()
        dashboard = reverse("schemes:my_schemes")
        self.assertContains(self.client.get(dashboard), "Set up Google sign-in")
        self.assertEqual(list(google_signin_followups_due()), [self.user])
        followup = reverse("schemes:owner_google_signin_followup", args=[self.account.customer_id])
        self.assertEqual(self.client.post(followup).status_code, 403)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(followup).status_code, 405)
        self.assertContains(self.client.get(self.queue), "Record follow-up")
        self.assertEqual(self.client.post(followup).status_code, 302)
        record = GoogleSignInFollowUp.objects.get(user=self.user)
        self.assertEqual(record.recorded_by_id, self.owner.pk)
        self.client.post(followup)
        record.refresh_from_db()
        self.assertFalse(google_signin_followups_due().exists())
        self.assertTrue(google_signin_followups_due(at=record.recorded_at + timedelta(days=14)).exists())
        SocialAccount.objects.create(user=self.user, provider="google", uid="synthetic-google-subject")
        self.assertFalse(google_signin_followups_due(at=record.recorded_at + timedelta(days=14)).exists())
        self.client.login(email=self.user.email, password="fictional-setup-followup-password")
        self.assertNotContains(self.client.get(dashboard), "Set up Google sign-in")

    def test_unverified_and_closed_agreements_are_excluded(self):
        self.activate()
        with self.settings(CUSTOMER_GOOGLE_LOGIN_ENABLED=False):
            self.assertFalse(google_signin_followups_due().exists())
        EmailAddress.objects.filter(user=self.user).update(verified=False)
        self.assertFalse(google_signin_followups_due().exists())
        EmailAddress.objects.filter(user=self.user).update(verified=True)
        SchemeAccount.objects.filter(pk=self.account.pk).update(status=SchemeAccount.Status.REDEEMED)
        self.assertFalse(google_signin_followups_due().exists())

    def test_previous_invitation_model_can_write_after_additive_migration(self):
        before = MigrationLoader(connection).project_state(("accounts", "0010_owner_registration_expiry"))
        historical = before.apps.get_model("accounts", "CustomerInvitation")
        invitation = historical.objects.create(
            user_id=self.user.pk,
            email=self.user.email,
            created_by_id=self.owner.pk,
            created_by_label="Rollback rehearsal",
            expires_at=timezone.now() + timedelta(hours=1),
            token_digest="a" * 64,
        )
        stored = CustomerInvitation.objects.get(pk=invitation.pk)
        self.assertEqual(stored.dismissed_by_label, "")
        self.assertEqual(stored.dismissal_reason, "")
