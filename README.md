# FOLMEX

Matriz de soluciones para defectos de impresión. Django, Gunicorn y WhiteNoise.

## Railway

1. Crea un servicio desde `AtizapanProyectos/Motor`, rama `main`, directorio raíz `/`.
2. Usa **Railpack** como constructor. El proyecto incluye `Procfile`, `.python-version` y `railpack.json`. No necesita Dockerfile ni Compose.
3. Añade MySQL al mismo proyecto. En las variables del servicio web configura:

| Variable | Valor |
| --- | --- |
| `SECRET_KEY` | Secreto nuevo, aleatorio y largo |
| `DEBUG` | `False` |
| `DATABASE_URL` | Referencia `${{MySQL.MYSQL_URL}}`; ajusta `MySQL` al nombre del servicio |
| `TIME_ZONE` | `America/Mexico_City` |

También se admiten `MYSQL_URL`, o `MYSQLHOST`, `MYSQLPORT`, `MYSQLDATABASE`, `MYSQLUSER`, `MYSQLPASSWORD`; alternativamente sus equivalentes `DB_*`.

Si MySQL pertenece a otro proyecto de Railway, configura `DATABASE_URL` con su **Connection URL pública**. Cambia el último segmento por `/folmexbot` si ese es el nombre de la base existente. El valor puede ser la URL sola; también se admite la línea completa `DATABASE_URL=mysql://...` al copiarla. No uses el comando `mysql -h ...` ni una referencia `${{MySQL.MYSQL_URL}}` a un servicio de otro proyecto. El nombre de la base en la URL debe existir en el servidor.

4. Genera el dominio público del servicio. `RAILWAY_PUBLIC_DOMAIN` se incorpora automáticamente a hosts y orígenes CSRF. Si usas dominio propio, añade `ALLOWED_HOSTS=tu-dominio.com` y `CSRF_TRUSTED_ORIGINS=https://tu-dominio.com` (listas separadas por comas).
5. Si Railway no detecta el Procfile, copia su contenido después de `web:` al campo **Start Command**. Ese comando recoge estáticos, ejecuta migraciones, inicializa el catálogo si está vacío y arranca Gunicorn en `$PORT`.
6. Configura el healthcheck en `/health/`. Activa HTTPS y conserva las cookies seguras.

`bootstrap_catalog` crea las tablas de negocio que faltan porque los modelos heredados usan `managed=False`. Solo carga el catálogo cuando las cuatro tablas maestras están vacías; no sobrescribe catálogos existentes y nunca importa usuarios ni historiales. No publiques respaldos SQL. Para una base existente, realiza un respaldo privado antes de la primera actualización y comprueba que su esquema coincida con los modelos.

El estado del diagnóstico se conserva en la sesión de Django respaldada por la base de datos, compartida por los workers de Gunicorn.

## Desarrollo local

Instala Python 3.12, crea un entorno virtual e instala `requirements.txt`. Copia `.env.example` a `.env`, configura MySQL y ejecuta:

```sh
python manage.py migrate
python manage.py bootstrap_catalog
python manage.py runserver
```

Para una comprobación local sin MySQL puedes activar `DEBUG=True` y `ALLOW_SQLITE=True`; Railway debe utilizar una base persistente. `.env` y las bases locales están excluidos de Git.

## Marca y recursos

El logotipo proporcionado se sirve desde `static/img/folmex-logo.png`. Fuente Manrope con licencia OFL y librerías de gráficos/PDF incluidas localmente; WhiteNoise publica los recursos recogidos en `staticfiles`.

Referencias: [Railway y Django](https://railway.com/guides/django), [WhiteNoise](https://whitenoise.readthedocs.io/en/stable/django.html), [paquetes de Railpack](https://railpack.com/guides/installing-packages).
