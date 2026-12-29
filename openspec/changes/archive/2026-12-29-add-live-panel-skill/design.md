# Design

## Context

Ver proposal.md (Why). Comportamiento del servidor revisado en `skull-api/backend/mcp/tools/live_dashboard.py` y en la descripción de `update_dashboard`:
- Un solo panel por usuario (`dashboard_id: "default"`), versionado. `live_dashboard` lo crea la primera vez, con componentes por defecto para cada fuente que tenga una sola cuenta.
- La respuesta trae el documento (título, versión, filtros, componentes con su consulta; nunca filas de datos), las fechas resueltas y el estado de cada fuente. Como en `marketing_dashboard`, es la misma con y sin interfaz.
- `update_dashboard`: de 1 a 10 operaciones atómicas, máximo 12 componentes, consultas con `$from`/`$to`. Al añadir o cambiar una consulta la ejecuta una vez y, si falla o falta una columna, el error lista las columnas disponibles.
- `live_dashboard_data` y `live_dashboard_version` solo están disponibles para la interfaz, no para el modelo.

## Goals / Non-Goals

**Goals:**
- Que las peticiones en lenguaje natural acaben en operaciones válidas al primer o segundo intento.
- Que la skill no destruya trabajo del usuario: ni pisa cambios hechos desde la interfaz ni quita componentes que no se le han pedido.

**Non-Goals:**
- Catálogo cerrado de componentes predefinidos: la skill compone consultas sobre las tools de datos.

## Decisions

### D1. Recetas de consulta en `references/`, no en el cuerpo de la skill
La skill lleva un `references/recetas.md` con consultas probadas por fuente y tipo (KPI de gasto, serie diaria de sesiones, tabla de campañas…), con sus columnas de respuesta. Así la mayoría de peticiones no necesitan la llamada previa de comprobación de columnas.
*Alternativa*: describir solo las reglas y comprobar siempre las columnas (descartado: dobla las llamadas y la latencia). Con el control de facturación de `skull-api` (commit `1b130f0`), cada llamada puede consumir un crédito del usuario, así que las recetas también ahorran dinero.

### D5. Coste en créditos de cada cambio
Cada `update_dashboard` que añade o cambia una consulta la ejecuta una vez en el servidor, y la interfaz vuelve a cargar los datos. La skill agrupa los cambios de una petición en una sola llamada de hasta 10 operaciones, en vez de una llamada por componente. Solo hace la llamada previa de comprobación de columnas cuando la consulta no está en las recetas.

### D2. Siempre `base_version` al modificar
El usuario puede cambiar el panel desde la interfaz mientras habla con Claude. Enviar `base_version` evita pisar esos cambios; si hay conflicto, se relee y se reintenta una vez.

### D3. El resumen en texto se hace con las tools de datos
`live_dashboard_data` no está disponible para el modelo. La skill ejecuta la consulta de cada componente con las fechas resueltas que devuelve `live_dashboard` (`dates.from`/`dates.to`, y `prev_*` si hay comparación).

### D4. Fronteras con `dashboard-marketing`
"Dashboard" o "informe" genéricos van al diagnóstico de 8 pestañas; "mi panel" o cualquier petición de añadir, cambiar o quitar un indicador van al panel vivo. Las dos descripciones de skill lo dicen explícitamente para que no compitan.

## Risks / Trade-offs

- [Las recetas se desfasan si cambian las tools de datos] → Las recetas usan solo tools del contrato (`dev/mcp-tools.txt`); revisar `references/recetas.md` en el mismo PR que cambie una tool.
- [El usuario espera fechas fijas y el panel solo tiene periodos móviles] → La skill lo explica y propone el periodo más cercano; para fechas fijas, ofrece un análisis en texto.
- [Las dos skills de dashboard se confunden al elegir] → Pruebas manuales con peticiones ambiguas en las tareas.
- [A 23 de diciembre de 2026 el panel vivo solo existe en la rama local `feature/chatgpt_app` de `skull-api`] → No se pueden probar las recetas (tarea 2.1) hasta tener un entorno con el servidor 3.0.0.
- [Errores de acceso (sin créditos, plan sin MCP) a mitad de una serie de cambios] → Como `update_dashboard` es atómico, no queda el panel a medias; la skill delega la explicación en el onboarding (requisito "Errores de acceso a Trantor" de `adopt-server-dashboards`).
