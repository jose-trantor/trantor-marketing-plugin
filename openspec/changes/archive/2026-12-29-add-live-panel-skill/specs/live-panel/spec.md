# Spec Delta

## Purpose

Skill que abre, construye y modifica desde la conversación el panel persistente del usuario en el servidor de Trantor (`live_dashboard` y `update_dashboard`), con componentes KPI, línea, barras y tabla sobre las tools de datos.

## ADDED Requirements

### Requirement: Elección entre panel vivo y dashboard de diagnóstico
La skill `panel-vivo` SHALL usarse cuando el usuario hable de "mi panel", pida ver su panel guardado o quiera añadir, cambiar o quitar un indicador o gráfico. Una petición genérica de dashboard o informe de marketing SHALL ir a `dashboard-marketing`.

#### Scenario: Añadir un indicador
- **WHEN** el usuario escribe "añade a mi panel el gasto diario de Meta"
- **THEN** se usa `panel-vivo`

#### Scenario: Dashboard genérico
- **WHEN** el usuario escribe "hazme un dashboard de marketing"
- **THEN** se usa `dashboard-marketing`, no `panel-vivo`

### Requirement: El panel se abre con la tool del servidor
Para mostrar el panel, la skill SHALL llamar a `live_dashboard`. MUST NOT construir un artifact, una página HTML ni gráficos propios, ni copiar al chat los datos de los componentes.

#### Scenario: Ver el panel
- **WHEN** el usuario pide "enséñame mi panel"
- **THEN** la skill llama a `live_dashboard` y responde en una o dos líneas con el título, el periodo y el número de componentes

### Requirement: Fuentes pendientes del panel
Si `live_dashboard` devuelve fuentes pendientes, la skill SHALL preguntar al usuario qué cuenta usar mostrando nombres, nunca ids, y SHALL añadirla con la operación `seed_source` de `update_dashboard`. Las fuentes con error SHALL resolverse con la reconexión del onboarding.

#### Scenario: Primer uso con varias propiedades de GA4
- **WHEN** `live_dashboard` devuelve GA4 pendiente con seis opciones
- **THEN** la skill pregunta por la web mostrando sus nombres y llama a `update_dashboard` con `{"op": "seed_source", "source": "ga4", "account_id": <id elegido>}`

### Requirement: Los cambios parten del estado actual del panel
Antes de modificar componentes existentes, la skill SHALL leer el panel con `live_dashboard` en la conversación si no lo ha leído ya, para usar ids reales, y SHALL enviar `base_version` con la versión leída. Si el servidor rechaza el cambio por versión, SHALL volver a leer el panel y reintentar una vez.

#### Scenario: Cambiar el tipo de un componente
- **WHEN** el usuario pide "pon las sesiones por canal en barras"
- **THEN** la skill identifica el componente por su título en el panel leído y envía `update_component` con su id, el nuevo tipo, la codificación completa y `base_version`

#### Scenario: El panel cambió entre medias
- **WHEN** `update_dashboard` rechaza la operación porque la versión ya no es la actual
- **THEN** la skill vuelve a leer el panel, rehace la operación sobre la versión nueva y la envía una vez más

### Requirement: Las consultas de los componentes usan el periodo del panel
Toda consulta de un componente SHALL usar `$from` y `$to` en lugar de fechas fijas (en `google_ads_search`, la condición `segments.date BETWEEN '$from' AND '$to'`). Si el usuario pide fechas concretas, la skill SHALL cambiar el periodo del panel con `set_filters` cuando haya uno equivalente, o explicar los periodos disponibles (7, 15, 30 o 90 días).

#### Scenario: Petición con fechas fijas
- **WHEN** el usuario pide "un gráfico de sesiones de octubre"
- **THEN** la skill explica que el panel usa periodos móviles (7, 15, 30 o 90 días) y propone el más cercano, sin enviar fechas fijas

### Requirement: Columnas comprobadas antes de añadir
Cuando no esté segura de las columnas que devuelve una consulta, la skill SHALL llamar antes a la tool de datos con los mismos argumentos y un periodo real, y SHALL codificar el componente con columnas presentes en esa respuesta. Si el servidor rechaza el componente y lista las columnas disponibles, SHALL corregirlo y reintentar una vez.

#### Scenario: Columna inexistente
- **WHEN** `update_dashboard` rechaza un componente porque la columna `cost` no está en la respuesta
- **THEN** la skill elige entre las columnas listadas (por ejemplo `spend`), corrige la codificación y reintenta una vez; si vuelve a fallar, explica el problema al usuario

### Requirement: Tipos de componente adecuados
La skill SHALL usar `kpi` solo con consultas que devuelvan una única fila (sin dimensión de fecha), `line` para series diarias, `bar` para comparar elementos y `table` para listas. `instagram_media` y `page_posts` solo SHALL usarse en tablas. El formato SHALL ser `currency` para dinero y `percent` para tasas expresadas como fracción.

#### Scenario: KPI de gasto
- **WHEN** el usuario pide "el gasto total de Meta como indicador"
- **THEN** la skill añade un `kpi` cuya consulta a `meta_insights` es de nivel cuenta y `time_increment: "all_days"`, con `format: "currency"`

#### Scenario: Publicaciones de Instagram
- **WHEN** el usuario pide "las publicaciones de Instagram en el panel"
- **THEN** la skill añade un componente `table` con `instagram_media`

### Requirement: Límites del panel
La skill SHALL agrupar los cambios en llamadas de 10 operaciones como máximo. Si el panel ya tiene 12 componentes, MUST NOT añadir más sin que el usuario elija antes cuál quitar.

#### Scenario: Panel lleno
- **WHEN** el panel tiene 12 componentes y el usuario pide uno nuevo
- **THEN** la skill pregunta qué componente quitar, mostrando sus títulos, antes de añadir el nuevo

### Requirement: Solo se quita lo que el usuario pide
La skill MUST NOT quitar ni reordenar componentes que el usuario no haya mencionado, salvo para cumplir una petición suya que lo requiera, y SHALL decir qué ha cambiado tras cada `update_dashboard`.

#### Scenario: Cambio confirmado
- **WHEN** `update_dashboard` aplica dos operaciones
- **THEN** la skill responde en una línea qué componentes se añadieron, cambiaron o quitaron y la versión nueva

### Requirement: Resumen en texto cuando el panel no se ve
Si el usuario dice que no ve el panel o pide un resumen, la skill SHALL ejecutar la consulta de cada componente con las fechas del periodo del panel y resumir los resultados en texto, en el formato común de las skills de análisis.

#### Scenario: El usuario no ve el panel
- **WHEN** tras abrir el panel el usuario responde "no veo nada"
- **THEN** la skill ejecuta las consultas de los componentes con las fechas resueltas del periodo y entrega un resumen en texto, sin crear un artifact
