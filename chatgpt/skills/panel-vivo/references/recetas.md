# Recetas de componentes del panel

Componentes listos para la operación `add_component` de `update_dashboard`, con las columnas que devuelve cada consulta. Con estas recetas no hace falta llamar antes a la tool de datos para ver sus columnas.

En todas:

- Sustituye `<meta>`, `<ga4>`, `<ig>`, `<page>`, `<gads>` y `<site>` por el id de la cuenta que ya usa el panel (está en las consultas de sus componentes) o por la que elija el usuario.
- Las fechas son siempre `"date_from": "$from", "date_to": "$to"`; en Google Ads, la condición `"segments.date BETWEEN '$from' AND '$to'"`. Nunca fechas fijas.
- El `id` es único en el panel (`a-z`, `0-9`, `_`, hasta 40). Si ya existe, añade un sufijo (`meta_spend_campaign_2`).
- Puedes cambiar el título, el número de filas (`limit`) o añadir métricas de la misma tool, pero cada columna de `encoding` debe salir en la respuesta.

## Columnas y formatos por tool

| Tool | Columnas de la respuesta | Trampas |
| --- | --- | --- |
| `meta_insights` | Los `fields` pedidos, más `date_start` con `time_increment` `"1"`, `"7"` o `"monthly"`. `actions` y `action_values` se convierten en `actions_<tipo>` y `action_values_<tipo>` (por ejemplo `actions_lead`, `action_values_omni_purchase`). | `inline_link_click_ctr` y `ctr` vienen en porcentaje (1,8 = 1,8 %): usa `format: "number"`, no `percent`. `cost_per_action_type`, `purchase_roas`, `conversions`, `outbound_clicks` y los campos `video_*` llegan como listas y no sirven como columna. Sin `time_increment` es `all_days`. |
| `ga4_report` | Las dimensiones y después las métricas, con el mismo nombre. `date` llega como `YYYY-MM-DD`. | `engagementRate` y `bounceRate` son fracciones: `format: "percent"`. |
| `instagram_insights` / `page_insights` | Con `granularity: "day"`: `date` y una columna por métrica. Con `"total"`: una fila sin `date`. Con `breakdown`: una columna por valor, `metrica.VALOR` (por ejemplo `reach.FOLLOWER`, `page_media_view.true`). | `reach` y `page_total_media_view_unique` cuentan personas por día: para un KPI del periodo usa `granularity: "total"`. |
| `search_console_query` | Las dimensiones pedidas y después `clicks`, `impressions`, `ctr`, `position`. | `ctr` es fracción (`percent`). `position` es posición media: menor es mejor. Los 2 o 3 últimos días llegan incompletos. |
| `google_ads_search` | Las rutas de los `fields` pedidos (`campaign.name`, `metrics.clicks`, `segments.date`). | **`metrics.cost_micros`, `metrics.average_cpc` y `metrics.cost_per_conversion` van en millonésimas** y el panel no las divide: no los pongas en el panel. Usa clics, impresiones, `metrics.ctr` (fracción), conversiones y `metrics.conversions_value` (ya en moneda). Para el gasto de Google Ads, ofrece el análisis en texto de la skill **google-ads**. |
| `instagram_media` / `page_posts` | Una fila por publicación con sus `fields` y métricas. | Solo en tablas. |

`format` de una tabla se aplica a todas sus columnas numéricas: en tablas que mezclan dinero y recuentos usa `number`.

## Meta Ads

### Inversión total (KPI)

Del preset del servidor (`meta_spend`).

```json
{"id": "meta_spend", "type": "kpi", "title": "Inversión en Meta Ads",
 "query": {"tool": "meta_insights", "args": {"account_ids": ["<meta>"], "level": "account", "fields": ["spend"], "time_increment": "all_days", "date_from": "$from", "date_to": "$to"}},
 "encoding": {"value": "spend", "format": "currency"}}
```

Columnas: `spend`. Mismo patrón para otro KPI de cuenta cambiando el campo: `impressions`, `reach`, `inline_link_clicks`, `actions_lead` (con `"fields": ["actions"]`) o `action_values_omni_purchase` (con `"fields": ["action_values"]`, `currency`).

### Inversión diaria (línea)

Del preset del servidor (`meta_spend_daily`).

```json
{"id": "meta_spend_daily", "type": "line", "title": "Inversión diaria en Meta Ads",
 "query": {"tool": "meta_insights", "args": {"account_ids": ["<meta>"], "level": "account", "fields": ["spend", "inline_link_clicks"], "time_increment": "1", "date_from": "$from", "date_to": "$to"}},
 "encoding": {"x": "date_start", "y": ["spend"], "format": "currency"}}
```

Columnas: `date_start`, `spend`, `inline_link_clicks`.

### Inversión por campaña (barras)

```json
{"id": "meta_spend_campaign", "type": "bar", "title": "Inversión por campaña",
 "query": {"tool": "meta_insights", "args": {"account_ids": ["<meta>"], "level": "campaign", "fields": ["campaign_name", "spend"], "time_increment": "all_days", "limit": 10, "date_from": "$from", "date_to": "$to"}},
 "encoding": {"x": "campaign_name", "y": ["spend"], "format": "currency"}}
```

Columnas: `campaign_name`, `spend`.

### Campañas (tabla)

```json
{"id": "meta_campaigns", "type": "table", "title": "Campañas de Meta Ads",
 "query": {"tool": "meta_insights", "args": {"account_ids": ["<meta>"], "level": "campaign", "fields": ["campaign_name", "spend", "impressions", "inline_link_clicks", "inline_link_click_ctr", "actions"], "time_increment": "all_days", "date_from": "$from", "date_to": "$to"}},
 "encoding": {"columns": ["campaign_name", "spend", "impressions", "inline_link_clicks", "inline_link_click_ctr", "actions_lead"], "format": "number"}}
```

Columnas: las de `fields` más `actions_<tipo>` de cada acción con valor. Cambia `actions_lead` por la acción del objetivo (`actions_omni_purchase`, `actions_link_click`…). El coste por resultado no llega como número: si el usuario lo pide, pon en la tabla la inversión y los resultados juntos y díselo en una línea.

## Google Analytics 4

### Sesiones por día (línea)

Del preset del servidor (`ga4_sessions_daily`).

```json
{"id": "ga4_sessions_daily", "type": "line", "title": "Sesiones por día",
 "query": {"tool": "ga4_report", "args": {"property_id": "<ga4>", "dimensions": ["date"], "metrics": ["sessions"], "date_from": "$from", "date_to": "$to"}},
 "encoding": {"x": "date", "y": ["sessions"]}}
```

Columnas: `date`, `sessions`.

### Sesiones por canal (barras)

Del preset del servidor (`ga4_channels`).

```json
{"id": "ga4_channels", "type": "bar", "title": "Sesiones por canal",
 "query": {"tool": "ga4_report", "args": {"property_id": "<ga4>", "dimensions": ["sessionDefaultChannelGroup"], "metrics": ["sessions"], "date_from": "$from", "date_to": "$to"}},
 "encoding": {"x": "sessionDefaultChannelGroup", "y": ["sessions"]}}
```

Columnas: `sessionDefaultChannelGroup`, `sessions`.

### Ingresos de la tienda (KPI)

```json
{"id": "ga4_revenue", "type": "kpi", "title": "Ingresos de la web",
 "query": {"tool": "ga4_report", "args": {"property_id": "<ga4>", "dimensions": [], "metrics": ["purchaseRevenue"], "date_from": "$from", "date_to": "$to"}},
 "encoding": {"value": "purchaseRevenue", "format": "currency"}}
```

Columnas: `purchaseRevenue`. Con `dimensions` vacío devuelve una fila (el argumento es obligatorio). Mismo patrón con `sessions`, `ecommercePurchases` o `engagementRate` (`percent`).

### Páginas de entrada (tabla)

```json
{"id": "ga4_landing_pages", "type": "table", "title": "Páginas de entrada",
 "query": {"tool": "ga4_report", "args": {"property_id": "<ga4>", "dimensions": ["landingPage"], "metrics": ["sessions", "engagedSessions", "ecommercePurchases"], "limit": 20, "date_from": "$from", "date_to": "$to"}},
 "encoding": {"columns": ["landingPage", "sessions", "engagedSessions", "ecommercePurchases"]}}
```

Columnas: `landingPage`, `sessions`, `engagedSessions`, `ecommercePurchases`.

## Instagram

### Alcance y visualizaciones por día (línea)

Del preset del servidor (`ig_reach_daily`).

```json
{"id": "ig_reach_daily", "type": "line", "title": "Alcance y visualizaciones de Instagram",
 "query": {"tool": "instagram_insights", "args": {"ig_id": "<ig>", "metrics": ["reach", "views"], "granularity": "day", "date_from": "$from", "date_to": "$to"}},
 "encoding": {"x": "date", "y": ["reach", "views"]}}
```

Columnas: `date`, `reach`, `views`. Mismo patrón con `total_interactions` (preset `ig_interactions_daily`), `likes`, `comments`, `shares`, `saves` o `follows_and_unfollows`.

### Alcance del periodo (KPI)

```json
{"id": "ig_reach_total", "type": "kpi", "title": "Personas alcanzadas en Instagram",
 "query": {"tool": "instagram_insights", "args": {"ig_id": "<ig>", "metrics": ["reach"], "granularity": "total", "date_from": "$from", "date_to": "$to"}},
 "encoding": {"value": "reach"}}
```

Columnas: `reach`.

### Publicaciones (tabla)

```json
{"id": "ig_posts", "type": "table", "title": "Publicaciones de Instagram",
 "query": {"tool": "instagram_media", "args": {"ig_id": "<ig>", "fields": ["timestamp", "media_type", "caption", "permalink"], "insight_metrics": ["reach", "views", "total_interactions"], "limit": 20, "date_from": "$from", "date_to": "$to"}},
 "encoding": {"columns": ["timestamp", "media_type", "caption", "reach", "views", "total_interactions"]}}
```

Columnas: `timestamp`, `media_type`, `caption`, `permalink`, `reach`, `views`, `total_interactions` (más `id`).

## Facebook

### Visualizaciones por día (línea)

Del preset del servidor (`fb_views_daily`).

```json
{"id": "fb_views_daily", "type": "line", "title": "Visualizaciones de la página de Facebook",
 "query": {"tool": "page_insights", "args": {"page_id": "<page>", "metrics": ["page_media_view"], "granularity": "day", "date_from": "$from", "date_to": "$to"}},
 "encoding": {"x": "date", "y": ["page_media_view"]}}
```

Columnas: `date`, `page_media_view`. Mismo patrón con `page_post_engagements` (preset `fb_engagement_daily`) o `page_daily_follows_unique`.

### Visualizaciones pagadas y orgánicas (línea)

```json
{"id": "fb_views_paid_organic", "type": "line", "title": "Visualizaciones pagadas y orgánicas",
 "query": {"tool": "page_insights", "args": {"page_id": "<page>", "metrics": ["page_media_view"], "granularity": "day", "breakdown": "is_from_ads", "date_from": "$from", "date_to": "$to"}},
 "encoding": {"x": "date", "y": ["page_media_view.true", "page_media_view.false"]}}
```

Columnas: `date`, una por valor del desglose. Los nombres exactos dependen de lo que devuelva Meta: si el servidor rechaza la codificación, usa los que liste el error.

### Publicaciones (tabla)

```json
{"id": "fb_posts", "type": "table", "title": "Publicaciones de Facebook",
 "query": {"tool": "page_posts", "args": {"page_id": "<page>", "fields": ["created_time", "message", "permalink_url"], "insight_metrics": ["post_media_view", "post_clicks"], "limit": 20, "date_from": "$from", "date_to": "$to"}},
 "encoding": {"columns": ["created_time", "message", "post_media_view", "post_clicks"]}}
```

Columnas: `created_time`, `message`, `permalink_url`, `post_media_view`, `post_clicks` (más `id`).

## Google Ads

### Clics por día (línea)

```json
{"id": "gads_clicks_daily", "type": "line", "title": "Clics diarios en Google Ads",
 "query": {"tool": "google_ads_search", "args": {"customer_id": "<gads>", "resource": "customer", "fields": ["segments.date", "metrics.clicks", "metrics.conversions"], "conditions": ["segments.date BETWEEN '$from' AND '$to'"], "orderings": ["segments.date"]}},
 "encoding": {"x": "segments.date", "y": ["metrics.clicks", "metrics.conversions"]}}
```

Columnas: `segments.date`, `metrics.clicks`, `metrics.conversions`.

### Conversiones del periodo (KPI)

```json
{"id": "gads_conversions", "type": "kpi", "title": "Conversiones en Google Ads",
 "query": {"tool": "google_ads_search", "args": {"customer_id": "<gads>", "resource": "customer", "fields": ["metrics.conversions"], "conditions": ["segments.date BETWEEN '$from' AND '$to'"]}},
 "encoding": {"value": "metrics.conversions"}}
```

Columnas: `metrics.conversions`. Mismo patrón con `metrics.clicks`, `metrics.impressions` o `metrics.conversions_value` (`currency`).

### Campañas (tabla)

```json
{"id": "gads_campaigns", "type": "table", "title": "Campañas de Google Ads",
 "query": {"tool": "google_ads_search", "args": {"customer_id": "<gads>", "resource": "campaign", "fields": ["campaign.name", "metrics.impressions", "metrics.clicks", "metrics.conversions", "metrics.conversions_value"], "conditions": ["campaign.status != 'REMOVED'", "segments.date BETWEEN '$from' AND '$to'"], "orderings": ["metrics.clicks DESC"], "limit": 20}},
 "encoding": {"columns": ["campaign.name", "metrics.impressions", "metrics.clicks", "metrics.conversions", "metrics.conversions_value"]}}
```

Columnas: las de `fields`.

## Search Console

### Clics e impresiones por día (línea)

```json
{"id": "gsc_daily", "type": "line", "title": "Clics e impresiones en Google",
 "query": {"tool": "search_console_query", "args": {"site_url": "<site>", "dimensions": ["date"], "date_from": "$from", "date_to": "$to"}},
 "encoding": {"x": "date", "y": ["clicks", "impressions"]}}
```

Columnas: `date`, `clicks`, `impressions`, `ctr`, `position`.

### Clics del periodo (KPI)

```json
{"id": "gsc_clicks", "type": "kpi", "title": "Clics desde Google",
 "query": {"tool": "search_console_query", "args": {"site_url": "<site>", "date_from": "$from", "date_to": "$to"}},
 "encoding": {"value": "clicks"}}
```

Columnas: `clicks`, `impressions`, `ctr`, `position` (una fila). Mismo patrón con `ctr` (`percent`).

### Búsquedas principales (tabla)

```json
{"id": "gsc_queries", "type": "table", "title": "Búsquedas en Google",
 "query": {"tool": "search_console_query", "args": {"site_url": "<site>", "dimensions": ["query"], "limit": 20, "date_from": "$from", "date_to": "$to"}},
 "encoding": {"columns": ["query", "clicks", "impressions", "position"]}}
```

Columnas: `query`, `clicks`, `impressions`, `ctr`, `position`. Con `"dimensions": ["page"]`, las páginas.
