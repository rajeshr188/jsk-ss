import os
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlparse

from django.core.exceptions import ImproperlyConfigured

from .media_storage import build_media_storage_config

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


def env_bool(name, default=False):
    value = os.getenv(name)
    if value is None:
        return default
    normalized = value.strip().lower()
    if normalized in {"1", "true", "yes", "on"}:
        return True
    if normalized in {"0", "false", "no", "off"}:
        return False
    raise ImproperlyConfigured(f"{name} must be a boolean value")


def env_int(name, default, *, minimum=None, maximum=None):
    value = os.getenv(name, str(default))
    try:
        parsed = int(value)
    except ValueError as exc:
        raise ImproperlyConfigured(f"{name} must be an integer") from exc
    if minimum is not None and parsed < minimum:
        raise ImproperlyConfigured(f"{name} must be at least {minimum}")
    if maximum is not None and parsed > maximum:
        raise ImproperlyConfigured(f"{name} must be at most {maximum}")
    return parsed


def env_list(name, default=""):
    return [item.strip() for item in os.getenv(name, default).split(",") if item.strip()]


def validate_google_business_profile_url(value):
    value = value.strip()
    if not value:
        return ""
    try:
        parsed = urlparse(value)
        maps_hosts = {
            "www.google.com", "google.com", "maps.google.com",
            "www.google.co.in", "maps.google.co.in",
        }
        share_hosts = {"maps.app.goo.gl", "g.page", "share.google"}
        host = parsed.netloc.lower()
        valid = (
            parsed.scheme == "https"
            and not any(
                character.isspace() or ord(character) < 32 or character in '<>"\\'
                for character in value
            )
            and (
                (
                    host in maps_hosts
                    and (parsed.path == "/maps" or parsed.path.startswith("/maps/"))
                )
                or (host in share_hosts and parsed.path not in {"", "/"})
            )
        )
    except ValueError:
        valid = False
    if not valid:
        raise ImproperlyConfigured(
            "GOOGLE_BUSINESS_PROFILE_URL must be blank or an HTTPS Google Maps/business share link"
        )
    return value


def env_int_list(name, default, *, minimum=None, maximum=None, max_items=None):
    raw_items = env_list(name, default)
    values = []
    for raw_item in raw_items:
        try:
            value = int(raw_item)
        except ValueError as exc:
            raise ImproperlyConfigured(
                f"{name} must be a comma-separated list of integers"
            ) from exc
        if minimum is not None and value < minimum:
            raise ImproperlyConfigured(f"{name} values must be at least {minimum}")
        if maximum is not None and value > maximum:
            raise ImproperlyConfigured(f"{name} values must be at most {maximum}")
        values.append(value)
    if len(values) != len(set(values)):
        raise ImproperlyConfigured(f"{name} must not contain duplicate values")
    if max_items is not None and len(values) > max_items:
        raise ImproperlyConfigured(f"{name} may contain at most {max_items} values")
    return tuple(values)


def postgres_database_from_url(url):
    parsed = urlparse(url)
    if parsed.scheme not in {"postgres", "postgresql"}:
        raise ImproperlyConfigured("DATABASE_URL must use postgres:// or postgresql://")
    if not parsed.path.lstrip("/"):
        raise ImproperlyConfigured("DATABASE_URL must include a database name")

    config = {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": unquote(parsed.path.lstrip("/")),
        "USER": unquote(parsed.username or ""),
        "PASSWORD": unquote(parsed.password or ""),
        "HOST": parsed.hostname or "",
        "PORT": str(parsed.port or 5432),
    }
    options = dict(parse_qsl(parsed.query))
    if options:
        config["OPTIONS"] = options
    return config


SECRET_KEY = os.getenv("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    raise ImproperlyConfigured("DJANGO_SECRET_KEY must be set")
SECRET_KEY_FALLBACKS = env_list("DJANGO_SECRET_KEY_FALLBACKS")

# Use an application-specific name so generic host variables such as DEBUG do not
# silently alter Django's security posture.
DEBUG = env_bool("DJANGO_DEBUG")
ALLOWED_HOSTS = env_list("ALLOWED_HOSTS", "localhost,127.0.0.1")
APP_RELEASE = os.getenv("APP_RELEASE", "unknown").strip() or "unknown"


# Application definition
# https://docs.djangoproject.com/en/dev/ref/settings/#installed-apps
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.postgres",
    "django.contrib.sessions",
    "django.contrib.messages",
    "whitenoise.runserver_nostatic",
    "django.contrib.staticfiles",
    "django.contrib.sites",
    # Third-party
    "allauth",
    "allauth.account",
    "allauth.socialaccount",
    "allauth.socialaccount.providers.google",
    "crispy_forms",
    "crispy_bootstrap5",
    "wagtail.contrib.forms",
    "wagtail.contrib.redirects",
    "wagtail.embeds",
    "wagtail.sites",
    "wagtail.users",
    "wagtail.snippets",
    "wagtail.documents",
    "wagtail.images",
    "wagtail.search",
    "wagtail.admin",
    "wagtail",
    "modelcluster",
    "taggit",
    "django_filters",
    # Local
    "accounts",
    "blog.apps.BlogConfig",
    "catalog.apps.CatalogConfig",
    "pages",
    "schemes",
]

# https://docs.djangoproject.com/en/dev/ref/settings/#middleware
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # WhiteNoise
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "allauth.account.middleware.AccountMiddleware",  # django-allauth
    "accounts.middleware.SensitiveAuthPathMiddleware",
    "wagtail.contrib.redirects.middleware.RedirectMiddleware",
]

if DEBUG:
    INSTALLED_APPS.append("debug_toolbar")
    MIDDLEWARE.insert(
        MIDDLEWARE.index("django.middleware.csrf.CsrfViewMiddleware"),
        "debug_toolbar.middleware.DebugToolbarMiddleware",
    )

# https://docs.djangoproject.com/en/dev/ref/settings/#root-urlconf
ROOT_URLCONF = "django_project.urls"

# https://docs.djangoproject.com/en/dev/ref/settings/#wsgi-application
WSGI_APPLICATION = "django_project.wsgi.application"

# https://docs.djangoproject.com/en/dev/ref/settings/#templates
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "accounts.context_processors.public_customer_registration",
                "accounts.context_processors.customer_google_login",
                "accounts.context_processors.customer_account_deletion",
                "schemes.navigation.workspace_context",
                "blog.context_processors.public_blog_navigation",
                "catalog.context_processors.public_catalogue_navigation",
                "pages.context_processors.pwa",
                "pages.context_processors.showroom",
            ],
        },
    },
]

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ImproperlyConfigured("DATABASE_URL must be set to a PostgreSQL database")
DATABASES = {"default": postgres_database_from_url(DATABASE_URL)}
DATABASES["default"]["CONN_MAX_AGE"] = env_int(
    "DATABASE_CONN_MAX_AGE", 0 if DEBUG else 60, minimum=0
)
DATABASES["default"]["CONN_HEALTH_CHECKS"] = not DEBUG

PAYMENT_GATEWAY = os.getenv("PAYMENT_GATEWAY", "").strip().lower()
PAYMENT_INITIATION_KILL_SWITCH = env_bool("PAYMENT_INITIATION_KILL_SWITCH")
IN_STORE_CASH_CONTRIBUTIONS_ENABLED = env_bool(
    "IN_STORE_CASH_CONTRIBUTIONS_ENABLED"
)
IN_STORE_CASH_REVERSAL_HOURS = env_int(
    "IN_STORE_CASH_REVERSAL_HOURS",
    24,
    minimum=1,
    maximum=168,
)
RAZORPAY_MODE = os.getenv("RAZORPAY_MODE", "").strip().lower()
RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID", "").strip()
RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET", "").strip()
RAZORPAY_WEBHOOK_SECRET = os.getenv("RAZORPAY_WEBHOOK_SECRET", "").strip()
RAZORPAY_TIMEOUT_SECONDS = os.getenv("RAZORPAY_TIMEOUT_SECONDS", "10")
RAZORPAY_CHECKOUT_EXPIRY_MINUTES = env_int(
    "RAZORPAY_CHECKOUT_EXPIRY_MINUTES",
    10,
    minimum=3,
    maximum=15,
)

# Password validation
# https://docs.djangoproject.com/en/dev/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://docs.djangoproject.com/en/dev/topics/i18n/
# https://docs.djangoproject.com/en/dev/ref/settings/#language-code
LANGUAGE_CODE = "en-us"

# https://docs.djangoproject.com/en/dev/ref/settings/#time-zone
TIME_ZONE = "Asia/Kolkata"

# https://docs.djangoproject.com/en/dev/ref/settings/#std:setting-USE_I18N
USE_I18N = True

# https://docs.djangoproject.com/en/dev/ref/settings/#use-tz
USE_TZ = True

# https://docs.djangoproject.com/en/dev/ref/settings/#locale-paths
LOCALE_PATHS = [BASE_DIR / "locale"]

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.0/howto/static-files/

# https://docs.djangoproject.com/en/dev/ref/settings/#static-root
STATIC_ROOT = BASE_DIR / "staticfiles"

# https://docs.djangoproject.com/en/dev/ref/settings/#static-url
STATIC_URL = "/static/"

# Installable-web delivery is separately gated. Its service worker is deliberately
# network-first and may cache only the reviewed generic offline page and app icons.
PWA_ENABLED = env_bool("PWA_ENABLED", False)

# The Android TWA trust statement is published separately from PWA installability.
# These are public, immutable Play identity values; no signing private key belongs in
# Django settings, environment files, this repository, or the production host.
ANDROID_TWA_ASSET_LINKS_ENABLED = env_bool(
    "ANDROID_TWA_ASSET_LINKS_ENABLED", False
)
ANDROID_TWA_PACKAGE_NAME = "com.jaishrikrishnajewellery.savings"
ANDROID_TWA_PLAY_SHA256_FINGERPRINTS = (
    "25:78:42:37:4E:7A:C9:62:C8:AF:90:11:E3:8C:86:32:"
    "E2:08:DF:E4:6E:77:C0:86:59:7F:31:E7:32:D7:07:97",
    "B8:A3:25:32:0B:80:2C:2A:E1:9B:EA:F7:30:27:C4:89:"
    "E5:2D:D6:1F:E4:60:F2:99:2F:6E:C6:54:14:24:17:B4",
)

# https://docs.djangoproject.com/en/dev/ref/contrib/staticfiles/#std:setting-STATICFILES_DIRS
STATICFILES_DIRS = [BASE_DIR / "static"]

# Local uploaded-media storage remains the development default. Production must
# select the Cloudflare R2 backend and provide server-side credentials.
MEDIA_ROOT = BASE_DIR / "media"
MEDIA_URL = "/media/"

MEDIA_STORAGE_CONFIG = build_media_storage_config(os.environ)
MEDIA_STORAGE_BACKEND = MEDIA_STORAGE_CONFIG.backend
R2_ACCOUNT_ID = MEDIA_STORAGE_CONFIG.account_id
R2_ACCESS_KEY_ID = MEDIA_STORAGE_CONFIG.access_key_id
R2_SECRET_ACCESS_KEY = MEDIA_STORAGE_CONFIG.secret_access_key
R2_BUCKET_NAME = MEDIA_STORAGE_CONFIG.bucket_name
R2_CUSTOM_DOMAIN = MEDIA_STORAGE_CONFIG.custom_domain

# https://whitenoise.readthedocs.io/en/latest/django.html
STORAGES = {
    "default": MEDIA_STORAGE_CONFIG.default_storage,
    "renditions": MEDIA_STORAGE_CONFIG.rendition_storage,
    "staticfiles": {
        "BACKEND": (
            "django.contrib.staticfiles.storage.StaticFilesStorage"
            if DEBUG
            else "whitenoise.storage.CompressedManifestStaticFilesStorage"
        ),
    },
}

# Default primary key field type
# https://docs.djangoproject.com/en/stable/ref/settings/#default-auto-field
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Wagtail is a bounded catalogue CMS. Existing public and financial routes remain
# ordinary Django views until their own approved implementation phase.
WAGTAIL_SITE_NAME = "Jai Sri Krishna Jewellery CMS"
WAGTAILADMIN_BASE_URL = os.getenv(
    "WAGTAILADMIN_BASE_URL",
    "http://localhost:8000" if DEBUG else "https://jaishrikrishnajewellery.com",
).strip().rstrip("/")
# Activate public navigation only after the catalogue root has been reviewed and
# published. The context processor still resolves live/public state when enabled.
PUBLIC_CATALOGUE_ENABLED = env_bool("PUBLIC_CATALOGUE_ENABLED", False)
# About and Our Story retain their reviewed Django fallbacks until their live Wagtail
# revisions have passed rollout checks and this separate gate is enabled.
PUBLIC_EDITORIAL_PAGES_ENABLED = env_bool("PUBLIC_EDITORIAL_PAGES_ENABLED", False)
# The blog root and posts remain publicly unreachable until their isolated content,
# authorization, and production checks pass and this gate is enabled.
PUBLIC_BLOG_ENABLED = env_bool("PUBLIC_BLOG_ENABLED", False)
# Public listing link only; unrelated to customer Google OAuth credentials.
GOOGLE_BUSINESS_PROFILE_URL = validate_google_business_profile_url(
    os.getenv("GOOGLE_BUSINESS_PROFILE_URL", "")
)
WAGTAILSEARCH_BACKENDS = {
    "default": {
        "BACKEND": "wagtail.search.backends.database",
    }
}
DATA_UPLOAD_MAX_NUMBER_FIELDS = 10_000
WAGTAILDOCS_EXTENSIONS = ["csv", "docx", "odt", "pdf", "pptx", "rtf", "txt", "xlsx"]
WAGTAILDOCS_MAX_UPLOAD_SIZE = 10 * 1024 * 1024
WAGTAILDOCS_SERVE_METHOD = "serve_view"
WAGTAILIMAGES_MAX_UPLOAD_SIZE = 10 * 1024 * 1024
WAGTAILIMAGES_RENDITION_STORAGE = "renditions"

# django-crispy-forms
# https://django-crispy-forms.readthedocs.io/en/latest/install.html#template-packs
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

# Email defaults remain convenient locally. The deployment check rejects console or
# dummy delivery outside development so password-reset messages cannot disappear.
EMAIL_BACKEND = os.getenv(
    "EMAIL_BACKEND", "django.core.mail.backends.console.EmailBackend"
).strip()
EMAIL_HOST = os.getenv("EMAIL_HOST", "localhost").strip()
EMAIL_PORT = env_int("EMAIL_PORT", 25, minimum=1, maximum=65535)
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER", "").strip()
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = env_bool("EMAIL_USE_TLS")
EMAIL_USE_SSL = env_bool("EMAIL_USE_SSL")
EMAIL_TIMEOUT = env_int("EMAIL_TIMEOUT", 10, minimum=1, maximum=60)
if EMAIL_USE_TLS and EMAIL_USE_SSL:
    raise ImproperlyConfigured("EMAIL_USE_TLS and EMAIL_USE_SSL cannot both be enabled")
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL", "noreply@jskjewellery.local")
SERVER_EMAIL = os.getenv("SERVER_EMAIL", DEFAULT_FROM_EMAIL)

# Transactional scheme reminders are scheduled externally through the
# send_scheme_reminders management command. Every audience can be disabled
# independently, while the master switch defaults off for controlled rollout.
SCHEME_REMINDERS_ENABLED = env_bool("SCHEME_REMINDERS_ENABLED", False)
SCHEME_REMINDER_CUSTOMER_MONTHLY_PAYMENTS = env_bool("SCHEME_REMINDER_CUSTOMER_MONTHLY_PAYMENTS", False)
SCHEME_REMINDER_CUSTOMER_PAYMENT_UPDATES = env_bool("SCHEME_REMINDER_CUSTOMER_PAYMENT_UPDATES", False)
SCHEME_REMINDER_ELIGIBILITY_DAYS = env_int_list(
    "SCHEME_REMINDER_ELIGIBILITY_DAYS",
    "30,7,1",
    minimum=1,
    maximum=90,
    max_items=10,
)
SCHEME_REMINDER_CUSTOMER_ELIGIBILITY = env_bool(
    "SCHEME_REMINDER_CUSTOMER_ELIGIBILITY", True
)
SCHEME_REMINDER_OWNER_ELIGIBILITY = env_bool(
    "SCHEME_REMINDER_OWNER_ELIGIBILITY", True
)
SCHEME_REMINDER_OWNER_ALLOCATION_EXCEPTIONS = env_bool(
    "SCHEME_REMINDER_OWNER_ALLOCATION_EXCEPTIONS", True
)
SCHEME_REMINDER_CUSTOMER_REDEMPTIONS = env_bool(
    "SCHEME_REMINDER_CUSTOMER_REDEMPTIONS", True
)
SCHEME_REMINDER_OWNER_REDEMPTIONS = env_bool(
    "SCHEME_REMINDER_OWNER_REDEMPTIONS", True
)
SCHEME_REMINDER_RETRY_LIMIT = env_int(
    "SCHEME_REMINDER_RETRY_LIMIT", 3, minimum=1, maximum=10
)
SCHEME_REMINDER_BASE_URL = os.getenv(
    "SCHEME_REMINDER_BASE_URL", WAGTAILADMIN_BASE_URL
).strip().rstrip("/")
if (
    SCHEME_REMINDER_CUSTOMER_ELIGIBILITY
    or SCHEME_REMINDER_OWNER_ELIGIBILITY
) and not SCHEME_REMINDER_ELIGIBILITY_DAYS:
    raise ImproperlyConfigured(
        "SCHEME_REMINDER_ELIGIBILITY_DAYS cannot be empty while eligibility "
        "reminders are enabled"
    )
if SCHEME_REMINDERS_ENABLED and not any(
    [
        SCHEME_REMINDER_CUSTOMER_ELIGIBILITY,
        SCHEME_REMINDER_CUSTOMER_MONTHLY_PAYMENTS,
        SCHEME_REMINDER_CUSTOMER_PAYMENT_UPDATES,
        SCHEME_REMINDER_OWNER_ELIGIBILITY,
        SCHEME_REMINDER_OWNER_ALLOCATION_EXCEPTIONS,
        SCHEME_REMINDER_CUSTOMER_REDEMPTIONS,
        SCHEME_REMINDER_OWNER_REDEMPTIONS,
    ]
):
    raise ImproperlyConfigured(
        "SCHEME_REMINDERS_ENABLED requires at least one reminder audience"
    )
if not SCHEME_REMINDER_BASE_URL.startswith(("http://", "https://")):
    raise ImproperlyConfigured(
        "SCHEME_REMINDER_BASE_URL must be an absolute HTTP or HTTPS URL"
    )
if not DEBUG and not SCHEME_REMINDER_BASE_URL.startswith("https://"):
    raise ImproperlyConfigured(
        "SCHEME_REMINDER_BASE_URL must use HTTPS outside development"
    )
if (
    not DEBUG
    and SCHEME_REMINDERS_ENABLED
    and urlparse(SCHEME_REMINDER_BASE_URL).hostname not in ALLOWED_HOSTS
):
    raise ImproperlyConfigured(
        "SCHEME_REMINDER_BASE_URL host must be present in ALLOWED_HOSTS"
    )

# django-debug-toolbar
# https://django-debug-toolbar.readthedocs.io/en/latest/installation.html
# https://docs.djangoproject.com/en/dev/ref/settings/#internal-ips
INTERNAL_IPS = ["127.0.0.1"]

# https://docs.djangoproject.com/en/dev/topics/auth/customizing/#substituting-a-custom-user-model
AUTH_USER_MODEL = "accounts.CustomUser"

# django-allauth config
# https://docs.djangoproject.com/en/dev/ref/settings/#site-id
SITE_ID = 1

# https://docs.djangoproject.com/en/dev/ref/settings/#login-redirect-url
LOGIN_REDIRECT_URL = "schemes:post_login"

# https://django-allauth.readthedocs.io/en/latest/views.html#logout-account-logout
ACCOUNT_LOGOUT_REDIRECT_URL = "home"

# https://django-allauth.readthedocs.io/en/latest/installation.html?highlight=backends
AUTHENTICATION_BACKENDS = (
    "django.contrib.auth.backends.ModelBackend",
    "allauth.account.auth_backends.AuthenticationBackend",
)
# https://django-allauth.readthedocs.io/en/latest/configuration.html
ACCOUNT_SESSION_REMEMBER = True
ACCOUNT_LOGIN_METHODS = {"email"}
ACCOUNT_SIGNUP_FIELDS = ["email*", "password1*"]
ACCOUNT_UNIQUE_EMAIL = True
ACCOUNT_ADAPTER = "accounts.adapters.AccountAdapter"
ACCOUNT_REAUTHENTICATION_REQUIRED = True
SOCIALACCOUNT_ADAPTER = "accounts.adapters.SocialAccountAdapter"
SOCIALACCOUNT_AUTO_SIGNUP = False
SOCIALACCOUNT_EMAIL_AUTHENTICATION = False
SOCIALACCOUNT_EMAIL_AUTHENTICATION_AUTO_CONNECT = False
SOCIALACCOUNT_STORE_TOKENS = False
SOCIALACCOUNT_LOGIN_ON_GET = False
CUSTOMER_GOOGLE_LOGIN_ENABLED = env_bool("CUSTOMER_GOOGLE_LOGIN_ENABLED")
GOOGLE_OAUTH_CLIENT_ID = os.getenv("GOOGLE_OAUTH_CLIENT_ID", "").strip()
GOOGLE_OAUTH_CLIENT_SECRET = os.getenv("GOOGLE_OAUTH_CLIENT_SECRET", "").strip()
if bool(GOOGLE_OAUTH_CLIENT_ID) != bool(GOOGLE_OAUTH_CLIENT_SECRET):
    raise ImproperlyConfigured(
        "GOOGLE_OAUTH_CLIENT_ID and GOOGLE_OAUTH_CLIENT_SECRET must be set together"
    )
if CUSTOMER_GOOGLE_LOGIN_ENABLED and not (
    GOOGLE_OAUTH_CLIENT_ID and GOOGLE_OAUTH_CLIENT_SECRET
):
    raise ImproperlyConfigured(
        "Customer Google login requires GOOGLE_OAUTH_CLIENT_ID and "
        "GOOGLE_OAUTH_CLIENT_SECRET"
    )
SOCIALACCOUNT_PROVIDERS = {
    "google": {
        "SCOPE": ["profile", "email"],
        "AUTH_PARAMS": {"access_type": "online", "prompt": "select_account"},
    }
}
if GOOGLE_OAUTH_CLIENT_ID and GOOGLE_OAUTH_CLIENT_SECRET:
    SOCIALACCOUNT_PROVIDERS["google"]["APP"] = {
        "client_id": GOOGLE_OAUTH_CLIENT_ID,
        "secret": GOOGLE_OAUTH_CLIENT_SECRET,
        "key": "",
    }
CUSTOMER_INVITATION_EXPIRY_HOURS = env_int(
    "CUSTOMER_INVITATION_EXPIRY_HOURS",
    72,
    minimum=1,
    maximum=168,
)
PUBLIC_CUSTOMER_REGISTRATION_ENABLED = env_bool(
    "PUBLIC_CUSTOMER_REGISTRATION_ENABLED"
)
CUSTOMER_SELF_SERVICE_REGISTRATION_ENABLED = env_bool("CUSTOMER_SELF_SERVICE_REGISTRATION_ENABLED")
CUSTOMER_SELF_SERVICE_WELCOME_EMAIL_ENABLED = env_bool("CUSTOMER_SELF_SERVICE_WELCOME_EMAIL_ENABLED")
PUBLIC_FUNNEL_MEASUREMENT_ENABLED = env_bool("PUBLIC_FUNNEL_MEASUREMENT_ENABLED")
PUBLIC_REGISTRATION_EMAIL_EXPIRY_HOURS = env_int(
    "PUBLIC_REGISTRATION_EMAIL_EXPIRY_HOURS",
    24,
    minimum=1,
    maximum=72,
)
PUBLIC_REGISTRATION_ATTEMPTS_PER_HOUR = env_int(
    "PUBLIC_REGISTRATION_ATTEMPTS_PER_HOUR",
    5,
    minimum=1,
    maximum=20,
)
PUBLIC_REGISTRATION_ATTEMPT_RETENTION_HOURS = env_int(
    "PUBLIC_REGISTRATION_ATTEMPT_RETENTION_HOURS",
    24,
    minimum=2,
    maximum=168,
)
PUBLIC_REGISTRATION_TERMS_VERSION = os.getenv(
    "PUBLIC_REGISTRATION_TERMS_VERSION",
    "2026-09-05",
).strip()
PUBLIC_REGISTRATION_PRIVACY_VERSION = os.getenv(
    "PUBLIC_REGISTRATION_PRIVACY_VERSION",
    "2026-12-08",
).strip()
if (PUBLIC_CUSTOMER_REGISTRATION_ENABLED or CUSTOMER_SELF_SERVICE_REGISTRATION_ENABLED) and not (
    PUBLIC_REGISTRATION_TERMS_VERSION and PUBLIC_REGISTRATION_PRIVACY_VERSION
):
    raise ImproperlyConfigured(
        "Public customer registration requires nonblank Terms and Privacy versions"
    )
CUSTOMER_ACCOUNT_DELETION_ENABLED = env_bool(
    "CUSTOMER_ACCOUNT_DELETION_ENABLED"
)
CUSTOMER_ACCOUNT_DELETION_EMAIL_EXPIRY_HOURS = env_int(
    "CUSTOMER_ACCOUNT_DELETION_EMAIL_EXPIRY_HOURS",
    24,
    minimum=1,
    maximum=72,
)
CUSTOMER_ACCOUNT_DELETION_ATTEMPTS_PER_HOUR = env_int(
    "CUSTOMER_ACCOUNT_DELETION_ATTEMPTS_PER_HOUR",
    5,
    minimum=1,
    maximum=20,
)
CUSTOMER_ACCOUNT_DELETION_ATTEMPT_RETENTION_HOURS = env_int(
    "CUSTOMER_ACCOUNT_DELETION_ATTEMPT_RETENTION_HOURS",
    24,
    minimum=2,
    maximum=168,
)
CUSTOMER_ACCOUNT_DELETION_OWNER_REVIEW_DAYS = env_int(
    "CUSTOMER_ACCOUNT_DELETION_OWNER_REVIEW_DAYS",
    7,
    minimum=1,
    maximum=30,
)
CUSTOMER_ACCOUNT_DELETION_COMPLETION_TARGET_DAYS = env_int(
    "CUSTOMER_ACCOUNT_DELETION_COMPLETION_TARGET_DAYS",
    30,
    minimum=1,
    maximum=90,
)
CUSTOMER_ACCOUNT_DELETION_POLICY_VERSION = os.getenv(
    "CUSTOMER_ACCOUNT_DELETION_POLICY_VERSION",
    "",
).strip()
if (
    CUSTOMER_ACCOUNT_DELETION_ENABLED
    and not CUSTOMER_ACCOUNT_DELETION_POLICY_VERSION
):
    raise ImproperlyConfigured(
        "Customer account deletion requires an approved retention-policy version"
    )
CONFIGURED_PLANS_ENABLED = env_bool("CONFIGURED_PLANS_ENABLED")

CUSTOMER_ENROLMENT_REQUESTS_ENABLED = env_bool(
    "CUSTOMER_ENROLMENT_REQUESTS_ENABLED"
)
CUSTOMER_ENROLMENT_REQUEST_EXPIRY_DAYS = env_int(
    "CUSTOMER_ENROLMENT_REQUEST_EXPIRY_DAYS",
    30,
    minimum=1,
    maximum=90,
)
CUSTOMER_ENROLMENT_REQUEST_DISCLOSURE_VERSION = os.getenv(
    "CUSTOMER_ENROLMENT_REQUEST_DISCLOSURE_VERSION",
    "2026-09-04",
).strip()
if (
    CUSTOMER_ENROLMENT_REQUESTS_ENABLED
    and not CUSTOMER_ENROLMENT_REQUEST_DISCLOSURE_VERSION
):
    raise ImproperlyConfigured(
        "Customer enrolment requests require a nonblank disclosure version"
    )

# https://docs.djangoproject.com/en/dev/ref/settings/#csrf-trusted-origins
CSRF_TRUSTED_ORIGINS = env_list(
    "CSRF_TRUSTED_ORIGINS",
    "http://localhost:8000,http://127.0.0.1:8000",
)

# Secure-by-default production cookies and transport. Deployments terminating TLS
# at a trusted proxy may explicitly override the redirect setting.
SESSION_COOKIE_SECURE = not DEBUG
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SAMESITE = "Lax"
SECURE_SSL_REDIRECT = env_bool("SECURE_SSL_REDIRECT", not DEBUG)
SECURE_HSTS_SECONDS = env_int(
    "SECURE_HSTS_SECONDS", 0 if DEBUG else 3600, minimum=0
)
SECURE_HSTS_INCLUDE_SUBDOMAINS = env_bool("SECURE_HSTS_INCLUDE_SUBDOMAINS", False)
SECURE_HSTS_PRELOAD = env_bool("SECURE_HSTS_PRELOAD", False)
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
X_FRAME_OPTIONS = "DENY"

# Enable this only when every request reaches Django through a trusted proxy that
# overwrites X-Forwarded-Proto. Blindly trusting this header permits spoofing.
if env_bool("TRUST_PROXY_SSL_HEADER"):
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").strip().upper()
if LOG_LEVEL not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
    raise ImproperlyConfigured("LOG_LEVEL must be a standard Python logging level")

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {
        "redact_sensitive_auth_paths": {
            "()": "accounts.logging.SensitiveAuthPathFilter",
        }
    },
    "formatters": {
        "standard": {
            "format": "{asctime} {levelname} {name} {message}",
            "style": "{",
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "standard",
            "filters": ["redact_sensitive_auth_paths"],
        }
    },
    "root": {"handlers": ["console"], "level": LOG_LEVEL},
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": LOG_LEVEL,
            "propagate": False,
        }
    },
}
