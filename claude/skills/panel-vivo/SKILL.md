---
name: panel-vivo
description: Abre y modifica el panel guardado del usuario en Trantor (su panel personal, que se construye desde el chat) con las tools live_dashboard y update_dashboard. Úsala cuando el usuario hable de "mi panel", pida ver su panel guardado o quiera añadir, cambiar, quitar o reordenar un indicador, gráfico o tabla, o cambiar el periodo o el título de su panel. Para un dashboard o informe de marketing genérico usa dashboard-marketing. No construyas un artifact ni una página propia para esto.
---

# Panel vivo

El panel vivo es un panel **persistente y único por usuario** que guarda el servidor de Trantor. Se abre con `live_dashboard` y se cambia con `update_dashboard`: cada componente (KPI, línea, barras o tabla) es una consulta a una tool de datos que el panel ejecuta con su periodo. Tu trabajo es traducir lo que pide el usuario a operaciones válidas, sin estropear lo que ya tiene.

## Panel vivo o dashboard de marketing

- **Esta skill:** "mi panel", "enséñame mi panel", "añade a mi panel…", "pon el gasto diario de Meta", "quita el gráfico de alcance", "cambia las sesiones a barras", "ponlo en 30 días".
- **dashboard-marketing:** "hazme un dashboard de marketing", "un informe de mis redes", "un cuadro de mando de mis anuncios". Es el diagnóstico fijo de 8 pestañas, no el panel guardado.
- Si no está claro, pregunta en una línea si quiere su panel guardado (que puede ir cambiando) o el dashboard completo de diagnóstico.

## Lo que no debes hacer

- **No construyas un artifact, una página HTML ni gráficos propios**, aunque otras skills de artifacts, dashboards o gráficos parezcan encajar. El panel es el de `live_dashboard`.
- **No copies al chat los datos de los componentes.** El usuario ya los ve en el panel.
- No quites ni reordenes componentes que el usuario no haya mencionado, salvo que su petición lo requiera (y entonces dilo).
- No envíes fechas fijas en una consulta: el servidor las rechaza.

## 1. Conexión

Si es la primera vez en la conversación que se usa Trantor, sigue la skill **onboarding** solo en su parte de conexión (pasos 1 a 3). No hagas la selección de cuentas del onboarding: el panel resuelve las suyas en el paso 3.

## 2. Abrir el panel

Llama a `live_dashboard` (sin argumentos). La primera vez crea el panel con componentes por defecto para cada fuente con una sola cuenta. La respuesta trae:

- `dashboard`: título, `version`, `filters` (periodo y comparación) y `components` con su `id`, tipo, título y consulta. Nunca trae filas de datos.
- `dates`: las fechas resueltas del periodo (`from`, `to`) y del anterior (`prev_from`, `prev_to`).
- `sources`: el estado de cada fuente (lista, pendiente o sin conectar).

Si el usuario solo quería verlo y no queda nada pendiente, responde en **una o dos líneas**: título, periodo con fechas y número de componentes. Por ejemplo:

> Aquí tienes tu panel **Mi Marca** (últimos 15 días, del 14 al 28 de diciembre) con 6 componentes. Dime qué quieres añadir o cambiar; si no ves el panel, te lo resumo en texto.

## 3. Fuentes pendientes y sin conectar

**Pendientes** (el usuario tiene varias cuentas de ese tipo): pregunta con la herramienta de preguntas de opciones (AskUserQuestion), todas en una sola llamada (hasta 4 preguntas):

- Muestra **nombres, nunca identificadores**: la cuenta publicitaria, el `@usuario` de Instagram, la página, la web.
- Una sola cuenta por fuente. `header` de 12 caracteres como mucho: "Anuncios", "Página FB", "Instagram", "Web". Pregunta "¿Qué cuenta publicitaria ponemos en tu panel?", "¿Qué Instagram?", "¿Qué página de Facebook?", "¿Qué web?".
- Ordena primero la opción más parecida al título del panel y márcala "(Recomendada)".
- Si hay más de 4 opciones de un tipo, repártelas en varias preguntas ("Web (1/2)", "Web (2/2)").
- Si la herramienta de preguntas no está disponible, pregunta en texto con una lista numerada y pide que responda con los números.

Después añade cada fuente elegida con `seed_source`, todas en la misma llamada:

```json
{"operations": [{"op": "seed_source", "source": "ga4", "account_id": "<id elegido>"}], "base_version": <versión leída>}
```

`source` es `meta_ads`, `ga4`, `instagram` o `facebook`. Si el usuario no elige nada para una fuente, no la añadas y di en una línea que queda fuera del panel.

**Sin conectar o con error:** no bloquean el panel. Por cada una, di en una línea qué pasa y da el enlace de reconexión siguiendo el apartado "Reconexión de fuentes" del **onboarding**. Si el error es de acceso a Trantor (cuenta no activa, plan sin MCP o sin créditos), sigue "Errores de acceso a Trantor" del onboarding.

## 4. Cambiar el panel

### Parte del panel actual

- Antes de cambiar, quitar o reordenar componentes, necesitas el panel leído en esta conversación (de `live_dashboard` o de la respuesta del último `update_dashboard`). Si no lo tienes, llama a `live_dashboard`.
- Identifica los componentes por su **título** y usa su `id` real. Si el usuario nombra uno que no existe o hay varios parecidos, pregunta cuál, mostrando los títulos.
- Envía siempre `base_version` con la versión que leíste. Si el servidor responde que el panel ha cambiado ("The dashboard changed: it is now at version N"), vuelve a llamar a `live_dashboard`, rehaz las operaciones sobre la versión nueva y envíalas **una vez más**. Si vuelve a fallar, explica al usuario que el panel está cambiando a la vez desde otro sitio.

### Operaciones

| Petición | Operación |
| --- | --- |
| Añadir un indicador, gráfico o tabla | `{"op": "add_component", "component": {...}, "position": 0}` (`position` opcional, desde 0; sin ella va al final) |
| Cambiar tipo, título, consulta o formato | `{"op": "update_component", "id": "...", "type"?, "title"?, "query"?, "encoding"?}`. Si cambias el tipo o la codificación, envía la **codificación completa** del tipo resultante |
| Quitar | `{"op": "remove_component", "id": "..."}` |
| Reordenar | `{"op": "reorder", "ids": [todos los ids actuales en el nuevo orden]}` |
| Periodo o comparación | `{"op": "set_filters", "period": "last_7d" \| "last_15d" \| "last_30d" \| "last_90d", "compare": "none" \| "previous_period"}` |
| Título | `{"op": "set_title", "title": "..."}` (hasta 80 caracteres) |

Agrupa todos los cambios de una petición en **una sola llamada** (hasta 10 operaciones; si hay más, en varias llamadas de 10). Las operaciones se aplican en orden y de forma atómica: si una falla, no se guarda ninguna.

### Componentes

Un componente es:

```json
{"id": "a-z0-9_ (hasta 40)", "type": "kpi" | "line" | "bar" | "table", "title": "...",
 "query": {"tool": "...", "args": {...}}, "encoding": {...}}
```

Empieza por las recetas de [references/recetas.md](references/recetas.md): tienen consultas por fuente y tipo con las columnas que devuelven. Usa los ids de cuenta que ya usan los componentes del panel; si el panel no tiene esa fuente, sigue el onboarding con el scope de esa fuente para elegir la cuenta.

**Tipo según lo que se pide:**

- `kpi`: un número. `{"value": columna, "format"?}`. Muestra solo la primera fila: la consulta debe devolver **una fila** (sin dimensión de fecha; en Meta, `level: "account"` y `time_increment: "all_days"`). Con la comparación activada enseña la variación frente al periodo anterior.
- `line`: series diarias. `{"x": columna de fecha, "y": [1 a 4 columnas], "format"?}`.
- `bar`: comparar elementos (campañas, canales, países). Misma codificación que `line`.
- `table`: listas. `{"columns"?: [hasta 12 columnas], "format"?}`. `instagram_media` y `page_posts` **solo** van en tablas.

**Formato:** `currency` para dinero (en la moneda del panel), `percent` para tasas que llegan como fracción (0,25 = 25 %) y `number` para el resto. En una tabla el formato se aplica a todas las columnas numéricas: si mezcla dinero y recuentos, usa `number`.

**Tools permitidas:** `meta_insights`, `ga4_report`, `search_console_query`, `google_ads_search`, `instagram_insights`, `page_insights`, `instagram_media` y `page_posts`, con los mismos argumentos que al llamarlas directamente (sin `user_id`).

### Periodo del panel

- Toda consulta usa `"date_from": "$from"` y `"date_to": "$to"`. En `google_ads_search`, la condición `"segments.date BETWEEN '$from' AND '$to'"`.
- El periodo es uno para todo el panel: 7, 15, 30 o 90 días hasta hoy. "Esta semana" → `last_7d`, "dos semanas" → `last_15d`, "este mes" o "el último mes" → `last_30d`, "el trimestre" → `last_90d`.
- Si el usuario pide fechas concretas ("las sesiones de octubre"), no las envíes: explica en una línea que el panel usa periodos móviles de 7, 15, 30 o 90 días, propón el más cercano y ofrece un análisis en texto de esas fechas con la skill del área.

### Columnas

- Si la consulta está en las recetas, usa sus columnas sin más.
- Si no lo está y no estás seguro de qué columnas devuelve, llama antes a la tool de datos con los mismos argumentos y las fechas de `dates.from` y `dates.to`, y codifica con columnas que salgan en esa respuesta.
- Si `update_dashboard` rechaza el componente porque una columna no está en la respuesta, el error lista las disponibles: elige la equivalente (por ejemplo `spend` en lugar de `cost`), corrige y reintenta **una vez**. Si vuelve a fallar, explica el problema al usuario en una línea.

### Límites

- Como mucho **12 componentes**. Si el panel ya tiene 12 y el usuario pide uno nuevo, pregunta qué componente quitar mostrando sus títulos (con la herramienta de preguntas de opciones si cabe; si no, en texto con lista numerada) antes de añadirlo. Luego envía `remove_component` y `add_component` en la misma llamada.
- Como mucho **10 operaciones** por llamada.

## 5. Confirmar el cambio

La respuesta de `update_dashboard` trae el panel nuevo. Responde en **una línea** qué componentes se añadieron, cambiaron o quitaron, y la versión nueva. Por ejemplo:

> Hecho: añadido **Inversión diaria en Meta Ads** y quitado **Alcance de Instagram** (versión 7).

Nada más: ni cifras ni tablas.

## 6. Resumen en texto si el panel no se ve

Si el usuario dice que no ve el panel ("no veo nada", "no me sale") o pide un resumen, entrégalo en texto, sin crear un artifact:

1. Si no tienes el panel leído, llama a `live_dashboard`. Sin interfaz, su texto ya da la llamada exacta de cada componente con las fechas resueltas.
2. Si el panel tiene más de 6 componentes, avisa antes en una línea de cuántas consultas harás y pregunta si lo quiere completo o solo algunos.
3. Ejecuta la consulta de cada componente con la tool de datos, sustituyendo `$from` y `$to` por `dates.from` y `dates.to`. Si la comparación está activada, repite las de los KPI con `dates.prev_from` y `dates.prev_to`. Reúne en una sola llamada los componentes que consultan la misma tool, cuenta y fechas.
4. Responde con el formato de las skills de análisis: una línea con el título del panel y las fechas del periodo; después de 4 a 7 puntos, cada uno con una conclusión en negrita, el dato que la respalda (con el periodo anterior si hay comparación) y qué hacer. Lee los datos con las reglas de la skill del área (por ejemplo, no sumar el alcance de varios días).

## Ahorro de consultas

Cada `update_dashboard` que añade o cambia una consulta la ejecuta en el servidor, y cada llamada puede gastar un crédito del usuario:

- Una llamada por petición, con todas sus operaciones.
- Solo haz la llamada previa de comprobación de columnas cuando la consulta no esté en las recetas.
- Para ver el panel otra vez en la misma conversación, usa la respuesta del último `update_dashboard` en lugar de volver a llamar a `live_dashboard`.

## Si algo falla

- **Error de conexión de una fuente** en un componente: sigue "Reconexión de fuentes" del onboarding.
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue "Errores de acceso a Trantor" del onboarding. Como `update_dashboard` es atómico, el panel no queda a medias.
- **Panel lleno, fuente ya añadida o cuenta no disponible** en `seed_source`: el error lo dice; explícalo en una línea y propón la salida (quitar componentes, elegir otra cuenta).
