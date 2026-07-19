from pathlib import Path
import os
import environ

BASE_DIR = Path(__file__).resolve().parent.parent

dev_env = environ.Env()
dev_env.read_env(os.path.join(BASE_DIR, '.envs/.dev'))

prod_env = environ.Env()
prod_env.read_env(os.path.join(BASE_DIR, '.envs/.prod'))

SECRET_KEY = dev_env("SECRET_KEY")

# SECRET_KEY = prod_env("SECRET_KEY")

DEBUG = dev_env.bool('DEBUG')

# DEBUG = prod_env.bool('DEBUG')

ALLOWED_HOSTS = dev_env.list("ALLOWED_HOSTS")

# ALLOWED_HOSTS = prod_env.list("ALLOWED_HOSTS")

# CSRF_TRUSTED_ORIGINS=#

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_SSL_REDIRECT = True

SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_AGE = 60 * 60 * 24 * 7  # 1 week

CSRF_COOKIE_SECURE = True
CSRF_COOKIE_AGE = SESSION_COOKIE_AGE

AUTH_USER_MODEL = 'user.CustomUser'

LOGIN_URL = 'user:login'
LOGIN_REDIRECT_URL = 'user:my-profile'
LOGOUT_REDIRECT_URL = 'article:home'

DEFAULT_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

DEFAULT_APPS += [
    'django.contrib.sites',  # get_current_site uchun kerak
]

SITE_ID = 1

THIRD_PARTY_APPS = [
    'django_cleanup.apps.CleanupConfig',
]

LOCAL_APPS = [
    'apps.user',
    'apps.category',
    'apps.contact',
    'apps.article',
    'apps.common',
]

INSTALLED_APPS = DEFAULT_APPS + THIRD_PARTY_APPS + LOCAL_APPS

DEFAULT_MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

MIDDLEWARE = DEFAULT_MIDDLEWARE

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',

                'config.global_context.global_context'
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {'default': dev_env.db("DATABASE_URL")}

# DATABASES = {'default': prod_env.db("DATABASE_URL")}


AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

LANGUAGE_CODE = 'en'

TIME_ZONE = 'Asia/Tashkent'

USE_I18N = True

USE_TZ = True

STATIC_URL = '/static/'

STATIC_ROOT = BASE_DIR / 'staticfiles'

STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = '/media/'

MEDIA_ROOT = BASE_DIR / 'media'

# SMTP CONFIGURATION (with Brevo email service)

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp-relay.brevo.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_USE_SSL = False

EMAIL_HOST_USER = dev_env("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = dev_env("EMAIL_HOST_PASSWORD")
DEFAULT_FROM_EMAIL = dev_env("DEFAULT_FROM_EMAIL")

PASSWORD_RESET_TIMEOUT = 60 * 60 * 12  # 12 hour
