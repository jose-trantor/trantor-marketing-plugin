# Trantor Marketing para ChatGPT

**Estado: en preparación.**

Versión de Trantor Marketing para ChatGPT. La lógica principal reside en el servidor Trantor, que ya da soporte a ChatGPT. Esta carpeta contiene el plugin que se publica desde el lado de ChatGPT. Mientras tanto, la versión disponible es la de [Claude](../claude/README.md).

Esta plataforma tiene su propia versión (en `plugin.json`), independiente de la de Claude.

## Cómo se usa

- Pide el dashboard («enséñame mi dashboard de marketing»): ChatGPT abre el panel de Trantor (**dashboard-marketing**). Si tienes varias cuentas de un tipo, te pregunta cuál usar con una lista numerada.
- O construye tu propio panel desde el chat («enséñame mi panel», «añade a mi panel el gasto diario de Meta»): **panel-vivo** lo abre y lo cambia, y Trantor lo guarda para la próxima vez.
- O pide un análisis de un área («¿cómo van mis campañas de Meta?», «¿qué tal mi web este mes?», «¿por qué búsquedas me encuentran en Google?»): **meta-rendimiento**, **meta-awareness**, **meta-creatividades**, **instagram**, **facebook**, **ga4**, **google-ads** o **search-console** responden en el chat comparando con el periodo anterior.
- **onboarding** verifica la conexión, guía la selección de cuentas, reconecta fuentes y explica los errores de acceso.

Las skills son las mismas que las de Claude; solo cambia la forma de preguntar (lista numerada en texto en lugar de preguntas de opciones).

Desde la versión 1.0.0 el dashboard lo abre el servidor de Trantor: el plugin ya no incluye el template, los scripts ni las skills `orchestrator` y `resumen`.

## Contenido

```text
plugin.json   Manifest del plugin (nombre, versión, autor)
mcp.json      Conexión con el servidor MCP de Trantor (OAuth con registro dinámico de cliente)
skills/       Skills del plugin: dashboard-marketing, onboarding y una de análisis por área
```

## Generar el paquete

Desde la raíz del repo:

```bash
make chatgpt-build
```

Genera `builds/trantor-marketing-chatgpt[-staging]-<timestamp>.zip` con `plugin.json`, `mcp.json` y `skills/` en la raíz del zip.

`mcp.json` apunta siempre a producción (`https://skull-api.trantorai.ws/mcp`) en todas las ramas. Si construyes desde la rama `staging`, el paquete se genera con la URL de staging (`https://skull-api-staging.trantorai.ws/mcp`). Por eso, a diferencia de Claude, este archivo no necesita reglas de merge entre ramas. Si cambias la URL de producción en `mcp.json`, actualiza también `MCP_URL_PROD` en el `Makefile`. Si no coinciden, el build de staging falla.

Para borrar los zips de ChatGPT: `make chatgpt-clean`.
