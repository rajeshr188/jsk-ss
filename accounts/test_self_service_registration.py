from datetime import timedelta
from decimal import Decimal
from importlib import import_module
from types import SimpleNamespace
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from allauth.account.models import EmailAddress
from allauth.socialaccount.models import SocialAccount, SocialToken
from allauth.socialaccount.providers.google.views import GoogleOAuth2Adapter
from django.core import mail
from django.core.exceptions import ValidationError
from django.db import connection
from django.db.migrations.loader import MigrationLoader
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from schemes.models import Contribution, Customer, SchemeAccount, SchemeEnrolmentRequest, SchemePlan
from schemes.services import enroll_customer_from_request
from schemes.tests.grade_helpers import grade_for_mode

from .models import CustomerRegistration, CustomUser, SelfServiceRegistration
from .self_service_views import policy_version
from .services import submit_customer_registration
from .test_social_auth import GOOGLE_SETTINGS


@override_settings(
    **GOOGLE_SETTINGS,
    CUSTOMER_SELF_SERVICE_REGISTRATION_ENABLED=True,
    CUSTOMER_ENROLMENT_REQUESTS_ENABLED=True,
    PUBLIC_CUSTOMER_REGISTRATION_ENABLED=True,
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
    PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"],
)
class SelfServiceRegistrationTests(TestCase):
    def setUp(self):
        self.plan = SchemePlan.objects.create(
            name="Flexible 22K", code="SELF-SERVICE-GOLD",
            minimum_months=12, default_months=12,
            amount_rule=SchemePlan.AmountRule.VARIABLE,
            frequency_rule=SchemePlan.FrequencyRule.ONCE_PER_MONTH,
            minimum_contribution=Decimal("500"), maximum_contribution=Decimal("5000"),
            active=True, publicly_listed=True,
        )
        self.grade = grade_for_mode(self.plan, SchemeAccount.SavingsMode.GOLD, code="GOLD_22K_916")

    def _details(self, **overrides):
        values = {
            "full_name": "Sample Customer", "mobile_number": "9000000182",
            "address": "12 Sample Road, Vellore",
            "password1": "unusual-synthetic-test-password",
            "password2": "unusual-synthetic-test-password",
            "accept_policies": "on", "policy_version": policy_version(),
        }
        values.update(overrides)
        return values

    def _email_start(self, email="sample@example.net"):
        response = self.client.post(reverse("self_service_plan", args=[self.plan.pk]), {"email": email})
        self.assertRedirects(response, reverse("self_service_submitted"))
        return response

    def _verify_path(self):
        return urlsplit(mail.outbox[-1].body.splitlines()[2]).path

    def _google_callback(self, email, subject="example-google-subject", verified=True, **claims):
        response = self.client.post(reverse("self_service_google_plan", args=[self.plan.pk]))
        self.assertEqual(urlsplit(response.url).hostname, "accounts.google.com")
        state = parse_qs(urlsplit(response.url).query)["state"][0]
        with (
            patch.object(GoogleOAuth2Adapter, "get_access_token_data", return_value={"access_token": "synthetic"}),
            patch.object(GoogleOAuth2Adapter, "_fetch_user_info", return_value={
                "sub": subject, "email": email, "email_verified": verified, **claims,
            }),
        ):
            return self.client.get(reverse("google_callback"), {"state": state, "code": "synthetic"})

    def _assert_no_financial_records(self):
        self.assertFalse(SchemeAccount.objects.exists())
        self.assertFalse(Contribution.objects.exists())

    @override_settings(CUSTOMER_SELF_SERVICE_WELCOME_EMAIL_ENABLED=True)
    def test_completed_signup_sends_one_plan_guide_after_commit(self):
        self._email_start()
        self.client.post(self._verify_path())
        complete = reverse("self_service_complete")
        with self.captureOnCommitCallbacks(execute=True):
            self.client.post(complete, self._details())
        self.assertEqual(len(mail.outbox), 2)
        self.assertIn("No payment is due while you wait for approval", mail.outbox[-1].body)
        self.assertIn(reverse("schemes:scheme_enrolment_request_create", args=[self.plan.pk]), mail.outbox[-1].body)
        with self.captureOnCommitCallbacks(execute=True):
            self.client.post(complete, self._details())
        self.assertEqual(len(mail.outbox), 2)
        self._assert_no_financial_records()

    @override_settings(CUSTOMER_SELF_SERVICE_REGISTRATION_ENABLED=False)
    def test_disabled_entry_keeps_the_legacy_offer_path(self):
        self.assertEqual(self.client.get(reverse("self_service_start")).status_code, 404)
        self.assertEqual(self.client.post(reverse("self_service_google")).status_code, 404)
        response = self.client.get(reverse("plan_apply", args=[self.plan.pk]))
        self.assertEqual(response.url, f'{reverse("customer_registration")}?plan={self.plan.pk}')
        self.assertNotContains(self.client.get(reverse("home")), f'href="{reverse("self_service_start")}"')
        login = self.client.get(reverse("account_login"))
        self.assertNotContains(login, f'href="{reverse("self_service_start")}"')
        self.assertContains(login, "Choose a plan to apply")

    def test_home_and_login_make_self_service_visible_without_replacing_plan_selection(self):
        signup_url = reverse("self_service_start")
        home = self.client.get(reverse("home"))
        self.assertContains(home, "Already have an account?")
        self.assertContains(home, f'<a class="btn btn-outline-dark btn-lg" href="{signup_url}">Create an account</a>', html=True)
        self.assertLess(home.content.index(b"Choose a savings plan"), home.content.index(b"Create an account"))
        login = self.client.get(reverse("account_login"))
        self.assertContains(login, f'href="{signup_url}"')
        self.assertLess(login.content.index(b"Continue with Google"), login.content.index(b"Sign in with email"))
        self.assertContains(login, reverse("customer_activation_help"))

    def test_signup_copy_and_google_action_keep_the_selected_plan(self):
        generic = self.client.get(reverse("self_service_start"))
        self.assertContains(generic, "choose a plan, and send your request for showroom approval")
        selected = self.client.get(reverse("self_service_plan", args=[self.plan.pk]))
        self.assertContains(selected, f"<strong>{self.plan.name}</strong>", html=True)
        self.assertContains(selected, f'action="{reverse("self_service_google_plan", args=[self.plan.pk])}"')
        with override_settings(CUSTOMER_GOOGLE_LOGIN_ENABLED=False):
            for route in ("self_service_start", "account_login"):
                self.assertNotContains(self.client.get(reverse(route)), "Continue with Google")
            self.assertContains(self.client.get(reverse("self_service_start")), "Continue with email")

    def test_email_login_then_customer_request_and_owner_conversion(self):
        plan_url = reverse("plan_apply", args=[self.plan.pk])
        self.assertRedirects(self.client.get(plan_url), reverse("self_service_plan", args=[self.plan.pk]))
        self._email_start()
        self.assertEqual(mail.outbox[-1].extra_headers["X-PM-TrackLinks"], "None")
        path = self._verify_path()
        self.assertContains(self.client.get(path), "Verify email")
        self.assertIsNone(SelfServiceRegistration.objects.get().verified_at)
        self.assertFalse(CustomUser.objects.exists())
        self.assertRedirects(self.client.post(path), reverse("self_service_complete"))
        self.assertContains(Client().post(path), "link is unavailable")

        destination = reverse("schemes:scheme_enrolment_request_create", args=[self.plan.pk])
        self.assertRedirects(self.client.post(reverse("self_service_complete"), self._details()), destination)
        user = CustomUser.objects.get()
        self.assertTrue(user.check_password(self._details()["password1"]))
        self.assertTrue(EmailAddress.objects.get(user=user).verified)
        registration = SelfServiceRegistration.objects.get(customer_user=user)
        self.assertTrue(registration.completed_at)
        self.assertEqual(registration.email, "")
        self.assertFalse(SchemeEnrolmentRequest.objects.exists())
        self._assert_no_financial_records()

        owner = CustomUser.objects.create_user(
            "owner@example.net", email="owner@example.net", role=CustomUser.Role.OWNER,
        )
        data = {
            "metal_grade": self.grade.pk, "requested_contribution_amount": "1000.00",
            "requested_months": 12, "disclosure_accepted": "on",
        }
        for _ in range(2):
            self.assertEqual(self.client.post(destination, data).status_code, 302)
        request = SchemeEnrolmentRequest.objects.get()
        self.assertEqual(request.status, request.Status.PENDING_OWNER_REVIEW)
        self._assert_no_financial_records()
        owner_client = Client()
        owner_client.force_login(owner)
        self.assertContains(
            owner_client.get(reverse("schemes:owner_enrolment_request_detail", args=[request.pk])),
            'name="self_service_mobile_confirmed"',
        )

        conversion = {
            "enrolment_request": request, "actor": owner, "current_terms_confirmed": True,
            "start_date": timezone.localdate(), "agreed_months": 12, "reason": "Terms reviewed",
        }
        with self.assertRaisesMessage(ValidationError, "Verify this customer's mobile"):
            enroll_customer_from_request(**conversion)
        conversion["self_service_mobile_confirmed"] = True
        with override_settings(CUSTOMER_ENROLMENT_REQUEST_DISCLOSURE_VERSION="changed-version"):
            with self.assertRaisesMessage(ValidationError, "offer changed"):
                enroll_customer_from_request(**conversion)
        agreement, created = enroll_customer_from_request(**conversion)
        self.assertTrue(created)
        self.assertEqual(enroll_customer_from_request(**conversion), (agreement, False))
        self.assertEqual(SchemeAccount.objects.count(), 1)
        registration.refresh_from_db()
        self.assertIsNotNone(registration.mobile_verified_at)
        self.assertFalse(Contribution.objects.exists())
        migration = import_module("accounts.migrations.0012_self_service_registration")
        models = MigrationLoader(connection).project_state([("accounts", "0012_self_service_registration")]).apps
        with self.assertRaisesMessage(RuntimeError, "Completed self-service signups exist"):
            migration.refuse_reverse_completed_signups(models, SimpleNamespace(connection=connection))

    def test_google_gmail_uses_oauth_state_and_stable_subject(self):
        response = self._google_callback("sample@gmail.com")
        self.assertRedirects(response, reverse("self_service_complete"))
        self.assertFalse(CustomUser.objects.exists())
        self.assertEqual(len(mail.outbox), 0)

        response = self.client.post(reverse("self_service_complete"), self._details())
        self.assertEqual(response.url, reverse("schemes:scheme_enrolment_request_create", args=[self.plan.pk]))
        account = SocialAccount.objects.get()
        self.assertEqual(account.uid, "example-google-subject")
        self.assertTrue(account.user.has_usable_password())
        self.assertEqual(SelfServiceRegistration.objects.get().google_subject, "")
        self.assertFalse(SocialToken.objects.exists())
        self._assert_no_financial_records()

    def test_google_third_party_mailbox_requires_app_verification(self):
        response = self._google_callback("sample@example.net")
        self.assertRedirects(response, reverse("self_service_submitted"))
        self.assertContains(self.client.get(reverse("self_service_complete")), "link is unavailable")
        self.assertEqual(len(mail.outbox), 1)
        self.assertFalse(SocialAccount.objects.exists())
        self.assertContains(Client().post(self._verify_path()), "Return to the browser")
        self.assertIsNone(SelfServiceRegistration.objects.get().verified_at)
        self.assertRedirects(self.client.post(self._verify_path()), reverse("self_service_complete"))
        self.client.post(reverse("self_service_complete"), self._details())
        self.assertEqual(SocialAccount.objects.get().uid, "example-google-subject")

    def test_google_matching_existing_email_does_not_link_or_send_email(self):
        existing = CustomUser.objects.create_user("existing", email="EXISTING@gmail.com", is_active=False)
        response = self._google_callback("existing@gmail.com")
        self.assertRedirects(response, reverse("self_service_submitted"))
        self.assertEqual(len(mail.outbox), 0)
        self.assertFalse(SelfServiceRegistration.objects.exists())
        self.assertFalse(SocialAccount.objects.exists())
        existing.refresh_from_db()
        self.assertFalse(existing.is_active)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_existing_pending_registration_stays_in_owner_workflow(self):
        submit_customer_registration(
            full_name="Pending Customer", email="pending@example.net", mobile_number="9000000179",
            address="1 Sample Road, Vellore", source_ip="192.0.2.1",
        )
        self._email_start("pending@example.net")
        self.assertEqual(len(mail.outbox), 0)
        self.assertFalse(SelfServiceRegistration.objects.exists())
        self.assertEqual(CustomerRegistration.objects.get().status, CustomerRegistration.Status.PENDING_EMAIL_VERIFICATION)

    def test_late_duplicate_signup_refused_even_with_two_verified_browsers(self):
        first_client = self.client
        self._email_start()
        first_path = self._verify_path()
        self.client = Client()
        self._email_start()
        second_path = self._verify_path()
        first_client.post(first_path)
        self.client.post(second_path)
        first_client.post(reverse("self_service_complete"), self._details())
        response = self.client.post(reverse("self_service_complete"), self._details())
        self.assertContains(response, "Use your existing sign-in")
        self.assertEqual(Customer.objects.count(), 1)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_expired_link_and_stale_policies_cannot_create_login(self):
        self._email_start()
        path = self._verify_path()
        SelfServiceRegistration.objects.update(expires_at=timezone.now() - timedelta(seconds=1))
        self.assertContains(self.client.post(path), "link is unavailable")
        self._email_start()
        self.client.post(self._verify_path())
        old_policy = self._details()
        with override_settings(PUBLIC_REGISTRATION_TERMS_VERSION="new-terms"):
            self.assertContains(
                self.client.post(reverse("self_service_complete"), old_policy),
                "The policies changed",
            )
        self.assertFalse(CustomUser.objects.exists())

    def test_unpublished_offer_returns_to_public_plans(self):
        self._email_start()
        self.client.post(self._verify_path())
        SchemePlan.objects.filter(pk=self.plan.pk).update(publicly_listed=False)
        self.assertRedirects(self.client.post(reverse("self_service_complete"), self._details()), reverse("pricing"))
        self._assert_no_financial_records()

    def test_unconfirmed_mobile_does_not_reserve_someone_elses_number(self):
        self._email_start()
        self.client.post(self._verify_path())
        self.client.post(reverse("self_service_complete"), self._details())
        submission = submit_customer_registration(
            full_name="Other Customer", email="other@example.net", mobile_number="9000000182",
            address="1 Sample Road, Vellore", source_ip="192.0.2.1",
        )
        self.assertIsNotNone(submission.application)

    @override_settings(PUBLIC_REGISTRATION_ATTEMPTS_PER_HOUR=1)
    def test_signup_throttles_email_case_variants_and_repeated_source(self):
        start = reverse("self_service_start")
        for email, source in (
            ("Sample@example.net", "192.0.2.2"),
            ("sample@example.net", "192.0.2.3"),
            ("different@example.net", "192.0.2.2"),
        ):
            response = self.client.post(start, {"email": email}, REMOTE_ADDR=source)
            self.assertRedirects(response, reverse("self_service_submitted"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(SelfServiceRegistration.objects.count(), 1)

    def test_verification_requires_csrf_and_uses_existing_secret_path_headers(self):
        self._email_start()
        client = Client(enforce_csrf_checks=True)
        response = client.get(self._verify_path())
        self.assertIn("no-store", response["Cache-Control"])
        self.assertEqual(response["Referrer-Policy"], "strict-origin")
        self.assertEqual(client.post(self._verify_path()).status_code, 403)
        self.assertIsNone(SelfServiceRegistration.objects.get().verified_at)
