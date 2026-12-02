---
name: FOLMEX
description: Sistema blanco y azul para consultar la matriz de soluciones de impresión.
colors:
  blue: "#1859cf"
  blue-deep: "#1244a2"
  blue-soft: "#edf4ff"
  ink: "#182b49"
  muted: "#586b85"
  paper: "#fff"
  canvas: "#f6f8fc"
  line: "#dce4ef"
  field-line: "#b9c9df"
  error: "#942b35"
  error-soft: "#fff2f3"
typography:
  display:
    fontFamily: "Manrope, 'Segoe UI', sans-serif"
    fontSize: "clamp(36px, 4.1vw, 56px)"
    fontWeight: 750
    lineHeight: 1.12
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Manrope, 'Segoe UI', sans-serif"
    fontSize: "clamp(26px, 2.5vw, 34px)"
    fontWeight: 750
    lineHeight: 1.22
    letterSpacing: "-0.035em"
  title:
    fontFamily: "Manrope, 'Segoe UI', sans-serif"
    fontSize: "15px"
    fontWeight: 750
    lineHeight: 1.22
  body:
    fontFamily: "Manrope, 'Segoe UI', sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Manrope, 'Segoe UI', sans-serif"
    fontSize: "12px"
    fontWeight: 650
    lineHeight: 1.6
rounded:
  badge: "6px"
  control: "8px"
  search: "9px"
  icon: "10px"
  node: "12px"
  surface: "14px"
  diagram: "16px"
spacing:
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "20px"
  xl: "24px"
  xxl: "28px"
  canvas: "32px"
  page: "36px"
components:
  button-primary:
    backgroundColor: "{colors.blue}"
    textColor: "{colors.paper}"
    rounded: "{rounded.control}"
    padding: "10px 16px"
  button-primary-hover:
    backgroundColor: "{colors.blue-deep}"
    textColor: "{colors.paper}"
  button-secondary:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    padding: "10px 16px"
  button-text:
    textColor: "{colors.blue}"
    padding: "8px"
  input-search:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.search}"
    padding: "0 13px"
  navigation-item:
    textColor: "{colors.muted}"
    rounded: "{rounded.control}"
    padding: "10px 13px"
  navigation-item-current:
    backgroundColor: "{colors.blue-soft}"
    textColor: "{colors.blue}"
  workspace-badge:
    textColor: "{colors.muted}"
    rounded: "{rounded.badge}"
    padding: "3px 8px"
  stats-card:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.surface}"
    padding: "24px"
  defect-row:
    textColor: "{colors.ink}"
    padding: "12px 2px"
  flow-node:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.node}"
    padding: "18px"
---

# Design System: FOLMEX

## Overview

**Creative North Star: "Ruta de solución"**

Esta metáfora describe el sistema observado: una superficie clara que conduce del defecto al registro mediante una secuencia visible. Blanco y azul son el compromiso de identidad confirmado. La referencia a n8n se expresa en nodos, conexiones y un lienzo punteado para el recorrido.

La expresión es precisa y contenida: texto oscuro, superficies blancas, bordes finos e iconos de trazo. La densidad facilita buscar un defecto y seguir una consulta. Los estados de progreso corresponden a acciones reales; el diagrama de portada se identifica como ilustrativo.

La fuente normativa de estos tokens es `static/css/folmex.css`; los estados se extraen de `static/js/diagnostico.js` y las plantillas de `folmex/templates/`. Esta captura se hizo desde código, sin comprobación visual mediante capturas de navegador.

**Key Characteristics:**

- Blanco y azul con neutros fríos.
- Nodos conectados como firma del recorrido.
- Listas legibles y controles de acción explícita.
- Bordes y contraste tonal para separar superficies.
- Estados expresados mediante texto, forma y atributos accesibles.

## Colors

Un solo acento azul organiza la acción; los neutros fríos mantienen la lectura y el espacio de trabajo.

### Primary

- **Azul de acción** (`blue`): botones principales, enlaces, iconos y foco de teclado. También distingue el nodo actual y los pasos completados.
- **Azul profundo** (`blue-deep`): respuesta al pasar el puntero por la acción principal.
- **Azul de contexto** (`blue-soft`): navegación activa, iconos en reposo, mensajes de usuario y selecciones de período.

### Neutral

- **Tinta azul** (`ink`): encabezados, contenido principal y controles.
- **Pizarra suave** (`muted`): ayuda, descripciones, etiquetas de contexto y navegación en reposo.
- **Blanco de superficie** (`paper`): navegación, paneles, campos y nodos.
- **Lienzo frío** (`canvas`): fondo de la aplicación y superficies secundarias.
- **Línea fría** (`line`): separadores y bordes estructurales.
- **Borde de campo** (`field-line`): contorno de campos y avisos que requieren mayor definición.

### Semantic States

- **Error** (`error`, `error-soft`): mensajes de solicitud fallida y validación. Son colores funcionales de estado, no acentos de marca adicionales.
- Las insignias de efectividad tienen variantes locales azul, roja y neutra. Las gráficas y el PDF conservan valores locales en su implementación; no deben confundirse con nuevos colores de identidad.

**The White and Blue Rule.** La identidad usa blanco y azul; los colores semánticos se reservan para explicar estados.

## Typography

**Display Font:** Manrope, con Segoe UI y sans-serif como alternativas.

**Body Font:** La misma familia, autoalojada como fuente variable (`200–800`) con `font-display: swap`. La licencia OFL acompaña el archivo en `static/fonts/`.

**Character:** Una sola familia articula el sistema. El peso y el tamaño distinguen instrucciones, acciones, contexto y datos; no se usa una familia decorativa o monoespaciada adicional.

### Hierarchy

- **Display:** Encabezado de portada; línea corta, hasta 12 caracteres de ancho aproximado (`12ch`) en escritorio. En móvil usa una regla específica de tamaño (`42px`) y ancho (`14ch`).
- **Headline:** Título de página del espacio de trabajo, con tamaño fluido y espaciado entre letras compacto.
- **Title:** Títulos menores, nodos y paneles. Los encabezados de sección tienen una variante (`20px`) y el catálogo una variante (`18px`).
- **Body:** Texto base con altura de línea amplia; los párrafos tienen un límite general (`70ch`). La conversación usa una variante (`13px`, `1.85`) para respuestas extensas.
- **Label:** Acciones, campos y navegación secundaria. El contexto y las notas usan variantes (`11px`); no sustituir el contenido principal por ese tamaño.
- **Datos:** Tablas y contadores usan números tabulares para mantener alineaciones.

## Layout

En escritorio, el espacio de trabajo es una cuadrícula con navegación lateral fija en la columna izquierda (`216px`) y contenido flexible. La barra superior mide (`72px`); el contenido está centrado, con ancho máximo (`1500px`) y margen interior (`36px`). La portada tiene un contenedor propio (`1280px`), dos columnas y un título breve junto al diagrama ilustrativo.

El diagnóstico prioriza una columna conversacional y sitúa los tres nodos del recorrido a la derecha, en un panel adherente (`224px`). El resumen contextual queda encima de los mensajes. El catálogo desplegable usa dos columnas, con el último grupo extendido y sus filas repartidas entre ambas. Estadísticas dispone dos gráficas en paralelo y después paneles de ancho completo; las tablas permiten desplazamiento horizontal.

Los tamaños de separación del frontmatter son valores observados, no una escala que obligue a redondear cada medida. Los lienzos de flujo usan puntos regulares; la aplicación emplea una retícula (`16px`) y la portada una variante (`18px`).

### Responsive behavior

- Hasta (`1100px`): navegación lateral más estrecha (`180px`), márgenes de contenido reducidos, panel de recorrido (`198px`) y catálogo de una columna.
- Hasta (`760px`): navegación superior horizontal y estadísticas apiladas. El contenido usa margen interior (`24px 20px`). El recorrido pasa debajo de la conversación y sus tres nodos conectados se disponen horizontalmente; el resumen contextual permanece antes de los mensajes.
- Desde (`1600px`): se amplían separaciones del catálogo y del lienzo; las filas ganan altura.
- Impresión: se ocultan navegación y herramientas; los paneles estadísticos se apilan y evitan cortes internos cuando es posible.

## Elevation & Depth

El sistema es principalmente plano: superficies blancas sobre el lienzo frío, bordes de un píxel y fondos azules suaves. La bienvenida y el compositor incorporan sombras tenues como excepciones locales. Los diagramas añaden una retícula punteada y conexiones finas que explican estructura.

**The Border First Rule.** Separar las superficies con borde y tono antes de añadir elevación; reservar las sombras tenues para los campos conversacionales que ya las usan.

## Shapes

Los controles tienen esquinas moderadas; nodos y paneles tienen radios algo mayores. Las insignias son rectángulos pequeños, no píldoras extensas. Los puertos de conexión y el punto de la etiqueta FOLMEX son círculos funcionales.

Los iconos son SVG de trazo, generalmente (`20px`), con grosor (`1.7`), extremos y uniones redondeados. Los iconos decorativos se ocultan de la lectura asistida; las acciones sin texto visible conservan una etiqueta accesible.

## Components

### Buttons

Acciones concretas, con etiquetas en español y peso medio alto (`650`). La altura mínima general es (`44px`); la variante pequeña usa (`40px`). El primario usa azul y texto blanco; el secundario tiene fondo blanco y borde fino; el botón de texto usa azul y subrayado al pasar el puntero.

El foco visible usa contorno azul (`3px`) y separación (`4px`). El estado deshabilitado reduce opacidad (`.55`) y muestra espera. Las solicitudes bloquean las acciones relacionadas mientras están ocupadas.

### Inputs / Fields

Campos blancos con borde definido y etiquetas visibles o nombres accesibles. La búsqueda integra icono y campo sin borde interior; su contenedor recibe un contorno de foco (`2px`) con separación (`2px`). Los campos de autenticación tienen altura mínima (`48px`); el área de respuesta permite crecer verticalmente.

La bienvenida «¿Qué revisamos hoy?» presenta un buscador amplio con botón de envío y activación mediante Enter. Tres sugerencias permiten comenzar con falta de adherencia, burbujas o variación de tonos. El catálogo completo vive en un desplegable nativo (`details`): escribir una búsqueda lo abre, actualiza el contador y oculta grupos vacíos. Botón y Enter inician una coincidencia exacta o el único resultado; con varias opciones abren el catálogo para elegir. Sin coincidencias se ofrece mostrar todos los defectos.

### Navigation

La navegación combina icono de trazo y nombre. El elemento actual usa fondo azul suave, texto azul y `aria-current="page"`; el hover cambia fondo y color. En móvil se dispone horizontalmente y puede desplazarse. La marca y la etiqueta FOLMEX se conservan en el conjunto de la aplicación.

### Chips / Badges

La etiqueta FOLMEX tiene borde fino, un punto azul y texto secundario. Las insignias de efectividad comunican el resultado con texto y fondo semántico; no son filtros. El selector de período es un grupo de botones con estado `aria-pressed`.

### Cards / Containers

Los paneles estadísticos usan blanco, borde fino y radio de superficie. La conversación tiene fondo transparente, encabezado blanco delimitado y compositor independiente de esquinas suaves; el resumen contextual no necesita otra tarjeta. En estadísticas, la variante móvil reduce el margen interior (`18px`).

### Defect Rows

Filas de lista con icono, nombre del defecto y flecha. Su borde inferior establece ritmo sin encapsular cada elemento en una tarjeta. El hover añade fondo azul suave y un desplazamiento leve del contenido mediante padding. Las etiquetas largas admiten varias líneas.

### Diagnostic Flow

Tres nodos conectados representan «Identificar», «Resolver» y «Registrar». El nodo actual lleva borde azul y `aria-current="step"`; los iconos de pasos completos tienen fondo azul y trazo blanco.

El progreso cambia al elegir defecto, revisar la matriz y seleccionar solución. «Pendiente de guardar» precede a la confirmación del servidor; solo después del guardado satisfactorio se muestra «Resultado guardado» y se completan los nodos. El diagrama público es un ejemplo etiquetado, no progreso de una sesión.

### Conversation and Feedback

Los mensajes identifican a quien habla con «Tú» o «FOLMEX». Los del usuario se alinean a la derecha sobre azul suave; las respuestas de la matriz quedan sobre el lienzo de conversación. Las opciones de solución son botones multilínea. El registro anuncia nuevas respuestas mediante `aria-live="polite"`; los errores llevan mensajes explícitos y los avisos de página usan `role="alert"`.

El compositor real aparece después de elegir un defecto, bajo «Continúa la conversación». Envía las respuestas mediante botón o Enter; Shift+Enter permite otra línea. Se deshabilita durante la solicitud y tras seleccionar la solución, cuando corresponde guardar el resultado. La presentación de chat conserva la consulta guiada de la matriz y no implica IA generativa; mantiene el logo existente, blanco y azul y el recorrido de nodos.

El indicador de consulta gira (`1.5s`, lineal) solo mientras la solicitud está pendiente. `prefers-reduced-motion` elimina el giro y el desplazamiento suave. No hay animaciones de entrada ni transiciones de hover declaradas en los componentes actuales.

## Do's and Don'ts

### Do:

- **Do** conservar la identidad blanca y azul y el uso funcional del azul para acciones y progreso.
- **Do** vincular cada cambio de progreso a un estado real y mostrar el texto de confirmación del guardado.
- **Do** reutilizar Manrope, iconos SVG de trazo, bordes finos y las variantes documentadas.
- **Do** mantener nombres accesibles, foco visible, mensajes de error y estados vacíos en las nuevas pantallas.
- **Do** conservar listas para el catálogo y tablas para el detalle de registros.

### Don't:

- **Don't** sustituir la identidad blanca y azul por la paleta de la referencia n8n.
- **Don't** presentar la selección de solución como un guardado completado.
- **Don't** añadir sombras o animaciones decorativas como requisito de los componentes existentes.
- **Don't** describir la consulta de la matriz como generación por IA ni añadir métricas o prueba social sin evidencia.
- **Don't** afirmar validación visual, cumplimiento normativo o pruebas de producción a partir de esta extracción de código.

La entrada al chat incorpora un único gesto orbital de 850 ms alrededor del símbolo del asistente. No bloquea controles ni oculta el contenido. Se omite con movimiento reducido y finaliza a los 900 ms; el resto del espacio permanece quieto. El puerto del nodo activo se rellena de azul para reforzar su estado. El acceso con cuenta se conserva.
