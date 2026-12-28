# Design

## Context

Ver proposal.md (Why).

Estado actual del plugin:
- `dashboard-marketing/` es una librería sin `SKILL.md`: contiene el template (37 datasets, `lv-*.js`, `index.html`), los scripts `build*.py`, `manifest.json` y las referencias `lecturas.md` e `interpretacion.md`.
- `orchestrator` delega en 6 skills de área que ejecutan `build_*.py`, escriben datasets en el store del artifact y actualizan el manifest. `resumen` activa la pestaña Resumen.
- `claude/skills/` y `chatgpt/skills/` tienen el mismo contenido.

Estado del servidor (Trantor MCP 3.0.0, revisado en `skull-api/backend/mcp/`):
- `marketing_dashboard` está enlazada a `ui://trantor/marketing-dashboard`. Las tools `dashboard_<fuente>_data` (visibles solo para la interfaz) ejecutan en el servidor los datasets de nuestra plantilla.
- **La respuesta de `marketing_dashboard` es siempre la misma**, con o sin interfaz: un texto resumen y un `structured_content` con el estado de cada fuente (`ok`, `pending` con `options`, `error` con `message`). El servidor no consulta las capacidades del cliente.
- Las firmas de las 13 tools de datos que usan las skills no cambian (`make mcp-contract` pasa).

## Goals / Non-Goals

**Goals:**
- Que Claude llame a la tool del servidor y no construya su propio dashboard.
- Que todas las skills que se quedan funcionen solo con tools del servidor, sin scripts ni assets.
- Que el plugin no quede roto en ningún commit intermedio.

**Non-Goals:**
- Detectar automáticamente si el cliente muestra la interfaz (depende de `skull-api`).
- Migrar los dashboards de artifact ya creados por usuarios.

## Decisions

### D1. El dashboard es del servidor; el plugin no mantiene una alternativa visual
Las superficies principales (escritorio y web de Claude, ChatGPT) muestran MCP Apps. Mantener el template como alternativa duplicaría el mantenimiento, con riesgo de que los dos dashboards den números distintos.
*Alternativas*: conservar el artifact congelado (descartado: código muerto que se queda desfasado) o un visor genérico (no hace falta sin superficies sin interfaz relevantes).

### D2. Cómo se sabe que el panel no se ve: lo dice el usuario
Como la respuesta es idéntica con y sin interfaz, la skill da por hecho que el panel se ve y cierra con "Si no ves el panel, dímelo y te lo resumo en texto".
*Mejora pedida a `skull-api`*: leer en `initialize` si el cliente declara la extensión de MCP Apps y cambiar la primera línea del texto ("El panel se muestra al usuario" / "Este cliente no muestra el panel…"). Cuando exista, la skill pasará al informe en texto sin preguntar. Es compatible con esta spec: el requisito "Informe en texto cuando el panel no se ve" no cambia.

### D3. La skill corta el camino hacia artifacts de forma explícita
En Claude compiten skills genéricas de artifacts y gráficos que empujan a construir una página. La descripción de `dashboard-marketing` nombra la tool (`marketing_dashboard`) y el cuerpo prohíbe artifacts, HTML y gráficos propios, y copiar las cifras del panel al chat.
*Alternativa*: confiar en la descripción de la tool del servidor (descartado: no basta frente a las skills de artifacts).

### D4. El paso a skills de análisis va en este mismo change
Los 6 skills de área ejecutan los scripts del template. Si el template se borrara sin reescribirlos, el plugin quedaría roto entre dos changes. Por eso el cambio de "instalar" a "analizar" va aquí, y las skills nuevas (Google Ads, Search Console) en otro change.

### D5. Las reglas de lectura las pone el servidor
Las reglas de lectura de pestañas están en la descripción de `marketing_dashboard`, que el modelo recibe con la tool. La skill remite a ellas y no las copia. Se borra `references/lecturas.md`.

### D6. `interpretacion.md` se reparte entre las skills de análisis
Cada skill de análisis lleva en su `SKILL.md` (o en `references/` propia, si es largo) las reglas de su área: métricas que no se suman, tipos de campaña de Meta, embudo de GA4, etc. Así cada skill es autocontenida y no depende de rutas `../` entre skills, que pueden no existir en el paquete de ChatGPT.
Se quitan las partes que solo tenían sentido en el template (`CONCEPTS` en `lv-crea.js`, `THEMES` en `lv-ig.js`, umbrales `*_rules`).

### D7. Se mantiene el nombre `dashboard-marketing`
Es el nombre que ya usan los usuarios y que menciona el README. La carpeta pasa de librería a skill con `SKILL.md`.

### D8. Los dos paquetes llevan las mismas skills
La única diferencia es cómo se pregunta: AskUserQuestion en Claude; en ChatGPT, preguntas en texto con una lista numerada, como ya prevé el onboarding.

### D9. Cada llamada cuenta: las skills ahorran consultas
Desde el control de facturación de `skull-api` (commit `1b130f0`, rama `staging-stripe`), cada llamada a una tool comprueba que la cuenta esté activa, que el plan incluya MCP y, si el usuario tiene créditos, consume uno. Las skills de análisis agrupan campos en una consulta por periodo, reutilizan resultados en la conversación y no hacen llamadas de prueba (requisito "Las skills de análisis hacen las mínimas consultas"). Abrir el dashboard sigue costando las llamadas que haga su interfaz, que el plugin no controla.

### D10. Los errores de acceso los explica el onboarding
Los rechazos por acceso llegan como error de tool con textos en inglés ("MCP access denied: account status is …", "Upgrade to a plan that includes MCP to continue.", "MCP access denied: … (balance=…)"). El onboarding los reconoce por esas expresiones y los traduce a qué hacer en Trantor (requisito "Errores de acceso a Trantor"). Si `skull-api` cambia los textos, hay que revisar la skill.
*Alternativa*: pedir a `skull-api` un código de error estable. Se añade a la petición de D2, pero no bloquea este change.

## Risks / Trade-offs

- [El servidor 3.0.0 aún no está en staging ni en producción] → No fusionar a `staging` ni a `main` hasta que `make mcp-contract MCP_TARGET=staging` (o `prod`) pase con la lista nueva.
- [A 23 de diciembre de 2026, el panel vivo solo existe en la rama local `feature/chatgpt_app` de `skull-api` (sin subir a ningún remoto) y el servidor de pruebas de ngrok ya no responde] → Hace falta un entorno con el servidor 3.0.0 antes de las pruebas del grupo 7. Se puede implementar el texto de las skills mientras tanto.
- [El control de facturación vive en `staging-stripe` y aún no está en `staging`] → Probar los errores de acceso cuando llegue a staging; mientras, verificarlos con el texto de los mensajes del commit `1b130f0`.
- [Un usuario con pocos créditos los gasta en un análisis largo] → D9. Las skills avisan antes de un análisis que necesite muchas consultas (por ejemplo, todas las áreas a la vez).
- [Claude sigue construyendo un artifact pese a la skill] → Prueba manual en escritorio y web como parte de las tareas; reforzar la descripción si hace falta.
- [Una skill personal del usuario con el mismo nombre (`dashboard-marketing`) compite con la del plugin] → Durante las pruebas, desactivar la skill personal de pruebas.
- [Los dashboards de artifact ya creados quedan sin mantenimiento] → Siguen leyendo las mismas tools de datos. Se avisa en el README de que los nuevos dashboards son los del servidor.
- [Meta falla en el servidor de desarrollo (ngrok) con `Invalid appsecret_proof`] → Configuración del entorno de `skull-api`. Las pruebas de Meta se hacen en staging o tras corregirlo.
- [Se pierde el análisis visual por conceptos o temas de creatividades que hacía el template] → El dashboard del servidor tiene la pestaña Meta · Creatividades. Las skills de análisis pueden agrupar por palabras del nombre si el usuario lo pide.

## Migration Plan

1. Implementar en la rama de feature y probar con `make dev-claude MCP_DEV_URL=<servidor 3.0.0>` y en escritorio y web con el conector personalizado.
2. Fusionar a `staging` cuando staging sirva la 3.0.0 (`make mcp-contract MCP_TARGET=staging`).
3. Fusionar a `main` cuando producción sirva la 3.0.0 (`make mcp-contract MCP_TARGET=prod`).
4. Marcha atrás: revertir el merge; el template y los scripts vuelven desde el historial de git.
