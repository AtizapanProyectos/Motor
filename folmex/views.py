from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.http import JsonResponse
import json
from django.views.decorators.csrf import csrf_exempt
from folmex.models import *
from datetime import datetime
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.views.decorators.cache import never_cache
from django.utils import timezone
from datetime import timedelta
from .models import Defectos, RegistroConsultas, Defectos
def session_conversations(request):
    request.session.modified = True
    return request.session.setdefault("conversations", {})


def inicio(request):
    return render(request, 'inicio.html', {
        'title': 'Pagina Principal | Inicio'
    })


# Registro de usuario
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()  # Guardar el nuevo usuario
            messages.success(request, "Cuenta creada con éxito")
            # Opcionalmente, hacer login automático del nuevo usuario
            login(request, user)  # HOLA ESTE ES EL ARCHIVO FINAL JEJEJEJEJEJEJEJEJEJ XD GFDHFGDG
            return redirect('login')  # Redirigir al login después del registro
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {
        'form': form,
        'title': 'Registro'
    })

# Iniciar sesión
from django.urls import reverse

def login_view(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('proyecto_matriz_de_soluciones')  # Redirigir directamente a la página principal
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    # Para solicitudes GET, simplemente renderiza la plantilla de login
    return render(request, 'login.html', {'title': 'Inicio de sesión'})

# Cerrar sesión
def logout_view(request):
    logout(request)
    return redirect('login')  # Redirige al login después de cerrar sesión

# Página principal después del login
@never_cache
@login_required
def tralalaero_view(request):
    # Verificación adicional aunque debería ser redundante con @login_required
    if not request.user.is_authenticated:
        logout(request)  # Forzar logout por si acaso
        return redirect('login')

    response = render(request, 'proyecto_matriz_de_soluciones.html', {
        'title': 'Proyecto Matriz de Soluciones'
    })
    # Agregar encabezados para evitar el caché
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.shortcuts import render
from .models import RegistroConsultas, RegistroSoluciones, Defectos
import json

@never_cache
@login_required
def estadisticas(request):
    # Obtener el período actual desde la sesión
    periodo_actual = request.session.get('periodo_estadisticas', 'mensual')

    # Establecer el rango de fechas según el período
    today = timezone.now()
    if periodo_actual == 'semanal':
        start_date = today - timedelta(days=7)
    elif periodo_actual == 'mensual':
        start_date = today - timedelta(days=30)
    else:  # anual
        start_date = today - timedelta(days=365)

    # Obtener registros de consultas con select_related para optimizar relaciones
    consultas_qs = RegistroConsultas.objects.select_related('usuario', 'defecto').filter(
        fecha_consulta__gte=start_date
    ).all()
    consultas = [
        {
            'id_consulta': c.id_consulta,
            'usuario_id': c.usuario.id if c.usuario else None,
            'id_defecto': c.defecto.id_defecto if c.defecto else None,
            'fecha_consulta': c.fecha_consulta.strftime('%Y-%m-%d %H:%M:%S'),
            'texto_consulta': c.texto_consulta
        }
        for c in consultas_qs
    ]

    # Obtener registros de soluciones con select_related
    soluciones_qs = RegistroSoluciones.objects.select_related('id_defecto', 'id_solucion', 'usuario').filter(
        fecha_solicitud__gte=start_date
    ).all()
    soluciones = [
        {
            'id_registro': s.id_registro,
            'id_defecto': s.id_defecto.id_defecto if s.id_defecto else None,
            'id_solucion': s.id_solucion.id_solucion if s.id_solucion else None,
            'nombre_solucion': s.id_solucion.nombre_solucion if s.id_solucion else "",  # Obtener el nombre de la solución
            'fecha_solicitud': s.fecha_solicitud.strftime('%Y-%m-%d %H:%M:%S'),
            'efectivo': s.efectivo,
            'comentarios': s.comentarios,
            'usuario_id': s.usuario.id if s.usuario else None
        }
        for s in soluciones_qs
    ]

    # Obtener nombres de defectos como diccionario id -> nombre
    defectos = dict(Defectos.objects.values_list('id_defecto', 'nombre_defecto'))

    # Obtener nombres de soluciones como diccionario id -> nombre
    soluciones_dict = dict(Soluciones.objects.values_list('id_solucion', 'nombre_solucion'))

    # Preparar datos para los gráficos

    # Contar defectos
    defectos_count = {}
    for solucion in soluciones:
        defecto_id = solucion['id_defecto']
        if defecto_id in defectos:
            defecto_nombre = defectos[defecto_id]
            if defecto_nombre in defectos_count:
                defectos_count[defecto_nombre] += 1
            else:
                defectos_count[defecto_nombre] = 1

    # Contar soluciones usando los nombres en lugar de IDs
    soluciones_count = {}
    for solucion in soluciones:
        solucion_id = solucion['id_solucion']
        if solucion_id and solucion_id in soluciones_dict:
            nombre_solucion = soluciones_dict[solucion_id]
            if nombre_solucion in soluciones_count:
                soluciones_count[nombre_solucion] += 1
            else:
                soluciones_count[nombre_solucion] = 1

    # Ordenar y limitar a las 3 soluciones más comunes
    soluciones_ordenadas = sorted(soluciones_count.items(), key=lambda x: x[1], reverse=True)[:3]

    # Convertir a JSON para enviar al template
    soluciones_labels = json.dumps([item[0] for item in soluciones_ordenadas])
    soluciones_valores = json.dumps([item[1] for item in soluciones_ordenadas])

    # Ordenar y limitar a los 10 defectos más comunes
    defectos_ordenados = sorted(defectos_count.items(), key=lambda x: x[1], reverse=True)[:10]

    # Convertir a JSON para enviar al template
    defectos_labels = json.dumps([item[0] for item in defectos_ordenados])
    defectos_valores = json.dumps([item[1] for item in defectos_ordenados])

    # Calcular efectividad
    efectivos = 0
    no_efectivos = 0
    neutral = 0
    for solucion in soluciones:
        if solucion['efectivo'].lower() in ('sí', 'si'):
            efectivos += 1
        elif solucion['efectivo'].lower() == 'no':
            no_efectivos += 1
        else:
            neutral += 1

    efectividad_valores = json.dumps([efectivos, no_efectivos, neutral])

    # NUEVO: Obtener conteo de soluciones para TODOS los defectos registrados
    # Primero, obtener todos los defectos de la base de datos
    todos_defectos_count = {}

    # Inicializar el contador con todos los defectos en cero
    for defecto_id, defecto_nombre in defectos.items():
         todos_defectos_count[defecto_nombre] = 0

    # Ahora contar las soluciones para cada defecto
    for consulta in consultas:
        defecto_id = consulta['id_defecto']
        if defecto_id in defectos:
            defecto_nombre = defectos[defecto_id]
            todos_defectos_count[defecto_nombre] += 1


    # Ordenar todos los defectos alfabéticamente para la nueva gráfica
    todos_defectos_ordenados = sorted(todos_defectos_count.items(), key=lambda x: x[0])

    # Convertir a JSON para la nueva gráfica
    todos_defectos_labels = json.dumps([item[0] for item in todos_defectos_ordenados])
    todos_defectos_soluciones = json.dumps([item[1] for item in todos_defectos_ordenados])

    context = {
        'soluciones_labels': soluciones_labels,
        'soluciones_valores': soluciones_valores,
        'datos_consultas': consultas,
        'datos_soluciones': soluciones,
        'nombres_defectos': defectos,
        'periodo_actual': periodo_actual,
        'defectos_labels': defectos_labels,
        'defectos_valores': defectos_valores,
        'efectividad_valores': efectividad_valores,
        # Nuevas variables para la gráfica completa
        'todos_defectos_labels': todos_defectos_labels,
        'todos_defectos_soluciones': todos_defectos_soluciones,
    }

    return render(request, 'estadisticas.html', context)



@login_required
def actualizar_periodo_estadisticas(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            periodo = data.get('periodo', 'mensual')
            request.session['periodo_estadisticas'] = periodo
            return JsonResponse({'status': 'success'})
        except json.JSONDecodeError:
            return JsonResponse({'status': 'invalid json'}, status=400)
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=500)

    return JsonResponse({'status': 'error', 'message': 'Solo se acepta método POST'}, status=400)

@never_cache
@login_required
def chat_view(request):
    response = render(request, 'chat.html', {'title': 'Chat'})
    # Agregar encabezados para evitar el caché
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

suggestions_list = [
    "Hola",
    "Hola, ¿cómo estás?",
    "Hola, ¿qué tal?",
    "Hola, ¿en qué puedo ayudarte?",
    "Hola, bienvenido",
    "¿cómo estás?",
]

@login_required
def autocomplete(request):
    if request.method == 'POST':
        try:
            # Decodificar el cuerpo de la solicitud
            data = json.loads(request.body)
            user_input = data.get('input', '').strip().lower()

            # Obtener el usuario actual
            current_user = request.user

            # Consultar la base de datos para obtener los defectos que coincidan con la entrada del usuario
            defectos = Defectos.objects.filter(nombre_defecto__icontains=user_input)

            # Ya no registramos la consulta automáticamente aquí
            # Ahora lo hacemos solo cuando se presiona el botón Guardar

            # Crear una lista de sugerencias con el nombre y la descripción de los defectos
            suggestions = [
                {
                    "id": defecto.id_defecto,
                    "nombre": defecto.nombre_defecto,
                    "descripcion": defecto.descripcion
                }
                for defecto in defectos
            ]

            return JsonResponse({'suggestions': suggestions})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Método no permitido'}, status=405)



@require_http_methods(["GET", "POST"])
@login_required

def chatbot(request):
    conversation_state = session_conversations(request)


    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '').strip().lower()
            is_solution_selection = data.get('is_solution_selection', False)
            auto_save = data.get('auto_save', False)

            current_user = request.user
            user_id = str(current_user.id)
            if data.get('reset') is True:
                conversation_state.pop(user_id, None)
                return JsonResponse({'success': True})

            state = conversation_state.get(user_id, {})

            # 1. Procesar cuando se seleccionó una solución
            if state.get('awaiting_solution_description') or is_solution_selection:
                solucion_resolvio = user_message
                problema_resuelto = state.get('problema_resuelto', 'Desconocido')

                defectos_filtrados = Defectos.objects.filter(nombre_defecto__icontains=problema_resuelto)
                object_solicion = Soluciones.objects.filter(nombre_solucion=solucion_resolvio)

                print(f"✅ Problema resuelto: {defectos_filtrados}")
                print(f"✅ Solución que resolvió el problema: {object_solicion}")
                print(f"✅ Usuario que consultó: {current_user.username}")

                state['selected_defecto'] = problema_resuelto
                state['selected_solucion'] = solucion_resolvio
                conversation_state[user_id] = state

                if auto_save:
                    defecto = defectos_filtrados.first()
                    solucion = object_solicion.first()

                    nuevo_registro = RegistroSoluciones(
                        id_defecto=defecto,
                        id_solucion=solucion,
                        fecha_solicitud=timezone.now(),
                        efectivo='SI',
                        comentarios=f"Solución proporcionada: {solucion.nombre_solucion}",
                        usuario=current_user
                    )
                    nuevo_registro.save()
                    print(f"✅ Nuevo registro creado: {nuevo_registro}")

                return JsonResponse({'response': "✅ Perfecto. He registrado tu selección. Si deseas guardar esta información en la base de datos, por favor utiliza el botón 'Guardar'.", 'show_yes_no_buttons': False})

            # 2. Respuesta sobre efectividad (segunda vuelta)
            if state.get('awaiting_effectiveness_response'):
                if user_message in ['sí', 'si', 's', 'yes']:
                    response = "🎉 ¡Genial! ¿Cuál fue la solución que resolvió el problema? 😊"
                    solutions = [sol['nombre_solucion'] for sol in state.get('current_solutions', [])]
                    state['awaiting_solution_description'] = True
                    conversation_state[user_id] = state
                    return JsonResponse({'response': response, 'show_yes_no_buttons': False, 'solutions': solutions})

                elif user_message in ['no', 'n']:
                    solutions = state['solutions']
                    current_type = state['current_type']
                    next_type = chr(ord(current_type) + 1)
                    next_solutions = [s for s in solutions if s['tipo'] == next_type]

                    if next_solutions:
                        response = f"🔍 Vamos con las soluciones de Tipo {next_type}:\n\n"
                        response += "\n".join(f"- {sol['nombre_solucion']}" for sol in next_solutions)
                        response += "\n¿Alguna de estas soluciones resolvió tu problema?"
                        state.update({
                            'awaiting_effectiveness_response': True,
                            'current_type': next_type,
                            'current_solutions': next_solutions
                        })
                        conversation_state[user_id] = state
                        return JsonResponse({'response': response, 'show_yes_no_buttons': True})
                    else:
                        defecto = Defectos.objects.filter(nombre_defecto__icontains=state.get('problema_resuelto', '')).first()
                        ultima_solucion = state.get('current_solutions', [{}])[0].get('nombre_solucion', 'Desconocida')
                        RegistroSoluciones.objects.create(
                            id_defecto=defecto,
                            id_solucion=Soluciones.objects.filter(nombre_solucion=ultima_solucion).first(),
                            fecha_solicitud=timezone.now(),
                            efectivo='NO',
                            comentarios=f"La solución '{ultima_solucion}' no resolvió el problema.",
                            usuario=current_user
                        )
                        conversation_state[user_id] = {}
                        return JsonResponse({'response': "⚠️ No hay más soluciones disponibles. Gracias por tu retroalimentación. ¿Necesitas ayuda con otro defecto? 🤔", 'show_yes_no_buttons': False})

                else:
                    return JsonResponse({'response': "❌ No entendí tu respuesta. Por favor, responde 'Sí' o 'No'.", 'show_yes_no_buttons': True})

            # 3. Respuesta de efectividad inicial
            if state.get('awaiting_response'):
                if user_message in ['sí', 'si', 's', 'yes']:
                    response = "🎉 ¡Genial! ¿Cuál fue la solución que resolvió el problema? 😊"
                    solutions = [sol['nombre_solucion'] for sol in state.get('current_solutions', [])]
                    state['awaiting_solution_description'] = True
                    conversation_state[user_id] = state
                    return JsonResponse({'response': response, 'show_yes_no_buttons': False, 'solutions': solutions})

                elif user_message in ['no', 'n']:
                    solutions = state['solutions']
                    current_type = state['current_type']
                    next_type = chr(ord(current_type) + 1)
                    next_solutions = [s for s in solutions if s['tipo'] == next_type]

                    if next_solutions:
                        response = f"🔍 Vamos con las soluciones de Tipo {next_type}:\n\n"
                        response += "\n".join(f"- {sol['nombre_solucion']}" for sol in next_solutions)
                        response += "\n¿Alguna de estas soluciones resolvió tu problema?"
                        state.update({
                            'awaiting_response': True,
                            'current_type': next_type,
                            'current_solutions': next_solutions
                        })
                        conversation_state[user_id] = state
                        return JsonResponse({'response': response, 'show_yes_no_buttons': True})
                    else:
                        state['awaiting_response'] = False
                        state['awaiting_report_response'] = True
                        conversation_state[user_id] = state
                        return JsonResponse({'response': "😔 Lo siento, parece que ninguna de las soluciones sugeridas funcionó. ¿Deseas reportar esto?", 'show_yes_no_buttons': True})

                else:
                    return JsonResponse({'response': "❌ No entendí tu respuesta. Por favor, responde 'Sí' o 'No'.", 'show_yes_no_buttons': True})

            # 4. Reporte de falla total
            if state.get('awaiting_report_response'):
                if user_message in ['sí', 'si', 's', 'yes']:
                    defecto = Defectos.objects.filter(nombre_defecto__icontains=state.get('problema_resuelto', '')).first()
                    RegistroSoluciones.objects.create(
                        id_defecto=defecto,
                        fecha_solicitud=timezone.now(),
                        efectivo='NO',
                        id_solucion=Soluciones.objects.filter(nombre_solucion=state['current_solutions'][0]['nombre_solucion']).first(),
                        comentarios="Ninguna de las soluciones sugeridas funcionó; se registra la primera opción del último nivel revisado.",
                        usuario=current_user
                    )
                    conversation_state[user_id] = {}
                    return JsonResponse({'response': "📝 Gracias por tu reporte. Investigaremos este problema. ¿Necesitas ayuda con algo más? 😊", 'show_yes_no_buttons': False})

                elif user_message in ['no', 'n']:
                    conversation_state[user_id] = {}
                    return JsonResponse({'response': "¿Necesitas ayuda con algún otro defecto? 🤔", 'show_yes_no_buttons': False})

                else:
                    return JsonResponse({'response': "❌ No entendí tu respuesta. Por favor, responde 'Sí' o 'No'.", 'show_yes_no_buttons': True})

            # 5. Nueva consulta de defecto
            conversation_state[user_id] = {}  # Reiniciar estado
            defecto = Defectos.objects.filter(nombre_defecto__icontains=user_message).first()
            if defecto:
                soluciones_defecto = SolucionesDefectos.objects.filter(id_defecto=defecto.id_defecto).order_by('tipo')
                soluciones = []
                for sd in soluciones_defecto:
                    solucion = Soluciones.objects.get(id_solucion=sd.id_solucion_id)
                    soluciones.append({'nombre_solucion': solucion.nombre_solucion, 'tipo': sd.tipo})

                if soluciones:
                    grouped = {}
                    for s in soluciones:
                        grouped.setdefault(s['tipo'], []).append(s)

                    if 'A' in grouped:
                        response = f"🔧 Soluciones para el defecto '{defecto.nombre_defecto}':\n\n📋 Tipo A:\n"
                        response += "\n".join(f"- {sol['nombre_solucion']}" for sol in grouped['A'])
                        response += "\n¿Alguna de estas soluciones resolvió tu problema?"
                        conversation_state[user_id] = {
                            'awaiting_response': True,
                            'solutions': soluciones,
                            'current_type': 'A',
                            'current_solutions': grouped['A'],
                            'problema_resuelto': defecto.nombre_defecto
                        }
                        return JsonResponse({'response': response, 'show_yes_no_buttons': True})
                    else:
                        return JsonResponse({'response': "⚠️ No se encontraron soluciones de Tipo A para este defecto. ¿Necesitas ayuda con otro defecto? 🤔", 'show_yes_no_buttons': False})
                else:
                    return JsonResponse({'response': "⚠️ No se encontraron soluciones para este defecto. ¿Necesitas ayuda con otro defecto? 🤔", 'show_yes_no_buttons': False})
            else:
                return JsonResponse({'response': "❌ No entendí tu pregunta. ¿Puedes ser más específico? 😅", 'show_yes_no_buttons': False})

        except Exception as e:
            return JsonResponse({'error': f"⚠️ Ocurrió un error inesperado: {str(e)}. Por favor, intenta de nuevo más tarde. 😅"}, status=500)

    return JsonResponse({'error': '❌ Método no permitido'}, status=405)


@login_required
def guardar_solucion(request):
    conversation_state = session_conversations(request)
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            defecto_nombre = data.get('defecto', '').strip()
            solucion_nombre = data.get('solucion', '').strip()
            current_user = request.user

            # Imprimir para depurar
            print(f"Guardando solución - Defecto: {defecto_nombre}, Solución: {solucion_nombre}")

            # Buscar el defecto en la base de datos
            defecto = Defectos.objects.filter(nombre_defecto__icontains=defecto_nombre).first()
            if not defecto:
                print(f"No se encontró el defecto: {defecto_nombre}")
                return JsonResponse({'success': False, 'error': 'Defecto no encontrado'})

            # Buscar la solución en la base de datos
            solucion = Soluciones.objects.filter(nombre_solucion=solucion_nombre).first()
            if not solucion:
                print(f"No se encontró la solución: {solucion_nombre}")
                return JsonResponse({'success': False, 'error': 'Solución no encontrada'})

            # Crear y guardar el registro
            nuevo_registro = RegistroSoluciones(
                id_defecto=defecto,
                id_solucion=solucion,
                fecha_solicitud=timezone.now(),
                efectivo='SI',
                comentarios=f"Solución seleccionada: {solucion_nombre}",
                usuario=current_user
            )
            nuevo_registro.save()

            # AQUÍ ESTÁ LA CORRECCIÓN: Limpiar el estado de conversación para este usuario
            user_id = str(current_user.id)
            if user_id in conversation_state:
                conversation_state[user_id] = {}

            print(f"✅ Registro guardado correctamente: {nuevo_registro}")
            return JsonResponse({'success': True})
        except Exception as e:
            print(f"Error al guardar la solución: {str(e)}")
            return JsonResponse({'success': False, 'error': str(e)})

    return JsonResponse({'success': False, 'error': 'Método no permitido'})


def chatbot_view(request):
    if request.method == 'POST':
        try:
            # Obtener id_defecto y id_solucion del request.POST
            id_defecto = request.POST.get('id_defecto')
            id_solucion = request.POST.get('id_solucion')

            # Verificar que ambos valores existen
            if not id_defecto or not id_solucion:
                return JsonResponse({
                    'error': 'Valores de defecto o solución faltantes',
                    'response': 'Por favor, asegúrate de seleccionar un defecto y una solución.'
                })

            # Al guardar la solución
            success, message = guardar_solucion(id_defecto, id_solucion, request.user)
            if not success:
                # Maneja el error adecuadamente
                return JsonResponse({
                    'error': message,
                    'response': 'Ocurrió un error al guardar la solución. Por favor, intenta de nuevo.'
                })

            # Si todo va bien, continúa con la respuesta exitosa
            return JsonResponse({
                'response': 'La solución se ha guardado correctamente.',
                'show_yes_no_buttons': False
            })

        except Exception as e:
            # Captura cualquier excepción
            return JsonResponse({
                'error': str(e),
                'response': 'Ocurrió un error inesperado. Por favor, intenta de nuevo más tarde.'
            })

@require_http_methods(["POST"])
@login_required
def guardar_solucion_endpoint(request):
    conversation_state = session_conversations(request)
    try:
        data = json.loads(request.body)
        defecto = data.get('defecto')
        solucion = data.get('solucion')

        # Obtener el usuario actual
        current_user = request.user

        # Buscar el defecto en la base de datos
        defecto_obj = Defectos.objects.filter(nombre_defecto__icontains=defecto).first()
        if not defecto_obj:
            return JsonResponse({'success': False, 'error': 'Defecto no encontrado'})

        # Buscar la solución en la base de datos
        solucion_obj = Soluciones.objects.filter(nombre_solucion=solucion).first()
        if not solucion_obj:
            return JsonResponse({'success': False, 'error': 'Solución no encontrada'})

        # 1. Guardar en RegistroSoluciones
        registro_solucion = RegistroSoluciones(
            id_defecto=defecto_obj,
            id_solucion=solucion_obj,
            fecha_solicitud=timezone.now(),
            efectivo='SI',
            comentarios=f"Solución '{solucion}' guardada manualmente por el usuario",
            usuario=current_user
        )
        registro_solucion.save()

        # 2. Guardar en RegistroConsultas
        registro_consulta = RegistroConsultas(
            usuario=current_user,
            defecto=defecto_obj,
            fecha_consulta=timezone.now(),
            texto_consulta=defecto
        )
        registro_consulta.save()

        # AQUÍ ESTÁ LA CORRECCIÓN: Limpiar el estado de conversación para este usuario
        user_id = str(current_user.id)
        if user_id in conversation_state:
            conversation_state[user_id] = {}

        return JsonResponse({'success': True, 'message': 'Solución guardada exitosamente'})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)})
