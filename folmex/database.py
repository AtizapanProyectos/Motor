"""Parse database environment values without exposing credentials in errors."""
import re

import dj_database_url
from django.core.exceptions import ImproperlyConfigured


def parse_database_url(value):
    """Accept either a URL or a pasted DATABASE_URL=URL environment line."""
    value = value.strip()
    # Environment dashboards expect only the value, but .env-style lines and
    # enclosing quotes are common when copying configuration from instructions.
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1].strip()
    value = re.sub(r"^(?:export\s+)?(?:DATABASE_URL|MYSQL_URL)\s*=\s*", "", value)
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1].strip()
    try:
        if not value or "\n" in value or "\r" in value:
            raise ValueError("Invalid environment value")
        config = dj_database_url.parse(value, conn_max_age=60, conn_health_checks=True)
        if config["ENGINE"] != "django.db.backends.sqlite3" and (
            not config.get("HOST") or not config.get("NAME")
        ):
            raise ValueError("Missing host or database")
        return config
    except (ValueError, dj_database_url.UnknownSchemeError, dj_database_url.ParseError):
        raise ImproperlyConfigured(
            "DATABASE_URL no es una conexión válida. Usa mysql://usuario:contraseña@host:puerto/folmexbot. "
            "En Railway, el nombre de la variable es DATABASE_URL y su valor es la URL completa. "
            "También se admite una línea DATABASE_URL= seguida de esa URL."
        ) from None
