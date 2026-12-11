import os
from pathlib import Path
from datetime import timedelta
from decouple import config

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = config('DJANGO_SECRET_KEY', default='django-insecure-change-this-in-production-12345')

DEBUG = config('DJANGO_DEBUG', default=True, cast=bool)

ALLOWED_HOSTS = config('DJANGO_ALLOWED_HOSTS', default='*', cast=lambda v: [s.strip() for s in v.split(',')])

INSTALLED_APPS = [
    'unfold',
    'unfold.contrib.filters',
    'unfold.contrib.forms',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'accounts',
    'onboarding',
    'customers',
    'feedback',
    'birthdays',
    'dashboard',
    'settings_app.apps.SettingsAppConfig',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'backend.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_USER_MODEL = 'accounts.User'

AUTH_PASSWORD_VALIDATORS = [
    # {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    # {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    # {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    # {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=24),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
}

CORS_ALLOWED_ORIGINS = [
    'https://careloopcx.com',
    'https://www.careloopcx.com',
    'http://localhost:5173',
    'http://localhost:3000',
    'http://127.0.0.1:5173',
    'http://127.0.0.1:3000',
    'http://localhost:5174',
]

CORS_ALLOW_CREDENTIALS = True

CSRF_TRUSTED_ORIGINS = [
    'https://careloopcx.com',
    'https://www.careloopcx.com',
    'http://localhost:5173',
    'http://127.0.0.1:5173',
    'http://localhost:5174',
]

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

USE_CONSOLE_EMAIL = config('USE_CONSOLE_EMAIL', default=True, cast=bool)

if USE_CONSOLE_EMAIL:
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
else:
    EMAIL_BACKEND = config('EMAIL_BACKEND', default='django.core.mail.backends.smtp.EmailBackend')

EMAIL_HOST = config('EMAIL_HOST', default='smtp.gmail.com')
EMAIL_PORT = config('EMAIL_PORT', default=587, cast=int)
EMAIL_HOST_USER = config('EMAIL_HOST_USER', default='')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD', default='')
EMAIL_USE_TLS = config('EMAIL_USE_TLS', default=True, cast=bool)
EMAIL_USE_SSL = config('EMAIL_USE_SSL', default=False, cast=bool)
DEFAULT_FROM_EMAIL = config('DEFAULT_FROM_EMAIL', default='noreply@careloop.com')
ADMIN_EMAIL = config('ADMIN_EMAIL', default='admin@careloop.com')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Unfold Admin Configuration
UNFOLD = {
    "SITE_TITLE": "CareLoopCx Admin",
    "SITE_HEADER": "CareLoopCx Admin",
    "SITE_URL": "/",
    "SITE_ICON": {
        "light": lambda request: "/static/logo.png",
        "dark": lambda request: "/static/logo.png",
    },
    "SITE_LOGO": {
        "light": lambda request: "/static/logo.png",
        "dark": lambda request: "/static/logo.png",
    },
    "SITE_SYMBOL": "speed",
    "SITE_FAVICONS": [
        {
            "rel": "icon",
            "href": "/static/favicon.ico",
            "sizes": "32x32",
        },
    ],
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "ENVIRONMENT": "backend.utils.environment_callback",
    "DASHBOARD_CALLBACK": "backend.utils.dashboard_callback",
    "LOGIN": {
        "image": lambda request: "/static/favicon.ico",
        "redirect_after": lambda request: "/admin/",
    },
    "STYLES": [
        lambda request: "/static/css/admin-custom.css",
    ],
    "SCRIPTS": [
        lambda request: "/static/js/admin-custom.js",
    ],
    "COLORS": {
        "primary": {
            "50": "240 249 250",
            "100": "224 242 241",
            "200": "199 233 231",
            "300": "163 216 213",
            "400": "109 190 186",
            "500": "10 135 145",
            "600": "8 115 124",
            "700": "7 95 102",
            "800": "7 77 82",
            "900": "6 63 67",
            "950": "2 38 41",
        },
    },
    "EXTENSIONS": {
        "modeltranslation": {
            "flags": {
                "en": "🇬🇧",
                "fr": "🇫🇷",
                "de": "🇩🇪",
            },
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": "Navigation",
                "separator": True,
                "items": [
                    {
                        "title": "Dashboard",
                        "icon": "dashboard",
                        "link": "/admin/",
                    },
                    {
                        "title": "Users",
                        "icon": "people",
                        "link": "/admin/accounts/user/",
                    },
                ],
            },
            {
                "title": "Customers",
                "separator": True,
                "items": [
                    {
                        "title": "Customers",
                        "icon": "person",
                        "link": "/admin/customers/customer/",
                    },
                    {
                        "title": "Orders",
                        "icon": "shopping_cart",
                        "link": "/admin/customers/customerorder/",
                    },
                    {
                        "title": "Check-ins",
                        "icon": "check_circle",
                        "link": "/admin/customers/checkin/",
                    },
                    {
                        "title": "Complaints",
                        "icon": "report_problem",
                        "link": "/admin/customers/complaint/",
                    },
                ],
            },
            {
                "title": "Feedback",
                "separator": True,
                "items": [
                    {
                        "title": "Feedback",
                        "icon": "star_rate",
                        "link": "/admin/feedback/feedback/",
                    },
                ],
            },
            {
                "title": "Birthdays",
                "separator": True,
                "items": [
                    {
                        "title": "Birthdays",
                        "icon": "cake",
                        "link": "/admin/birthdays/birthday/",
                    },
                ],
            },
            {
                "title": "Settings",
                "separator": True,
                "items": [
                    {
                        "title": "Business Profiles",
                        "icon": "business",
                        "link": "/admin/settings_app/businessprofile/",
                    },
                    {
                        "title": "Subscriptions",
                        "icon": "subscriptions",
                        "link": "/admin/settings_app/usersubscription/",
                    },
                    {
                        "title": "Notification Preferences",
                        "icon": "notifications",
                        "link": "/admin/settings_app/notificationpreferences/",
                    },
                ],
            },
        ],
    },
}
