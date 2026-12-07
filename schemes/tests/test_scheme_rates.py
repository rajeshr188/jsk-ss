from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from schemes.models import AuditEvent, SchemeRate
from schemes.selectors import get_current_scheme_rate, get_scheme_rate_ticker
from schemes.services import publish_scheme_rate
from schemes.tests.grade_helpers import metal_grade_for


class SchemeRatePublicationTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.owner = user_model.objects.create_user(
            username="owner-rates@example.com",
            email="owner-rates@example.com",
            password="owner-password-strong",
            role=user_model.Role.OWNER,
        )
        self.customer = user_model.objects.create_user(
            username="customer-rates@example.com",
            email="customer-rates@example.com",
            password="customer-password-strong",
            role=user_model.Role.CUSTOMER,
        )
        self.staff = user_model.objects.create_user(
            username="staff-rates@example.com",
            email="staff-rates@example.com",
            password="staff-password-strong",
            role=user_model.Role.STAFF,
        )

    def test_owner_can_publish_gold_and_silver_rates_with_fixed_purity(self):
        gold = publish_scheme_rate(
            metal_grade=metal_grade_for(SchemeRate.Metal.GOLD),
            rate_per_gram=Decimal("12500.0000"),
            published_by=self.owner,
            notes="Morning rate",
        )
        silver = publish_scheme_rate(
            metal_grade=metal_grade_for(SchemeRate.Metal.SILVER),
            rate_per_gram=Decimal("150.0000"),
            published_by=self.owner,
        )

        self.assertEqual(gold.purity, Decimal("0.9999"))
        self.assertEqual(silver.purity, Decimal("0.9990"))
        self.assertEqual(gold.notes, "Morning rate")
        self.assertEqual(
            AuditEvent.objects.filter(
                action=AuditEvent.Action.SCHEME_RATE_PUBLICATION
            ).count(),
            2,
        )

    def test_customer_and_staff_cannot_publish(self):
        for user in (self.customer, self.staff):
            with self.subTest(role=user.role):
                with self.assertRaisesMessage(ValidationError, "active owner"):
                    publish_scheme_rate(
                        metal_grade=metal_grade_for(SchemeRate.Metal.GOLD),
                        rate_per_gram=Decimal("12500.0000"),
                        published_by=user,
                    )
        self.assertFalse(SchemeRate.objects.exists())

    def test_zero_negative_and_invalid_rates_are_rejected(self):
        for invalid in (Decimal("0"), Decimal("-1"), "not-a-rate"):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValidationError):
                    publish_scheme_rate(
                        metal_grade=metal_grade_for(SchemeRate.Metal.GOLD),
                        rate_per_gram=invalid,
                        published_by=self.owner,
                    )

    def test_new_publication_does_not_mutate_old_publication(self):
        old = publish_scheme_rate(
            metal_grade=metal_grade_for(SchemeRate.Metal.GOLD),
            rate_per_gram=Decimal("12500.0000"),
            published_by=self.owner,
        )
        new = publish_scheme_rate(
            metal_grade=metal_grade_for(SchemeRate.Metal.GOLD),
            rate_per_gram=Decimal("12600.0000"),
            published_by=self.owner,
        )
        old.refresh_from_db()
        self.assertNotEqual(old.pk, new.pk)
        self.assertEqual(old.rate_per_gram, Decimal("12500.0000"))
        self.assertEqual(
            get_current_scheme_rate(metal_grade_for(SchemeRate.Metal.GOLD)), new
        )

    def test_latest_applicable_rate_ignores_future_publication(self):
        current = publish_scheme_rate(
            metal_grade=metal_grade_for(SchemeRate.Metal.GOLD),
            rate_per_gram=Decimal("12500.0000"),
            published_by=self.owner,
        )
        publish_scheme_rate(
            metal_grade=metal_grade_for(SchemeRate.Metal.GOLD),
            rate_per_gram=Decimal("13000.0000"),
            published_by=self.owner,
            effective_from=timezone.now() + timedelta(hours=1),
        )
        self.assertEqual(
            get_current_scheme_rate(metal_grade_for(SchemeRate.Metal.GOLD)), current
        )

    def test_owner_page_publishes_and_requires_large_change_confirmation(self):
        gold_grade = metal_grade_for(SchemeRate.Metal.GOLD)
        publish_scheme_rate(
            metal_grade=gold_grade,
            rate_per_gram=Decimal("10000.0000"),
            published_by=self.owner,
        )
        self.client.force_login(self.owner)
        url = reverse("schemes:scheme_rates")

        response = self.client.post(
            url,
            {
                "metal_grade": gold_grade.pk,
                "rate_per_gram": "11000.0000",
                "notes": "",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "exceeds 5%")
        self.assertEqual(SchemeRate.objects.count(), 1)

        response = self.client.post(
            url,
            {
                "metal_grade": gold_grade.pk,
                "rate_per_gram": "11000.0000",
                "notes": "Confirmed correction",
                "confirm_large_change": "on",
            },
            follow=True,
        )
        self.assertContains(response, "Published 24K Gold Scheme Rate")
        self.assertEqual(SchemeRate.objects.count(), 2)

    def test_22k_and_24k_gold_rates_are_independent(self):
        gold_22k = metal_grade_for(
            SchemeRate.Metal.GOLD,
            code="GOLD_22K_916",
        )
        gold_24k = metal_grade_for(
            SchemeRate.Metal.GOLD,
            code="GOLD_24K_9999",
        )

        rate_22k = publish_scheme_rate(
            metal_grade=gold_22k,
            rate_per_gram=Decimal("11500.0000"),
            published_by=self.owner,
        )
        rate_24k = publish_scheme_rate(
            metal_grade=gold_24k,
            rate_per_gram=Decimal("12500.0000"),
            published_by=self.owner,
        )

        self.assertEqual(rate_22k.purity, Decimal("0.916000"))
        self.assertEqual(rate_24k.purity, Decimal("0.999900"))
        self.assertEqual(get_current_scheme_rate(gold_22k), rate_22k)
        self.assertEqual(get_current_scheme_rate(gold_24k), rate_24k)

    def test_customer_and_staff_cannot_open_owner_rate_page(self):
        for user in (self.customer, self.staff):
            self.client.force_login(user)
            response = self.client.get(reverse("schemes:scheme_rates"))
            self.assertEqual(response.status_code, 403)

    def test_ticker_lists_published_and_unpublished_grades_with_one_query(self):
        grade = metal_grade_for(SchemeRate.Metal.GOLD)
        rate = publish_scheme_rate(
            metal_grade=grade, rate_per_gram=Decimal("12500.0001"), published_by=self.owner,
        )
        publish_scheme_rate(
            metal_grade=grade, rate_per_gram=Decimal("13000"), published_by=self.owner,
            effective_from=timezone.now() + timedelta(hours=1),
        )
        with self.assertNumQueries(1):
            entries = {entry.code: entry for entry in get_scheme_rate_ticker()}
        self.assertEqual(entries[grade.code].current_rate_per_gram, rate.rate_per_gram)
        self.assertEqual(entries[grade.code].current_rate_effective_from, rate.effective_from)
        self.assertIsNone(entries["SILVER_999"].current_rate_per_gram)

        for route in ("contact", "pricing"):
            self.assertNotContains(self.client.get(reverse(route)), 'id="scheme-rate-ticker-heading"')
        self.client.force_login(self.staff)
        self.assertNotContains(self.client.get(reverse("contact")), 'id="scheme-rate-ticker-heading"')
        self.client.force_login(self.customer)
        for route in ("contact", "pricing"):
            response = self.client.get(reverse(route))
            self.assertContains(response, "12,500.0001")
            self.assertContains(response, "No rate published")
            self.assertNotContains(response, "Update a rate")

    def test_quick_update_uses_rate_review_and_returns_to_the_same_page(self):
        grade = metal_grade_for(SchemeRate.Metal.GOLD)
        original = publish_scheme_rate(
            metal_grade=grade, rate_per_gram=Decimal("10000"), published_by=self.owner,
        )
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.owner)
        origin = reverse("contact") + "?from=workspace"
        page = client.get(origin)
        self.assertContains(page, "Update a rate")
        self.assertContains(page, 'value="/contact/?from=workspace"')
        endpoint = reverse("schemes:scheme_rates")
        post = {"metal_grade": grade.pk, "rate_per_gram": "11000", "return_to": origin}
        self.assertEqual(client.post(endpoint, post).status_code, 403)
        post["csrfmiddlewaretoken"] = client.cookies["csrftoken"].value
        review = client.post(endpoint, post)
        self.assertContains(review, "exceeds 5%")
        self.assertContains(review, 'value="/contact/?from=workspace"')
        self.assertEqual(SchemeRate.objects.count(), 1)
        self.assertRedirects(client.post(endpoint, post | {"confirm_large_change": "on"}), origin)
        self.assertContains(client.get(origin), "11,000.0000")
        original.refresh_from_db()
        self.assertEqual(original.rate_per_gram, Decimal("10000"))
        self.assertEqual(AuditEvent.objects.filter(action="SCHEME_RATE_PUBLICATION").count(), 2)

    def test_quick_update_rejects_forged_permissions_and_external_redirects(self):
        grade = metal_grade_for(SchemeRate.Metal.GOLD)
        endpoint = reverse("schemes:scheme_rates")
        self.client.force_login(self.customer)
        post = {"metal_grade": grade.pk, "rate_per_gram": "10000"}
        self.assertEqual(self.client.post(endpoint, post).status_code, 403)
        self.assertFalse(SchemeRate.objects.exists())
        self.client.force_login(self.owner)
        invalid = self.client.post(endpoint, post | {"metal_grade": "bad-key"})
        self.assertContains(invalid, "Select a valid choice")
        self.assertFalse(SchemeRate.objects.exists())
        self.assertRedirects(
            self.client.post(endpoint, post | {"return_to": "//example.test/external"}), endpoint,
        )

    def test_rate_comparison_must_match_current_grade_at_publication(self):
        grade = metal_grade_for(SchemeRate.Metal.GOLD)
        args = {"metal_grade": grade, "rate_per_gram": Decimal("10000"), "published_by": self.owner}
        old = publish_scheme_rate(**args, expected_current_rate_id=None)
        current = publish_scheme_rate(**args, expected_current_rate_id=old.pk)
        with self.assertRaisesMessage(ValidationError, "The current rate changed"):
            publish_scheme_rate(**args, expected_current_rate_id=old.pk)
        self.assertEqual(get_current_scheme_rate(grade), current)
        self.assertEqual(SchemeRate.objects.count(), 2)
