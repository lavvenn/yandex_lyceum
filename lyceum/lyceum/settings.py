import ast
import os
from pathlib import Path
import sys

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent.parent
env_path = BASE_DIR / '.env'

load_dotenv(dotenv_path=env_path, override=True)


def is_true(value):
    return value.lower() in {'true', 't', '1', 'yes', 'y', 'on', ''}


SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'fake-key')

true_turple = ('true', '1', 'yes', 't', 'y')

DEBUG = is_true(os.getenv('DJANGO_DEBUG', 'false'))

ALLOW_REVERSE = is_true(os.getenv('DJANGO_ALLOW_REVERSE', 'true'))

try:
    ALLOWED_HOSTS = ast.literal_eval(os.getenv('DJANGO_ALLOWED_HOSTS') or '[]')

except Exception:
    ALLOWED_HOSTS = [os.getenv('DJANGO_ALLOWED_HOSTS')]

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

if ALLOW_REVERSE:
    reverse_middleware = 'lyceum.middleware.ReverseEatch10RuWordsMiddleware'
    MIDDLEWARE.append(reverse_middleware)


if DEBUG:
    INSTALLED_APPS.append('debug_toolbar')

    MIDDLEWARE.append('debug_toolbar.middleware.DebugToolbarMiddleware')

    INTERNAL_IPS = ['127.0.0.1']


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
