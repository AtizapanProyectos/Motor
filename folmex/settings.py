from pathlib import Path
import os
from .database import parse_database_url
from dotenv import load_dotenv
from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=False)
def flag(name, default=False):
    return os.getenv(name, str(default)).lower() in {"1", "true", "yes"}
def items(name, default=""):
    return [value.strip() for value in os.getenv(name, default).split(",") if value.strip()]
DEBUG = flag("DEBUG")
SECRET_KEY = os.getenv("SECRET_KEY", "")
if not SECRET_KEY:
    if DEBUG:
        SECRET_KEY = "local-development-only-change-before-deployment"
    else:
        raise ImproperlyConfigured("Configura SECRET_KEY en las variables del servicio.")
ALLOWED_HOSTS = items("ALLOWED_HOSTS", "localhost,127.0.0.1")
production_domain = "motor-production-e8e9ab53.up.railway.app"
railway_domain = os.getenv("RAILWAY_PUBLIC_DOMAIN")
for host in (production_domain, railway_domain):
    if host and host not in ALLOWED_HOSTS:
        ALLOWED_HOSTS.append(host)
CSRF_TRUSTED_ORIGINS = items("CSRF_TRUSTED_ORIGINS")
for host in (production_domain, railway_domain):
    if host and "https://" + host not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append("https://" + host)
INSTALLED_APPS = ["django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes", "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles", "folmex", "bot", "Analitica"]
MIDDLEWARE = ["django.middleware.security.SecurityMiddleware", "whitenoise.middleware.WhiteNoiseMiddleware", "django.contrib.sessions.middleware.SessionMiddleware", "django.middleware.locale.LocaleMiddleware", "django.middleware.common.CommonMiddleware", "django.middleware.csrf.CsrfViewMiddleware", "django.contrib.auth.middleware.AuthenticationMiddleware", "django.contrib.messages.middleware.MessageMiddleware", "django.middleware.clickjacking.XFrameOptionsMiddleware"]
ROOT_URLCONF = "folmex.urls"
LOGIN_URL = "login"
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
TEMPLATES = [{"BACKEND":"django.template.backends.django.DjangoTemplates", "DIRS":[BASE_DIR / "templates"], "APP_DIRS":True, "OPTIONS":{"context_processors":["django.template.context_processors.debug", "django.template.context_processors.request", "django.contrib.auth.context_processors.auth", "django.contrib.messages.context_processors.messages"]}}]
WSGI_APPLICATION = "folmex.wsgi.application"
database_url = os.getenv("DATABASE_URL") or os.getenv("MYSQL_URL")
if database_url:
    DATABASES = {"default":parse_database_url(database_url)}
elif os.getenv("MYSQLHOST") or os.getenv("DB_HOST"):
    DATABASES = {"default":{"ENGINE":"django.db.backends.mysql", "NAME":os.getenv("MYSQLDATABASE", os.getenv("DB_NAME", "railway")), "USER":os.getenv("MYSQLUSER", os.getenv("DB_USER", "")), "PASSWORD":os.getenv("MYSQLPASSWORD", os.getenv("DB_PASSWORD", "")), "HOST":os.getenv("MYSQLHOST", os.getenv("DB_HOST", "")), "PORT":os.getenv("MYSQLPORT", os.getenv("DB_PORT", "3306")), "CONN_MAX_AGE":60, "CONN_HEALTH_CHECKS":True}}
elif flag("ALLOW_SQLITE"):
    DATABASES = {"default":{"ENGINE":"django.db.backends.sqlite3", "NAME":BASE_DIR / "local.sqlite3"}}
else:
    raise ImproperlyConfigured("Configura DATABASE_URL o las variables MYSQLHOST/MYSQLDATABASE/MYSQLUSER/MYSQLPASSWORD/MYSQLPORT.")
if DATABASES["default"]["ENGINE"] == "django.db.backends.mysql":
    DATABASES["default"]["OPTIONS"] = {**DATABASES["default"].get("OPTIONS", {}), "charset":"utf8mb4", "init_command":"SET sql_mode='STRICT_TRANS_TABLES'"}
AUTH_PASSWORD_VALIDATORS = [{"NAME":"django.contrib.auth.password_validation.UserAttributeSimilarityValidator"}, {"NAME":"django.contrib.auth.password_validation.MinimumLengthValidator"}, {"NAME":"django.contrib.auth.password_validation.CommonPasswordValidator"}, {"NAME":"django.contrib.auth.password_validation.NumericPasswordValidator"}]
LANGUAGE_CODE = "es-mx"
TIME_ZONE = os.getenv("TIME_ZONE", "America/Mexico_City")
USE_I18N = True
USE_TZ = True
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]
STORAGES = {"default":{"BACKEND":"django.core.files.storage.FileSystemStorage"}, "staticfiles":{"BACKEND":"whitenoise.storage.CompressedManifestStaticFilesStorage"}}
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SESSION_COOKIE_SECURE = flag("SESSION_COOKIE_SECURE", not DEBUG)
CSRF_COOKIE_SECURE = flag("CSRF_COOKIE_SECURE", not DEBUG)
SECURE_SSL_REDIRECT = flag("SECURE_SSL_REDIRECT", not DEBUG)
SECURE_HSTS_SECONDS = int(os.getenv("SECURE_HSTS_SECONDS", "31536000" if not DEBUG else "0"))
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
X_FRAME_OPTIONS = "DENY"
