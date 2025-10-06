import os
from pathlib import Path
import sys

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent.parent
env_path = BASE_DIR / '.env'

load_dotenv(dotenv_path=env_path, override=True)

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'fake-key')

true_turple = ('true', '1', 'yes', 't', 'y')

DEBUG = os.getenv('DJANGO_DEBUG', 'false').lower() in true_turple

ALLOWED_HOSTS = os.getenv('DJANGO_ALLOWED_HOSTS', '127.0.0.1').split(',')

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # user apps
    'catalog.apps.CatalogConfig',
    'homepage.apps.HomepageConfig',
    'about.apps.AboutConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'lyceum.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'lyceum.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.'
        'password_validation.'
        'UserAttributeSimilarityValidator'
    },
    {
        'NAME': 'django.contrib.'
        'auth.'
        'password_validation'
        '.MinimumLengthValidator',
    },
    {
        'NAME': 'django.'
        'contrib.'
        'auth.password_validation.'
        'CommonPasswordValidator',
    },
    {
        'NAME': 'django.'
        'contrib.auth.'
        'password_validation.'
        'NumericPasswordValidator',
    },
]

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

STATIC_URL = 'static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

TESTING = 'test' in sys.argv or 'PYTEST_VERSION' in os.environ

IS_DEBUG = DEBUG or TESTING

if DEBUG:
    DebugToolbarMiddleware = 'debug_toolbar.middleware.DebugToolbarMiddleware'
    if not TESTING:
        if 'debug_toolbar' not in INSTALLED_APPS:
            INSTALLED_APPS.append('debug_toolbar')

        if 'debug_toolbar.middleware.DebugToolbarMiddleware' not in MIDDLEWARE:
            MIDDLEWARE.insert(0, DebugToolbarMiddleware)

        ALLOWED_HOSTS.append('127.0.0.1')

        INTERNAL_IPS = ['127.0.0.1']
