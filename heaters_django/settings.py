import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "dev-heaters-django-secret-key"

DEBUG = True

ALLOWED_HOSTS: list[str] = ["*"]

INSTALLED_APPS = [
    "django.contrib.contenttypes",
    "django.contrib.staticfiles",
    "core",
]

MIDDLEWARE: list[str] = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
]

ROOT_URLCONF = "heaters_django.urls"

TEMPLATES: list[dict] = []

WSGI_APPLICATION = "heaters_django.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

LANGUAGE_CODE = "ru-ru"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True

STATIC_URL = "static/"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# URL основного Go‑сервиса и токен для псевдо‑авторизации
GO_SERVICE_BASE_URL = os.getenv("GO_SERVICE_BASE_URL", "http://localhost:8001")
ASYNC_RESULT_TOKEN = os.getenv("ASYNC_RESULT_TOKEN", "ASYNC1234")


