# Tasks

## 1. Contrato con el servidor

- [x] 1.1 Añadir a `dev/mcp-tools.txt` las tools de Google Ads (`google_ads_list_resources`, `google_ads_describe_resource`, `google_ads_search`) y de Search Console (`search_console_list_sites`, `search_console_query`) en grupos `google-ads` y `search-console`. Verificar con `make mcp-contract MCP_DEV_URL=<servidor 3.0.0>`.

## 2. Onboarding

- [x] 2.1 Añadir los scopes `google_ads` y `search_console` a la tabla de scopes de `claude/skills/onboarding/SKILL.md`, con su pregunta (header "Google Ads" / "Search") y su reconexión. Verificar leyendo la tabla de scopes y el paso de reconexión.

## 3. Skill google-ads (Claude)

- [x] 3.1 Crear `claude/skills/google-ads/references/consultas.md` con las consultas de D1 y sus columnas. Verificar cada consulta con `google_ads_search` contra una cuenta real sin errores.
- [x] 3.2 Crear `claude/skills/google-ads/SKILL.md` según la spec `area-skills`: flujo cliente → recurso → descripción → consulta, sin adivinar campos, micros a moneda, cuentas de administrador y comparación con dos consultas (D2). Verificar que el frontmatter es válido y que enlaza `references/consultas.md`.

## 4. Skill search-console (Claude)

- [x] 4.1 Crear `claude/skills/search-console/references/consultas.md` con las consultas de D1. Verificar cada una con `search_console_query` contra una propiedad real.
- [x] 4.2 Crear `claude/skills/search-console/SKILL.md` según la spec `area-skills`: periodo que termina 3 días antes de hoy, fechas absolutas, totales sin la dimensión `query` y oportunidades de posición. Verificar que el frontmatter es válido.

## 5. Paquete de ChatGPT y documentación

- [x] 5.1 Copiar los cambios de los grupos 2 a 4 a `chatgpt/skills/`, con preguntas en texto con lista numerada. Verificar con `diff -r` que solo difiere la forma de preguntar.
- [x] 5.2 Añadir `google-ads` y `search-console` a `claude/README.md` y `chatgpt/README.md`. Verificar que el README lista las mismas skills que `skills/`.

## 6. Pruebas de integración

- [x] 6.1 Con el servidor 3.0.0, preguntar "¿cómo van mis campañas de Google Ads?", "¿en qué búsquedas gasto sin vender?" y "¿por qué búsquedas me encuentran en Google?". Comprobar que los importes están en la moneda de la cuenta, que el periodo de Search Console termina 3 días antes de hoy y que se avisa de las consultas anonimizadas.

## Workflow follow-up

- Implementar después de `adopt-server-dashboards`.
