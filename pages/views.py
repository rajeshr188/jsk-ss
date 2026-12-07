import logging

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import DatabaseError, connection
from django.http import Http404, HttpResponse, JsonResponse
from django.template.loader import render_to_string
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse
from django.views.decorators.cache import never_cache
from django.templatetags.static import static
from django.views.decorators.http import require_GET
from django.views.generic import ListView, TemplateView

from schemes.selectors import get_public_scheme_plans
from .business import showroom_structured_data
from .models import AboutPage, OurStoryPage, PublicFunnelDailyCount
from .services import record_public_funnel_step
from .selectors import public_editorial_page
from .offer_selectors import get_public_offers, offer_facts, OfferIllustrationForm, offer_illustration

logger = logging.getLogger(__name__)


def _require_pwa_enabled():
    if not settings.PWA_ENABLED:
        raise Http404


@require_GET
def android_asset_links(request):
    if not settings.ANDROID_TWA_ASSET_LINKS_ENABLED:
        raise Http404

    response = JsonResponse(
        [
            {
                "relation": ["delegate_permission/common.handle_all_urls"],
                "target": {
                    "namespace": "android_app",
                    "package_name": settings.ANDROID_TWA_PACKAGE_NAME,
                    "sha256_cert_fingerprints": list(
                        settings.ANDROID_TWA_PLAY_SHA256_FINGERPRINTS
                    ),
                },
            }
        ],
        safe=False,
    )
    # Keep certificate rotation recoverable without forcing every request to Django.
    response["Cache-Control"] = "public, max-age=3600"
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response


@require_GET
def pwa_manifest(request):
    _require_pwa_enabled()
    response = JsonResponse(
        {
            "id": "/",
            "name": "Jai Sri Krishna Jewellery",
            "short_name": "JSK Jewellery",
            "description": (
                "Customer access to jewellery savings plans and scheme records."
            ),
            "lang": "en-IN",
            "start_url": "/",
            "scope": "/",
            "display": "standalone",
            "background_color": "#f8f5ef",
            "theme_color": "#2d1811",
            "prefer_related_applications": False,
            "icons": [
                {
                    "src": static("images/pwa-icon-192.png"),
                    "sizes": "192x192",
                    "type": "image/png",
                    "purpose": "any",
                },
                {
                    "src": static("images/pwa-icon-512.png"),
                    "sizes": "512x512",
                    "type": "image/png",
                    "purpose": "any maskable",
                },
            ],
        }
    )
    response["Content-Type"] = "application/manifest+json"
    response["Cache-Control"] = "no-cache"
    return response


@require_GET
def service_worker(request):
    _require_pwa_enabled()
    response = HttpResponse(
        render_to_string(
            "pages/service_worker.js",
            {"app_release": settings.APP_RELEASE},
        ),
        content_type="text/javascript",
    )
    response["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response["Service-Worker-Allowed"] = "/"
    return response


@require_GET
def offline_page(request):
    _require_pwa_enabled()
    response = HttpResponse(render_to_string("pages/offline.html"))
    response["Cache-Control"] = "public, max-age=86400"
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response


def _health_response(payload, *, status=200):
    response = JsonResponse(payload, status=status)
    response["Cache-Control"] = "no-store"
    return response


@require_GET
def live_health(request):
    return _health_response({"status": "ok", "release": settings.APP_RELEASE})


@require_GET
def ready_health(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except DatabaseError:
        logger.warning("Database readiness check failed")
        return _health_response(
            {"status": "unavailable", "release": settings.APP_RELEASE}, status=503
        )
    return _health_response({"status": "ok", "release": settings.APP_RELEASE})


class HomePageView(TemplateView):
    template_name = "pages/home.html"

    def get(self, request, *args, **kwargs):
        record_public_funnel_step(request, PublicFunnelDailyCount.Step.HOME)
        return super().get(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["featured_plans"] = get_public_offers(limit=3)
        context["showroom_json_ld"] = showroom_structured_data()
        context["customer_enrolment_requests_enabled"] = (
            settings.CUSTOMER_ENROLMENT_REQUESTS_ENABLED
        )
        return context


class EditorialPageFallbackMixin:
    editorial_page_model = None

    def get(self, request, *args, **kwargs):
        if settings.PUBLIC_EDITORIAL_PAGES_ENABLED:
            page = public_editorial_page(self.editorial_page_model)
            if page is not None:
                return page.specific.serve(request)
        return super().get(request, *args, **kwargs)


class AboutPageView(EditorialPageFallbackMixin, TemplateView):
    template_name = "pages/about.html"
    editorial_page_model = AboutPage


class OurStoryPageView(EditorialPageFallbackMixin, TemplateView):
    template_name = "pages/our_story.html"
    editorial_page_model = OurStoryPage


class ContactPageView(TemplateView):
    template_name = "pages/contact.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["showroom_json_ld"] = showroom_structured_data()
        return context


class PricingPageView(ListView):
    template_name = "pages/pricing.html"
    context_object_name = "plans"

    def get(self, request, *args, **kwargs):
        record_public_funnel_step(request, PublicFunnelDailyCount.Step.PLANS)
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        return get_public_offers()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["customer_enrolment_requests_enabled"] = (
            settings.CUSTOMER_ENROLMENT_REQUESTS_ENABLED
        )
        return context


class HowItWorksPageView(TemplateView):
    template_name = "pages/how_it_works.html"


@require_GET
def plan_detail(request, plan_id):
    plan = get_object_or_404(get_public_scheme_plans().select_related("configuration"), pk=plan_id)
    plan.public_facts = offer_facts(plan)
    form = OfferIllustrationForm(request.GET or None, plan=plan)
    # Display one valid initial scenario without accepting arbitrary query fields.
    if not request.GET:
        form = OfferIllustrationForm({key: field.initial for key, field in form.fields.items()}, plan=plan)
    illustration = None
    if form.is_valid():
        try:
            illustration = offer_illustration(form)
        except ValidationError as error:
            form.add_error(None, error)
    return HttpResponse(render_to_string("pages/plan_detail.html", {
        "plan": plan, "form": form, "illustration": illustration,
        "canonical_url": request.build_absolute_uri(reverse("plan_detail", args=[plan.pk])),
        "customer_enrolment_requests_enabled": settings.CUSTOMER_ENROLMENT_REQUESTS_ENABLED,
    }, request=request))


@never_cache
@require_GET
def plan_apply(request, plan_id):
    plan = get_object_or_404(get_public_scheme_plans(), pk=plan_id)
    if request.user.is_authenticated:
        if request.user.role == "CUSTOMER" and settings.CUSTOMER_ENROLMENT_REQUESTS_ENABLED:
            record_public_funnel_step(request, PublicFunnelDailyCount.Step.SELECTED)
            return redirect("schemes:scheme_enrolment_request_create", plan_id=plan.pk)
        return redirect("pricing")
    if settings.CUSTOMER_SELF_SERVICE_REGISTRATION_ENABLED and settings.CUSTOMER_ENROLMENT_REQUESTS_ENABLED:
        record_public_funnel_step(request, PublicFunnelDailyCount.Step.SELECTED)
        return redirect("self_service_plan", plan_id=plan.pk)
    if settings.PUBLIC_CUSTOMER_REGISTRATION_ENABLED:
        record_public_funnel_step(request, PublicFunnelDailyCount.Step.SELECTED)
        return redirect(f'{reverse("customer_registration")}?plan={plan.pk}')
    return redirect("contact")


class TermsPageView(TemplateView):
    template_name = "pages/terms.html"


class PrivacyPageView(TemplateView):
    template_name = "pages/privacy.html"


class CancellationRefundPageView(TemplateView):
    template_name = "pages/cancellation_refund.html"


class ShippingDeliveryPageView(TemplateView):
    template_name = "pages/shipping_delivery.html"
