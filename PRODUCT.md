# Product: FOLMEX

<!-- impeccable:product-schema 1 -->

## Platform

web

## Product Purpose

FOLMEX es una aplicación de una matriz de soluciones para defectos de impresión. Permite identificar un defecto, revisar las opciones de la matriz, seleccionar una solución y guardar el resultado para su consulta en estadísticas.

El proyecto se prepara para desplegarse en Railway, con conexión por variables de entorno.

## Operating Context

La aplicación existente usa Django, MySQL, plantillas HTML y JavaScript. Incluye portada pública, creación de cuenta e inicio de sesión; el espacio de trabajo reúne diagnóstico y estadísticas.

El diagnóstico comienza en un catálogo buscable de 21 defectos, agrupados en «Impresión y superficie», «Tinta y color» y «Registro y material». La consulta recorre los niveles A–E de la matriz mediante respuestas y opciones disponibles. Elegir una solución precede al guardado explícito del resultado.

## Capabilities and Constraints

- Catálogo de defectos y búsqueda que ignora diferencias de mayúsculas y acentos.
- Consulta guiada de una matriz existente, con opciones y respuestas de seguimiento.
- Selección de solución y acción «Guardar resultado»; seleccionar por sí solo no guarda.
- Reinicio de consulta, ayuda, estados de carga, mensajes de error y reintento de consulta.
- Estadísticas por período semanal, mensual y anual; gráficas, tabla de registros y exportación PDF en el código existente.
- La integración OpenAI no está conectada al recorrido actual. «Asistente de soluciones» designa la consulta guiada de la matriz; no implica generación por IA.

No se han confirmado una audiencia profesional concreta, un entorno de despliegue de producción ni requisitos normativos específicos. No convertir esas decisiones pendientes en promesas de producto.

## Brand Commitments

Conservar el nombre FOLMEX y la identidad blanca y azul solicitada por el usuario. La referencia a n8n orienta la representación del recorrido mediante nodos y conexiones, dentro de esa identidad.

La atribución existente es Hine Digital. La interfaz y sus mensajes están en español.

## Evidence on Hand

La implementación de referencia está en ``: `folmex/templates/` contiene las pantallas actuales; `static/css/folmex.css` define el sistema visual y `static/js/diagnostico.js` controla el recorrido. La fuente Manrope está autoalojada en `static/fonts/Manrope.ttf`, acompañada por `OFL.txt`.

Esta documentación registra el código final observado. No incorpora afirmaciones sobre clientes, testimonios, rendimiento industrial, cumplimiento normativo ni eficacia clínica o técnica de las soluciones.

## Product Principles

- Representar el progreso y el guardado conforme al estado real de la consulta.
- Mantener los defectos y las soluciones de la matriz como contenido del recorrido.
- Pedir una acción explícita para guardar el resultado elegido.
- Hacer reconocible el carácter de aplicación en las superficies públicas y de trabajo.
