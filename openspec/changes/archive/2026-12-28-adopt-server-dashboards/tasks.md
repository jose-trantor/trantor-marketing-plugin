# Tasks

## 1. Contrato con el servidor

- [x] 1.1 Actualizar `dev/mcp-tools.txt`: añadir `marketing_dashboard` (dashboard-marketing) y `connect_source` (onboarding), y quitar los comentarios que mencionan datasets del template. Verificar con `make mcp-contract MCP_DEV_URL=<servidor 3.0.0>` (debe pasar) y con `MCP_TARGET=prod` (debe fallar mientras prod no sirva la 3.0.0).

## 2. Skill dashboard-marketing (Claude)

- [x] 2.1 Crear `claude/skills/dashboard-marketing/SKILL.md` según la spec `marketing-dashboard`: descripción que nombre `marketing_dashboard`, prohibición explícita de artifacts, HTML, gráficos propios y de copiar las cifras al chat, resolución de pendientes con nombres, reconexión, periodo y marca, cierre de una o dos líneas, lecturas según la descripción de la tool e informe en texto si el panel no se ve. Verificar que el frontmatter es válido y que el texto no menciona el template ni scripts.
- [x] 2.2 Borrar `claude/skills/dashboard-marketing/assets/`, `scripts/` y `references/lecturas.md`. Verificar con `git grep -n "scripts/build\|assets/template" claude/` que no queda ninguna referencia.

## 3. Skills de análisis (Claude)

- [x] 3.1 Repartir `claude/skills/dashboard-marketing/references/interpretacion.md` entre las skills de análisis (D6), quitando lo que solo aplicaba al template (`CONCEPTS`, `THEMES`, `*_rules`), y borrar el archivo. Verificar que cada regla del archivo original está en alguna skill o se ha descartado a propósito.
- [x] 3.2 Reescribir `meta-rendimiento`, `meta-awareness` y `meta-creatividades` como skills de análisis según la spec `area-skills`: onboarding con scope `meta_ads`, consultas a `meta_insights` (con `include_creative` en creatividades), periodo por defecto de 15 días con su comparación, formato de 4 a 7 puntos, tipos de campaña y alcance sin sumar. Verificar que ninguna menciona manifest, datasets, artifact ni `build`.
- [x] 3.3 Reescribir `instagram`, `facebook` y `ga4` como skills de análisis con sus tools (`instagram_insights`/`instagram_media`/`instagram_profile`, `page_insights`/`page_posts`/`page_info`, `ga4_report`). Misma verificación que 3.2.
- [x] 3.4 Borrar `claude/skills/orchestrator/` y `claude/skills/resumen/`. Verificar con `git grep -n "orchestrator\|skill \*\*resumen" claude/` que no quedan referencias.
- [x] 3.5 Revisar las 6 skills de análisis contra D9: una consulta por periodo con todos los campos, reutilización de resultados en la conversación, ninguna llamada de prueba y aviso antes de un análisis que necesite muchas consultas. Verificar contando en cada `SKILL.md` las llamadas de un análisis por defecto (como máximo una por tool y periodo).

## 4. Onboarding (Claude)

- [x] 4.1 Actualizar `claude/skills/onboarding/SKILL.md` según la spec `onboarding`: el scope lo piden las skills de análisis, solo conexión cuando el destino es el dashboard, reconexión con `connect_source`, el paso 5 ofrece "Abrir el dashboard" o "Analizar un área", y desaparecen `list_accounts`, el "nombre del conector" para artifacts y las menciones al "dashboard en vivo" de artifact. Verificar leyendo el paso 1 y el paso 5 de principio a fin.
- [x] 4.2 Añadir al onboarding el tratamiento de errores de acceso (cuenta no activa, plan sin MCP, sin créditos) según D10, separado de la reconexión. Verificar que cada uno de los tres textos de error del commit `1b130f0` de `skull-api` lleva a su mensaje y que ninguno ofrece `connect_source`.

## 5. Paquete de ChatGPT

- [x] 5.1 Replicar en `chatgpt/skills/` los cambios de los grupos 2 a 4, con preguntas en texto con lista numerada en vez de AskUserQuestion (D8). Verificar con `diff -r claude/skills chatgpt/skills` que solo difieren en la forma de preguntar.

## 6. Documentación y versión

- [x] 6.1 Actualizar `claude/README.md` y `chatgpt/README.md` (flujo: pedir el dashboard o un análisis por área; quitar orchestrator, resumen y "actualiza las lecturas"), y añadir una nota de que los dashboards nuevos los abre el servidor. Verificar que los nombres de skills del README coinciden con las carpetas de `skills/`.
- [x] 6.2 Actualizar la descripción en `claude/.claude-plugin/plugin.json`, `chatgpt/plugin.json` y `.claude-plugin/marketplace.json`, y subir la versión mayor de cada plataforma (cambio incompatible). Verificar con `make claude-build` y `make chatgpt-build` que los zips se generan y no contienen `assets/`, `scripts/`, `orchestrator/` ni `resumen/` (`unzip -l`).

## 7. Pruebas de integración

- [x] 7.1 Con `make dev-claude MCP_DEV_URL=<servidor 3.0.0>`, pedir "enséñame mi dashboard de marketing" y comprobar que se llama a `marketing_dashboard`, que no se publica ningún artifact y que las fuentes pendientes se preguntan con nombres.
- [x] 7.2 En Claude de escritorio y web, con el servidor 3.0.0 como conector y el plugin cargado (y sin la skill personal de pruebas `dashboard-marketing`), comprobar que el panel aparece, que la respuesta no copia cifras y que "no veo el panel" lleva al informe en texto.
- [x] 7.3 Pedir "¿cómo van mis campañas de Meta?" y "¿qué tal mi web este mes?" y comprobar que responden en texto con el formato común, con las fechas de los dos periodos, sin crear artifacts y sin consultas repetidas.
- [x] 7.4 Cuando el control de facturación esté en staging, probar con un usuario sin créditos y comprobar que el mensaje explica cómo recargar y no ofrece reconectar fuentes.

## Workflow follow-up

- Antes de empezar: archivar `add-local-mcp-dev-commands`, que es dueño de `dev/mcp-tools.txt`.
- Necesita un entorno con el servidor 3.0.0 para el grupo 7 (hoy solo existe en la rama local `feature/chatgpt_app` de `skull-api`).
- Fusionar a `staging` solo cuando `make mcp-contract MCP_TARGET=staging` pase, y a `main` cuando pase con `MCP_TARGET=prod`.
- Al archivar: actualizar a mano el `## Purpose` de `openspec/specs/area-skills/spec.md` y `openspec/specs/onboarding/spec.md`, y borrar las carpetas de specs que queden sin requisitos (`orchestrator-skill`, `resumen-skill`, `manifest`, `modular-build`).
- Abrir la petición a `skull-api` para que la respuesta de `marketing_dashboard` y `live_dashboard` indique si el cliente muestra la interfaz (design.md, D2), y para que los errores de acceso tengan un código estable (D10).
