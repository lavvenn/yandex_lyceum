__all__ = ()

import os
from pathlib import Path

from django.utils.translation import gettext_lazy as _
from dotenv import load_dotenv

from lyceum.ckeditor5_config import MY_CONFIG_CKEDITOR


BASE_DIR = Path(__file__).resolve().parent.parent


load_dotenv()


def is_true(value):
    return value.lower() in {'true', 't', '1', 'yes', 'y', 'on', ''}


SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'fake-key')

DEBUG = is_true(os.getenv('DJANGO_DEBUG', 'false'))

ALLOW_REVERSE = is_true(os.getenv('DJANGO_ALLOW_REVERSE', 'true'))

ALLOWED_HOSTS = os.getenv('DJANGO_ALLOWED_HOSTS', '*').split(',')

INSTALLED_APPS = [
    'django_ckeditor_5',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'sorl.thumbnail',
    # user apps
    'about.apps.AboutConfig',
    'catalog.apps.CatalogConfig',
    'core.apps.CoreConfig',
    'download.apps.DownloadConfig',
    'feedback.apps.FeedbackConfig',
    'homepage.apps.HomepageConfig',
    'rating.apps.RatingConfig',
    'statistics_app.apps.StatisticsAppConfig',
    'users.apps.UsersConfig',
    # other
    'django_cleanup.apps.CleanupConfig',
]

MIDDLEWARE = [
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'lyceum.middleware.ReverseEatch10RuWordsMiddleware',
    'users.middleware.UserProxyMiddleware',
    'users.middleware.TimezoneMiddleware',
]


if DEBUG:
    INSTALLED_APPS.append('debug_toolbar')

    MIDDLEWARE.insert(0, 'debug_toolbar.middleware.DebugToolbarMiddleware')

    INTERNAL_IPS = ['127.0.0.1']


ROOT_URLCONF = 'lyceum.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': ['templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'users.context_processors.birthday_context',
            ],
        },
    },
]

WSGI_APPLICATION = 'lyceum.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    },
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation'
        '.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation'
        '.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation'
        '.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation'
        '.NumericPasswordValidator',
    },
]

AUTHENTICATION_BACKENDS = [
    'users.backends.EmailAuthBackend',
    'django.contrib.auth.backends.ModelBackend',
]

MAX_AUTH_ATTEMPTS = 3


EMAIL_BACKEND = 'django.core.mail.backends.filebased.EmailBackend'
EMAIL_FILE_PATH = BASE_DIR / 'send_mail'

MAIL = os.getenv(
    'DJANGO_MAIL',
    'fake_email@django.com',
)


USE_I18N = True

LANGUAGES = [
    ('ru-RU', _('Русский')),
    ('en', _('English')),
]

LANGUAGE_CODE = 'ru-ru'


LOCALE_PATHS = [
    BASE_DIR / 'locale',
]
TIME_ZONE = 'UTC'
USE_TZ = True


STATIC_ROOT = BASE_DIR / 'static'
STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static_dev',
]

MEDIA_URL = 'media/'

if DEBUG:
    MEDIA_ROOT = BASE_DIR / 'dev_media'
else:
    MEDIA_ROOT = BASE_DIR / 'media'

if DEBUG:
    MEDIA_ROOT = BASE_DIR / 'dev_media/'

CKEDITOR_5_CONFIGS = MY_CONFIG_CKEDITOR
CKEDITOR_5_CUSTOM_CSS = 'css/ckeditor5/admin_dark_mode_fix.css'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = 'users:login'
LOGIN_REDIRECT_URL = 'users:profile'
LOGOUT_REDIRECT_URL = ''

if DEBUG:
    DEFAULT_USER_IS_ACTIVE = True
else:
    DEFAULT_USER_IS_ACTIVE = is_true(
        os.getenv(
            'DJANGO_DEFAULT_USER_IS_ACTIVE',
            'false',
        ),
    )
