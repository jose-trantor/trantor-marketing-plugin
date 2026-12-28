---
name: facebook
description: Analiza en texto la página de Facebook (visualizaciones pagadas y orgánicas, interacciones, seguidores y mejores publicaciones) comparando con el periodo anterior. Úsala cuando el usuario pregunte cómo va su página de Facebook, qué publicaciones funcionaron o si gana o pierde seguidores. Responde en el chat; no crea dashboards ni artifacts.
---

# Análisis: Facebook

Consulta `page_insights`, `page_posts` y `page_info` y explica en texto cómo va la página y qué publicaciones funcionan. No crees artifacts, páginas web ni gráficos: la respuesta es texto en el chat. Si el usuario quiere verlo en un panel, usa la skill **dashboard-marketing**.

## 1. Página

Sigue la skill **onboarding** con scope `facebook`: pregunta solo por la página de Facebook. Si en esta conversación ya está elegida, úsala sin volver a preguntar. Necesitas su id (`page_id`) y su nombre.

## 2. Periodo

- **Por defecto:** los últimos 15 días completos (de hace 15 días hasta ayer) frente a los 15 días anteriores.
- **Periodo pedido:** si el usuario dice "octubre", del 1 al 31 de octubre frente a septiembre completo; si dice "este mes", del día 1 hasta ayer frente a los mismos días del mes anterior; si dice "los últimos 30 días", 30 días hasta ayer frente a los 30 anteriores.
- Escribe siempre las fechas exactas de los dos periodos en la respuesta.

## 3. Consultas

Un análisis por defecto hace **cuatro llamadas**, como mucho una por tool y periodo. Hazlas a la vez:

1. `page_insights`, periodo actual, totales del periodo:

   ```json
   {"page_id": "<id>", "granularity": "total", "date_from": "<inicio>", "date_to": "<fin>",
    "metrics": ["page_media_view", "page_total_media_view_unique", "page_post_engagements", "page_views_total", "page_video_views", "page_daily_follows", "page_daily_unfollows"]}
   ```

2. `page_insights`, periodo anterior: los mismos argumentos con sus fechas.
3. `page_posts`, periodo actual, con la parte pagada y orgánica de cada publicación:

   ```json
   {"page_id": "<id>", "date_from": "<inicio>", "date_to": "<fin>",
    "fields": ["id", "created_time", "message", "permalink_url", "reactions.summary(total_count)", "comments.summary(total_count)", "shares"],
    "insight_metrics": ["post_media_view", "post_clicks"], "breakdown": "is_from_ads"}
   ```

4. `page_info`: `{"page_id": "<id>", "fields": ["name", "followers_count"]}`.

Solo si el usuario lo pide, haz **una** consulta más:

- **Visualizaciones pagadas y orgánicas de toda la página:** `page_insights` con `metrics: ["page_media_view"]`, `granularity: "total"` y `breakdown: "is_from_ads"`.
- **Evolución por día:** `page_insights` con `granularity: "day"`.

## 4. Cómo leer los datos

- Meta sustituyó en noviembre de 2025 las impresiones de página por **visualizaciones** (`page_media_view`). Habla de visualizaciones, no de impresiones. Las métricas `page_impressions*` y `page_fans*` ya no existen.
- **Personas únicas** (`page_total_media_view_unique`): usa el total del periodo; no sumes valores diarios.
- Las visualizaciones, interacciones, visitas a la página y seguidores ganados o perdidos sí se suman.
- **Seguidores netos** del periodo = seguidores ganados − perdidos.
- **Pagado frente a orgánico:** con el desglose `is_from_ads`, cada métrica llega en columnas `_paid` y `_organic`. Una página con casi todo pagado funciona como soporte de anuncios, no como canal propio. Es una decisión de negocio, no un fallo: dilo sin alarmismo.
- **Mejores y peores publicaciones:** ordénalas por visualizaciones orgánicas y por interacciones (reacciones, comentarios, compartidos y clics).

**Qué buscar primero:** caídas fuertes de visualizaciones o interacciones frente al periodo anterior y su causa probable (menos publicaciones, menos inversión en anuncios), pérdida neta de seguidores y qué publicaciones orgánicas funcionan.

## 5. Respuesta

1. Una línea con la página y los dos periodos con fechas: "Mi Marca, del 1 al 15 de diciembre frente al 16 al 30 de noviembre".
2. **De 4 a 7 puntos**, cada uno con una conclusión en negrita, el dato que la respalda (con el periodo anterior) y qué hacer. Cita las publicaciones por su fecha y el inicio de su texto, con su enlace. Marca las hipótesis como tales.
3. Si ayuda, una tabla corta con las 3 mejores y las 3 peores publicaciones.

## Ahorro de consultas

Cada llamada a Trantor puede gastar un crédito del usuario:

- Pide todas las métricas de un periodo en una sola consulta. No hagas llamadas de prueba ni repitas una consulta para ver su formato.
- Para preguntas de seguimiento sobre la misma página y fechas, responde con los datos que ya tienes.
- Si el usuario pide algo que necesita muchas consultas (varios periodos, evolución por día y por tipo), dile antes cuántas consultas harás y pregunta si sigue.

## Si algo falla

- **Error de conexión o de permisos:** sigue el apartado "Reconexión de fuentes" del onboarding.
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue el apartado "Errores de acceso a Trantor" del onboarding.
- **Métricas que faltan** (vienen en `warnings`): sigue sin ellas y dilo en una línea.
