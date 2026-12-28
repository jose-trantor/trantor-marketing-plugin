# Proposal

## Why

El servidor MCP de Trantor 3.0.0 trae su propio dashboard de marketing (`marketing_dashboard`, un MCP App con las 8 pestañas que hoy genera el plugin a partir de los datasets de nuestro template). Mantener en el plugin el template, los scripts de build, el manifest y el orchestrator duplica en local lo que ya hace el servidor. Escritorio y web de Claude, y ChatGPT, muestran MCP Apps (probado a mano), así que el plugin puede delegar el dashboard en el servidor y centrarse en lo que el servidor no hace: guiar, elegir cuentas e interpretar.

## What Changes

- Nueva skill `dashboard-marketing`: abre el dashboard llamando a `marketing_dashboard`, resuelve las fuentes pendientes preguntando con nombres, avisa de las fuentes sin conectar y escribe las lecturas que pide el panel. No construye artifacts, HTML ni gráficos propios.
- Alternativa sin interfaz **en texto**: si el usuario no ve el panel o pide un resumen, la skill entrega un informe en texto usando las skills de análisis.
- **BREAKING** Los skills de área (`meta-rendimiento`, `meta-awareness`, `meta-creatividades`, `instagram`, `facebook`, `ga4`) dejan de instalar pestañas y datasets. Pasan a ser **skills de análisis**: consultan las tools de datos e interpretan los resultados en texto.
- **BREAKING** Se eliminan de los dos paquetes (Claude y ChatGPT): `dashboard-marketing/assets/` (template), `dashboard-marketing/scripts/` (build), `references/lecturas.md`, y las skills `orchestrator` y `resumen`. Las reglas de `references/interpretacion.md` se reparten entre las skills de análisis.
- El onboarding se queda con la conexión, la reconexión (`connect_source`) y la selección por área para las skills de análisis. El dashboard resuelve sus propias cuentas pendientes.
- La lista de tools de [dev/mcp-tools.txt](../../../dev/mcp-tools.txt) se actualiza: entran `marketing_dashboard` y `connect_source`.

Fuera de alcance:
- El panel vivo (`live_dashboard` / `update_dashboard`): change `add-live-panel-skill`.
- Skills de Google Ads y Search Console: change `add-google-ads-search-console-analysis`.
- Que el servidor indique si el cliente muestra la interfaz (petición a `skull-api`, ver design.md).
- Unificar las fuentes de `claude/skills` y `chatgpt/skills`.

## Capabilities

### New Capabilities
- `marketing-dashboard`: abrir el dashboard de marketing del servidor desde una conversación, resolver cuentas y fuentes, escribir lecturas y ofrecer el informe en texto cuando el panel no se ve.

### Modified Capabilities
- `area-skills`: de instalar pestañas y datasets a analizar e interpretar cada área en texto.
- `onboarding`: la selección parcial por área la piden las skills de análisis; añade reconexión con `connect_source` y deja la selección del dashboard al propio dashboard.
- `orchestrator-skill`: se retiran todos sus requisitos.
- `resumen-skill`: se retiran todos sus requisitos.
- `manifest`: se retiran todos sus requisitos.
- `modular-build`: se retiran todos sus requisitos.
- `platform-packaging`: desaparece el escenario de skills que usan los scripts compartidos de `dashboard-marketing`.

## Impact

- `claude/skills/` y `chatgpt/skills/`: se reescriben `dashboard-marketing` (nuevo `SKILL.md`), los 6 skills de área y `onboarding`. Se borran `orchestrator`, `resumen` y el template, los scripts y las referencias del dashboard.
- `dev/mcp-tools.txt`: nuevas tools requeridas.
- Despliegue: depende de que el servidor 3.0.0 (con `marketing_dashboard`) esté en staging antes de fusionar a `staging`, y en producción antes de fusionar a `main`. `make mcp-contract` lo comprueba.
- Dashboards ya creados por usuarios con el artifact del plugin: siguen funcionando mientras las tools de datos no cambien, pero el plugin deja de crearlos y actualizarlos.
- README de cada plataforma: se actualiza la descripción de las skills.
