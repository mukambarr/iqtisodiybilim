import environ

from pathlib import Path

from email.utils import formataddr

BASE_DIR = Path(__file__).resolve().parent.parent

dev_env = environ.Env()
dev_env.read_env(BASE_DIR / '.envs/.env.dev')

prod_env = environ.Env()
prod_env.read_env(BASE_DIR / '.envs/.env.prod')

SECRET_KEY = prod_env("SECRET_KEY")
# SECRET_KEY = dev_env("SECRET_KEY")

DEBUG = prod_env.bool('DEBUG')
# DEBUG = dev_env.bool('DEBUG')

ALLOWED_HOSTS = prod_env.list("ALLOWED_HOSTS")
# ALLOWED_HOSTS = dev_env.list("ALLOWED_HOSTS")

CSRF_TRUSTED_ORIGINS = prod_env.list("CSRF_TRUSTED_ORIGINS")
# CSRF_TRUSTED_ORIGINS = dev_env.list("CSRF_TRUSTED_ORIGINS")

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

SECURE_SSL_REDIRECT = not DEBUG
SESSION_COOKIE_SECURE = not DEBUG
CSRF_COOKIE_SECURE = not DEBUG

AUTH_USER_MODEL = 'user.CustomUser'

LOGIN_URL = 'user:login'
LOGIN_REDIRECT_URL = 'user:my-profile'
LOGOUT_REDIRECT_URL = 'article:home'

SITE_ID = 1

DEFAULT_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.sites',
    'django.contrib.staticfiles',
]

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

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / "templates"],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'config.global_context.global_context',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {'default': prod_env.db("DATABASE_URL")}
# DATABASES = {'default': dev_env.db("DATABASE_URL")}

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

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = "smtp-relay.brevo.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = prod_env("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = prod_env("EMAIL_HOST_PASSWORD")
DEFAULT_FROM_EMAIL = formataddr((
    prod_env("DEFAULT_FROM_NAME"),
    prod_env("DEFAULT_FROM_EMAIL"),
))

# EMAIL_HOST_USER = dev_env("EMAIL_HOST_USER")
# EMAIL_HOST_PASSWORD = dev_env("EMAIL_HOST_PASSWORD")
# DEFAULT_FROM_EMAIL = formataddr((
#     dev_env("DEFAULT_FROM_NAME"),
#     dev_env("DEFAULT_FROM_EMAIL"),
# ))
