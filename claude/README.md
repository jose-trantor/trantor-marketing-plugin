# Trantor Marketing

Abre con Claude el dashboard de marketing de Trantor con tus cuentas de Meta Ads, Instagram, Facebook y Google Analytics 4, o pide un análisis en texto de cada área, también de Google Ads y Search Console, sin conocimientos técnicos.

## Cómo se usa

1. Instala el plugin y escribe «quiero empezar con Trantor». Claude te guía: crear la cuenta en Trantor si no la tienes, conectar el conector desde la pestaña **Connectors** y habilitar tus fuentes de datos.
2. Pide el dashboard: «enséñame mi dashboard de marketing». Claude abre el panel de Trantor con 8 pestañas (Resumen, Meta · Rendimiento, Meta · Awareness, Meta · Creatividades, Instagram, Facebook, Web y Fuentes y método). Si tienes varias cuentas de un tipo, te pregunta cuál usar. Puedes cambiar las cuentas y el periodo dentro del panel, y pedirle a Claude la lectura de cada pestaña.
3. O pide un análisis de un área: «¿cómo van mis campañas de Meta?», «¿qué publicaciones de Instagram funcionaron mejor?», «¿qué tal mi web este mes?», «¿en qué búsquedas gasto sin vender en Google Ads?», «¿por qué búsquedas me encuentran en Google?». Claude responde en el chat comparando con el periodo anterior, con conclusiones y qué hacer.
4. O construye tu propio panel desde el chat: «enséñame mi panel», «añade a mi panel el gasto diario de Meta», «pon las sesiones por canal en barras». Trantor lo guarda y lo encuentras igual la próxima vez.
5. Si no ves el panel, díselo a Claude y te lo resume en texto.

## Skills

| Skill | Qué hace |
| --- | --- |
| **dashboard-marketing** | Abre el dashboard de marketing del servidor de Trantor y resuelve qué cuentas usar |
| **panel-vivo** | Abre tu panel guardado en Trantor y lo cambia desde el chat: añadir, cambiar o quitar indicadores, gráficos y tablas, periodo y título |
| **meta-rendimiento** | Analiza el rendimiento de las campañas de Meta (inversión, resultados, coste por resultado, ROAS) |
| **meta-awareness** | Analiza el alcance, la frecuencia y los vídeos de las campañas de reconocimiento de Meta |
| **meta-creatividades** | Analiza qué anuncios, formatos y textos de Meta funcionan |
| **instagram** | Analiza la cuenta de Instagram (alcance, interacciones, mejores publicaciones) |
| **facebook** | Analiza la página de Facebook (visualizaciones pagadas y orgánicas, publicaciones, seguidores) |
| **ga4** | Analiza la web con Google Analytics 4 (canales, embudo, ventas y problemas de medición) |
| **google-ads** | Analiza la cuenta de Google Ads (campañas, palabras clave, términos de búsqueda que gastan sin convertir) |
| **search-console** | Analiza la búsqueda orgánica en Google (búsquedas, páginas, posiciones y oportunidades de SEO) |
| **onboarding** | Verifica la conexión, guía la selección de cuentas, reconecta fuentes y explica los errores de acceso |

Cada análisis compara por defecto los últimos 15 días con los 15 anteriores (en Search Console, los 15 días que terminan hace 3, porque sus datos llegan con retraso) y procura hacer las mínimas consultas, porque cada una puede gastar créditos de Trantor.

> **Dashboards anteriores:** desde la versión 1.0.0 el dashboard lo genera el servidor de Trantor y el plugin ya no crea ni actualiza dashboards en artifacts. Los que creaste con versiones anteriores siguen funcionando, pero los nuevos se abren con el panel de Trantor.

## Desarrollo

Este repo tiene dos ramas: `main` (producción) y `staging`. En el plugin de Claude, la única diferencia entre ellas es `claude/.mcp.json`, que apunta a un servidor distinto en cada rama. Ejecuta `make setup` una vez en tu clon y `make check-mcp` después de cada merge entre ramas. Los detalles, y por qué la regla `merge=ours` no basta, están en [URL del servidor MCP en cada rama](../README.md#url-del-servidor-mcp-en-cada-rama).

Para generar el zip del plugin, ejecuta `make claude-build` desde la raíz del repo. Primero comprueba la URL de `claude/.mcp.json` y después crea `builds/trantor-marketing-claude[-staging]-<timestamp>.zip`, que contiene solo la carpeta `claude/`. Para borrar los zips de Claude: `make claude-clean`.

## Datos

El plugin no ejecuta código local ni hace llamadas de red por su cuenta. Toda la comunicación con fuentes externas ocurre a través del conector MCP `trantor`, que actúa como intermediario con las cuentas que el usuario ha autorizado en la plataforma Trantor: métricas de Meta Ads y Google Ads, publicaciones de Instagram y Facebook, datos de Google Analytics 4 y de Google Search Console. El conector solo accede a las cuentas que el propio usuario conecta y autoriza.

El plugin no almacena datos de marketing propios ni crea artifacts con ellos: el dashboard lo muestra el servidor de Trantor y los análisis se responden en la conversación.
