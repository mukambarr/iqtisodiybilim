import environ

from pathlib import Path

from email.utils import formataddr

BASE_DIR = Path(__file__).resolve().parent.parent

dev_env = environ.Env()
dev_env.read_env(BASE_DIR / '.envs/.env.dev')

prod_env = environ.Env()
prod_env.read_env(BASE_DIR / '.envs/.env.prod')

SECRET_KEY = dev_env("SECRET_KEY")

DEBUG = dev_env.bool("DEBUG")

ALLOWED_HOSTS = dev_env.list("ALLOWED_HOSTS")

CSRF_TRUSTED_ORIGINS = dev_env.list("CSRF_TRUSTED_ORIGINS")

# SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# SECURE_SSL_REDIRECT = not DEBUG
# SESSION_COOKIE_SECURE = not DEBUG
# CSRF_COOKIE_SECURE = not DEBUG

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

THIRD_PARTY_APPS = [
    'django_cleanup.apps.CleanupConfig',
]

LOCAL_APPS = [
    'apps.user',
    'apps.category',
    'apps.contact',
    'apps.article',
]

INSTALLED_APPS = DEFAULT_APPS + THIRD_PARTY_APPS + LOCAL_APPS

DEFAULT_MIDDLEWARES = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

CUSTOM_MIDDLEWARES = [
    # 'config.custom_middlewares.HostBasedRoutingMiddleware',
]

MIDDLEWARE = DEFAULT_MIDDLEWARES + CUSTOM_MIDDLEWARES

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

DATABASES = {'default': dev_env.db("DATABASE_URL")}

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

# STATIC_URL = "https://static.iqtisodiybilim.uz/"

STATIC_URL = "/static/"

STATIC_ROOT = BASE_DIR / 'staticfiles'

STATICFILES_DIRS = [BASE_DIR / 'static']

# MEDIA_URL = "https://media.iqtisodiybilim.uz/"

MEDIA_URL = "/media/"

MEDIA_ROOT = BASE_DIR / 'media'
