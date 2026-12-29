# Proposal

## Why

El servidor MCP de Trantor 3.0.0 conecta Google Ads (`google_ads_*`, consultas GAQL) y Google Search Console (`search_console_*`), pero el plugin no tiene skills para ellas. Son dos fuentes con trampas propias (importes en micros, campos GAQL que no se pueden adivinar, retraso de 2-3 días y búsquedas anonimizadas en Search Console) que conviene fijar en skills para que el análisis sea fiable.

## What Changes

- Nueva skill de análisis `google-ads`: campañas, grupos de anuncios, palabras clave y términos de búsqueda, siguiendo el flujo del servidor (clientes → recursos → descripción del recurso → consulta).
- Nueva skill de análisis `search-console`: consultas, páginas, países y dispositivos de la búsqueda orgánica.
- El onboarding admite los scopes `google_ads` y `search_console` y su reconexión con `connect_source`.
- `dev/mcp-tools.txt`: entran `google_ads_list_customers` (ya estaba), `google_ads_list_resources`, `google_ads_describe_resource`, `google_ads_search`, `search_console_list_sites` y `search_console_query`.

Fuera de alcance:
- Añadir Google Ads o Search Console al dashboard de diagnóstico (depende del servidor). En el panel vivo ya se pueden usar como componentes (`add-live-panel-skill`).
- Una skill de comparación entre canales: el servidor ya ofrece el prompt `compare-channels`.

## Capabilities

### New Capabilities

### Modified Capabilities
- `area-skills`: dos skills de análisis nuevas, `google-ads` y `search-console`.
- `onboarding`: scopes y reconexión de Google Ads y Search Console.

## Impact

- `claude/skills/google-ads/`, `claude/skills/search-console/` y sus copias en `chatgpt/skills/`.
- `claude/skills/onboarding/SKILL.md` y su copia de ChatGPT.
- `dev/mcp-tools.txt` y README de cada plataforma.
- Depende de `adopt-server-dashboards` (requisitos comunes de las skills de análisis).
