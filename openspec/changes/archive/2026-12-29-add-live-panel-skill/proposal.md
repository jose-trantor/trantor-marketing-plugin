# Proposal

## Why

El servidor MCP de Trantor 3.0.0 trae un **panel vivo**: un dashboard persistente por usuario que se construye y se cambia desde el chat (`live_dashboard`, `update_dashboard`) y se muestra como MCP App. Es lo que intentaba el flujo incremental del antiguo orchestrator, pero guardado en el servidor y con componentes libres. Sin una skill, Claude no sabe cuándo usarlo ni cómo traducir "añade el CPA por campaña" a operaciones válidas, y el servidor rechaza las consultas mal formadas (fechas fijas, columnas que no existen).

## What Changes

- Nueva skill `panel-vivo` (en los paquetes de Claude y ChatGPT):
  - Abre el panel con `live_dashboard` y, la primera vez, completa las fuentes pendientes con `seed_source` preguntando con nombres.
  - Traduce peticiones en lenguaje natural a operaciones de `update_dashboard` (añadir, cambiar, quitar, reordenar componentes, periodo, comparación y título).
  - Respeta las reglas del servidor: fechas con `$from`/`$to`, KPI de una sola fila, máximo 12 componentes y 10 operaciones por llamada, comprobación de columnas antes de añadir.
  - Sin interfaz, resume el panel en texto ejecutando las consultas de cada componente.
- Reglas para elegir entre el dashboard de diagnóstico (`dashboard-marketing`) y el panel vivo.
- `dev/mcp-tools.txt`: entran `live_dashboard` y `update_dashboard`.

Fuera de alcance:
- Plantillas de panel por sector o por objetivo.
- Varios paneles por usuario (el servidor solo guarda uno).

## Capabilities

### New Capabilities
- `live-panel`: abrir, construir y modificar desde la conversación el panel persistente del usuario en el servidor de Trantor.

### Modified Capabilities

## Impact

- `claude/skills/panel-vivo/` y `chatgpt/skills/panel-vivo/` (nuevas).
- `dev/mcp-tools.txt`.
- README de cada plataforma.
- Depende de `adopt-server-dashboards` (onboarding con `connect_source`, skills de análisis y desaparición del template) y del servidor 3.0.0 en cada entorno antes de fusionar.
