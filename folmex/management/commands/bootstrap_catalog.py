import json
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from django.db import connection, transaction
from folmex.models import Defectos, Secciones, Soluciones, SolucionesDefectos, RegistroSoluciones, RegistroConsultas


class Command(BaseCommand):
    help = "Crea las tablas del catálogo ausentes e importa solo el catálogo inicial en bases vacías."

    def handle(self, *args, **options):
        models = [Secciones, Defectos, Soluciones, SolucionesDefectos, RegistroSoluciones, RegistroConsultas]
        existing = set(connection.introspection.table_names())
        for model in models:
            if model._meta.db_table not in existing:
                with connection.schema_editor() as editor:
                    editor.create_model(model)
                existing.add(model._meta.db_table)
        master = models[:4]
        if any(model.objects.exists() for model in master):
            self.stdout.write("Catálogo existente conservado; no se sobrescriben registros.")
            return
        data = json.loads((Path(__file__).resolve().parents[2] / 'data' / 'catalog.json').read_text(encoding='utf-8'))
        columns = [ ['id_seccion','nombre_seccion'], ['id_defecto','nombre_defecto','descripcion'], ['id_solucion','nombre_solucion','id_seccion_id'], ['id_solucion_defecto','id_solucion_id','id_defecto_id','tipo'] ]
        with transaction.atomic():
            for model, fields in zip(master, columns):
                model.objects.bulk_create([model(**dict(zip(fields,row))) for row in data[model._meta.db_table]])
        self.stdout.write(self.style.SUCCESS("Catálogo inicial instalado. No se importaron cuentas ni historiales."))
