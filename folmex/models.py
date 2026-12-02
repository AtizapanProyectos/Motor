# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models
from django.contrib.auth.models import User


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = "auth_group"


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey("AuthPermission", models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = "auth_group_permissions"
        unique_together = (("group", "permission"),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey("DjangoContentType", models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = "auth_permission"
        unique_together = (("content_type", "codename"),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "auth_user"


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = "auth_user_groups"
        unique_together = (("user", "group"),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = "auth_user_user_permissions"
        unique_together = (("user", "permission"),)


class Defectos(models.Model):
    id_defecto = models.AutoField(primary_key=True)
    nombre_defecto = models.CharField(max_length=255)
    descripcion = models.TextField()

    class Meta:
        managed = False
        db_table = "defectos"


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey(
        "DjangoContentType", models.DO_NOTHING, blank=True, null=True
    )
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = "django_admin_log"


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = "django_content_type"
        unique_together = (("app_label", "model"),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "django_migrations"


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = "django_session"


class Secciones(models.Model):
    id_seccion = models.AutoField(primary_key=True)
    nombre_seccion = models.CharField(max_length=255)

    class Meta:
        managed = False
        db_table = "secciones"


class Soluciones(models.Model):
    id_solucion = models.AutoField(primary_key=True)
    nombre_solucion = models.CharField(max_length=255)
    id_seccion = models.ForeignKey(Secciones, models.DO_NOTHING, db_column="id_seccion")

    class Meta:
        managed = False
        db_table = "soluciones"


class SolucionesDefectos(models.Model):
    id_solucion_defecto = models.AutoField(primary_key=True)
    id_solucion = models.ForeignKey(
        Soluciones, models.DO_NOTHING, db_column="id_solucion"
    )
    id_defecto = models.ForeignKey(Defectos, models.DO_NOTHING, db_column="id_defecto")
    tipo = models.CharField(max_length=1)

    class Meta:
        managed = False
        db_table = "soluciones_defectos"


class RegistroSoluciones(models.Model):
    id_registro = models.AutoField(primary_key=True)
    id_defecto = models.ForeignKey(
        "Defectos", on_delete=models.CASCADE, db_column="id_defecto"
    )
    id_solucion = models.ForeignKey(
        "Soluciones", on_delete=models.CASCADE, db_column="id_solucion"
    )
    fecha_solicitud = models.DateTimeField()
    efectivo = models.CharField(max_length=2)
    comentarios = models.TextField(blank=True, null=True)
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        db_table = "registro_soluciones"
        managed = False  # Indica a Django que no maneje esta tabla

        # En folmex/models.py


from django.db import models
from django.contrib.auth.models import User


# Asegúrate de que RegistroConsultas esté correctamente definido (fuera de comentarios)
class RegistroConsultas(models.Model):
    id_consulta = models.AutoField(primary_key=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, db_column="usuario_id")
    defecto = models.ForeignKey(
        "Defectos", on_delete=models.CASCADE, db_column="id_defecto"
    )
    fecha_consulta = models.DateTimeField()
    texto_consulta = models.TextField()

    class Meta:
        db_table = "registro_consultas"
        managed = False  # Si la tabla ya existe en la base de datos
