# Tasks

## 1. Contrato con el servidor

- [x] 1.1 Añadir `live_dashboard` y `update_dashboard` a `dev/mcp-tools.txt` en un grupo `panel-vivo`. Verificar con `make mcp-contract MCP_DEV_URL=<servidor 3.0.0>`.

## 2. Skill panel-vivo (Claude)

- [x] 2.1 Crear `claude/skills/panel-vivo/references/recetas.md` con al menos una consulta probada por fuente (Meta, GA4, Instagram, Facebook, Google Ads, Search Console) y tipo de componente, con las columnas que devuelve. Verificar cada receta añadiéndola a un panel de pruebas con `update_dashboard` contra el servidor 3.0.0 sin errores.
- [x] 2.2 Crear `claude/skills/panel-vivo/SKILL.md` según la spec `live-panel`: descripción que separe el panel del dashboard de diagnóstico, apertura con `live_dashboard`, `seed_source` para pendientes, lectura previa y `base_version`, `$from`/`$to`, comprobación de columnas, tipos y formatos, límites, cambios solo pedidos, confirmación en una línea y resumen en texto. Verificar que el frontmatter es válido y que la skill enlaza `references/recetas.md`.
- [x] 2.3 Ajustar la descripción de `claude/skills/dashboard-marketing/SKILL.md` para que remita a `panel-vivo` cuando se habla de "mi panel" o de añadir indicadores. Verificar leyendo las dos descripciones juntas.

## 3. Paquete de ChatGPT

- [x] 3.1 Copiar `panel-vivo` a `chatgpt/skills/` con preguntas en texto con lista numerada, y el ajuste de 2.3. Verificar con `diff -r claude/skills/panel-vivo chatgpt/skills/panel-vivo` que solo difiere la forma de preguntar.

## 4. Documentación

- [x] 4.1 Añadir `panel-vivo` a `claude/README.md` y `chatgpt/README.md` con dos ejemplos de petición. Verificar que el README lista las mismas skills que `skills/`.

## 5. Pruebas de integración

- [x] 5.1 En Claude de escritorio o web con el servidor 3.0.0: "enséñame mi panel", elegir fuentes pendientes, "añade el gasto diario de Meta", "pon las sesiones por canal en barras", "quita el gráfico de alcance". Comprobar que cada cambio aparece en el panel, que no se crean artifacts y que la respuesta dice qué cambió.
- [x] 5.2 Pedir "hazme un dashboard de marketing" y "añade a mi panel las búsquedas de Google" en la misma conversación y comprobar que la primera abre `marketing_dashboard` y la segunda usa `update_dashboard`.
- [x] 5.3 Decir "no veo el panel" y comprobar que llega un resumen en texto con las fechas del periodo del panel.

## Workflow follow-up

- Implementar después de `adopt-server-dashboards`.
- Fusionar a `staging` y a `main` solo cuando `make mcp-contract` pase en ese entorno.
