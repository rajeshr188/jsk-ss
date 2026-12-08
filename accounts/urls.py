from django.urls import path

from . import views
from . import application_views, self_service_views


urlpatterns = [
    path("owner/customers/<int:customer_id>/remove/", views.customer_remove_simple, name="customer_remove_simple"),
    path("create-login/", self_service_views.registration_start, name="self_service_start"),
    path("create-login/plan/<int:plan_id>/", self_service_views.registration_start, name="self_service_plan"),
    path("create-login/google/", self_service_views.registration_google, name="self_service_google"),
    path("create-login/plan/<int:plan_id>/google/", self_service_views.registration_google, name="self_service_google_plan"),
    path("create-login/submitted/", self_service_views.registration_submitted, name="self_service_submitted"),
    path("create-login/complete/", self_service_views.registration_complete, name="self_service_complete"),
    path(
        "registrations/verify/self-service/<uuid:registration_id>/<str:token>/",
        self_service_views.registration_verify,
        name="self_service_verify",
    ),
    path("activation/help/", views.customer_activation_help, name="customer_activation_help"),
    path("applications/<uuid:application_id>/progress/", application_views.application_progress_view, name="plan_application_progress"),
    path("applications/access/<uuid:application_id>/<str:token>/", application_views.application_access, name="plan_application_access"),
    path("owner/registrations/<uuid:application_id>/approve-plan/", application_views.application_approve, name="plan_application_approve"),
    path("owner/registrations/<uuid:application_id>/resend-progress/", application_views.application_resend_progress, name="plan_application_resend_progress"),
    path("owner/deletion-requests/<uuid:request_id>/review-retention/", views.customer_account_deletion_complete, {"review": True}, name="customer_account_deletion_review_retention"),
    path("owner/deletion-requests/<uuid:request_id>/complete/", views.customer_account_deletion_complete, name="customer_account_deletion_complete"),
    path("owner/deletion-requests/<uuid:request_id>/notices/<int:notice_id>/retry/", views.customer_account_deletion_retry_notice, name="customer_account_deletion_retry_notice"),
    path(
        "deletion/",
        views.customer_account_deletion,
        name="customer_account_deletion",
    ),
    path(
        "deletion/request/",
        views.customer_account_deletion_authenticated,
        name="customer_account_deletion_authenticated",
    ),
    path(
        "deletion/submitted/",
        views.customer_account_deletion_submitted,
        name="customer_account_deletion_submitted",
    ),
    path(
        "deletion/verify/<uuid:request_id>/<str:token>/",
        views.customer_account_deletion_verify,
        name="customer_account_deletion_verify",
    ),
    path(
        "deletion/verified/",
        views.customer_account_deletion_verified,
        name="customer_account_deletion_verified",
    ),
    path(
        "owner/deletion-requests/",
        views.customer_account_deletion_list,
        name="customer_account_deletion_list",
    ),
    path(
        "owner/deletion-requests/<uuid:request_id>/",
        views.customer_account_deletion_detail_view,
        name="customer_account_deletion_detail",
    ),
    path(
        "owner/deletion-requests/<uuid:request_id>/hold/",
        views.customer_account_deletion_hold,
        name="customer_account_deletion_hold",
    ),
    path(
        "register/",
        views.customer_registration,
        name="customer_registration",
    ),
    path(
        "register/submitted/",
        views.customer_registration_submitted,
        name="customer_registration_submitted",
    ),
    path(
        "registrations/verify/<uuid:application_id>/<str:token>/",
        views.customer_registration_verify,
        name="customer_registration_verify",
    ),
    path(
        "registrations/verified/",
        views.customer_registration_verified,
        name="customer_registration_verified",
    ),
    path(
        "owner/registrations/",
        views.customer_registration_list,
        name="customer_registration_list",
    ),
    path(
        "owner/registrations/<uuid:application_id>/",
        views.customer_registration_detail,
        name="customer_registration_detail",
    ),
    path(
        "owner/registrations/<uuid:application_id>/approve/",
        views.customer_registration_approve,
        name="customer_registration_approve",
    ),
    path(
        "owner/registrations/<uuid:application_id>/expire/",
        views.customer_registration_expire,
        name="customer_registration_expire",
    ),
    path(
        "owner/registrations/<uuid:application_id>/reject/",
        views.customer_registration_reject,
        name="customer_registration_reject",
    ),
    path(
        "owner/registrations/<uuid:application_id>/resend-verification/",
        views.customer_registration_resend_verification,
        name="customer_registration_resend_verification",
    ),
    path(
        "invitations/<uuid:invitation_id>/<str:token>/",
        views.customer_invitation_accept,
        name="customer_invitation_accept",
    ),
]
