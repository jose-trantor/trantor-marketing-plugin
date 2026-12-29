# Referencia de tools del MCP de Trantor

<!-- Generado con `make mcp-catalog`. No lo edites a mano: vuelve a generarlo. -->

- **Servidor:** Trantor MCP Server 3.0.0
- **URL:** `http://localhost:8001/mcp`
- **Protocolo MCP:** 2025-06-18
- **Tools:** 34 (20 usadas por las skills, según `dev/mcp-tools.txt`)
- **JSON completo** (schemas sin resumir): `mcp-catalog.json`, junto a este archivo

## Índice

| Tool | Grupo | Skills | Resumen |
| --- | --- | --- | --- |
| [`connect_source`](#connect_source) | connect | ✓ | Get the OAuth authorization URL to connect or reconnect a data source. |
| [`dashboard_facebook_data`](#dashboard_facebook_data) | dashboard |  | Loads the Facebook section of the marketing dashboard for one Facebook Page. Daily datasets of periods over 28 days are fetched in 28-day windows, each with its is_from_ads breakdown call, returned in calls. Internal data tool of the marketing dashboard interface; call marketing_dashboard instead. date_from and date_to are the current period (at most 180 days); the previous period and the 7/30-day windows are derived from them. Returns {datasets: {id: {answer, calls?} \| {error}}}. |
| [`dashboard_ga4_data`](#dashboard_ga4_data) | dashboard |  | Loads the Web (Google Analytics 4) section of the marketing dashboard for one GA4 property. Internal data tool of the marketing dashboard interface; call marketing_dashboard instead. date_from and date_to are the current period (at most 180 days); the previous period and the 7/30-day windows are derived from them. Returns {datasets: {id: {answer, calls?} \| {error}}}. |
| [`dashboard_instagram_data`](#dashboard_instagram_data) | dashboard |  | Loads the Instagram section of the marketing dashboard for one Instagram Business account. Daily datasets of periods over 28 days are fetched in 28-day windows, each with its follow_type breakdown call, returned in calls. Internal data tool of the marketing dashboard interface; call marketing_dashboard instead. date_from and date_to are the current period (at most 180 days); the previous period and the 7/30-day windows are derived from them. Returns {datasets: {id: {answer, calls?} \| {error}}}. |
| [`dashboard_meta_ads_data`](#dashboard_meta_ads_data) | dashboard |  | Loads the Meta Ads sections (Performance, Awareness, Creatives) of the marketing dashboard for one or more ad accounts (ids with or without act_). Internal data tool of the marketing dashboard interface; call marketing_dashboard instead. date_from and date_to are the current period (at most 180 days); the previous period and the 7/30-day windows are derived from them. Returns {datasets: {id: {answer, calls?} \| {error}}}. |
| [`ga4_list_properties`](#ga4_list_properties) | ga4 | ✓ | List the Google Analytics 4 properties the user can access. |
| [`ga4_report`](#ga4_report) | ga4 | ✓ | Run a Google Analytics 4 standard report: metrics broken down by |
| [`google_ads_describe_resource`](#google_ads_describe_resource) | google_ads | ✓ | Describe one GAQL resource before querying it with google_ads_search. |
| [`google_ads_list_customers`](#google_ads_list_customers) | google_ads | ✓ | List the Google Ads customer accounts the user can access. |
| [`google_ads_list_resources`](#google_ads_list_resources) | google_ads | ✓ | List the GAQL resources that can be used as `resource` (the FROM clause) |
| [`google_ads_search`](#google_ads_search) | google_ads | ✓ | Run a Google Ads GAQL query (SELECT fields FROM resource WHERE conditions |
| [`instagram_insights`](#instagram_insights) | instagram | ✓ | Get organic insights of an Instagram Business account for a date range. |
| [`instagram_list_accounts`](#instagram_list_accounts) | instagram | ✓ | List the Instagram Business accounts the user can access. |
| [`instagram_media`](#instagram_media) | instagram | ✓ | List the posts or stories an Instagram Business account published in a date range, |
| [`instagram_profile`](#instagram_profile) | instagram | ✓ | Read fields of an Instagram Business account (profile data, not metrics over time). |
| [`live_dashboard`](#live_dashboard) | live |  | Open the user's live dashboard: a single, persistent dashboard per user that is built and changed from the chat with `update_dashboard`, and shown as an interactive panel where the client supports it. Use it when the user wants to see their dashboard, or before changing it to know its current components. The first time, it is created with default components for each connected source that has a single account (Meta Ads, Google Analytics 4, Instagram, Facebook Page). |
| [`live_dashboard_data`](#live_dashboard_data) | live |  | Internal data tool of the live dashboard interface; call live_dashboard instead. Runs the queries of the stored dashboard (all components, or component_ids) with its period and returns {version, dates, components: {id: {rows, columns, cut, warnings, previous?} \| {error}}}. version is the one the interface shows; the result always uses the stored version. |
| [`live_dashboard_version`](#live_dashboard_version) | live |  | Internal tool of the live dashboard interface: returns {version} of the stored dashboard (0 if there is none) without running queries. |
| [`marketing_dashboard`](#marketing_dashboard) | marketing | ✓ | Open the interactive marketing dashboard (Meta Ads, Instagram, Facebook Page and Google Analytics 4) with 8 tabs: Summary, Meta · Performance, Meta · Awareness, Meta · Creatives, Instagram, Facebook, Web and Sources & method. Each tab compares the period with the previous one of the same length, with prioritized alerts, best and worst items and charts. Use it when the user asks for a marketing dashboard, report or panel of their ads, Instagram, Facebook Page or website. |
| [`meta_ads_by_account`](#meta_ads_by_account) | meta |  | List the ads of a Meta Ads ad account. |
| [`meta_ads_by_adset`](#meta_ads_by_adset) | meta |  | List the ads of a Meta Ads ad set. |
| [`meta_ads_by_campaign`](#meta_ads_by_campaign) | meta |  | List the ads of a Meta Ads campaign. |
| [`meta_adsets_by_account`](#meta_adsets_by_account) | meta |  | List the ad sets of a Meta Ads ad account. |
| [`meta_adsets_by_campaign`](#meta_adsets_by_campaign) | meta |  | List the ad sets of a Meta Ads campaign. |
| [`meta_campaigns_by_account`](#meta_campaigns_by_account) | meta |  | List the campaigns of a Meta Ads ad account. |
| [`meta_insights`](#meta_insights) | meta | ✓ | Run a Meta Ads Insights query and return one flat row per object (and per |
| [`meta_list_accounts`](#meta_list_accounts) | meta | ✓ | List the Meta Ads ad accounts the user can access. |
| [`page_info`](#page_info) | page | ✓ | Read fields of a Facebook Page (page data, not metrics over time). |
| [`page_insights`](#page_insights) | page | ✓ | Get organic insights of a Facebook Page for a date range. |
| [`page_list`](#page_list) | page | ✓ | List the Facebook pages the user manages. |
| [`page_posts`](#page_posts) | page | ✓ | List the posts a Facebook Page published in a date range, optionally with |
| [`search_console_list_sites`](#search_console_list_sites) | search_console | ✓ | List the Google Search Console properties the user has verified access to. |
| [`search_console_query`](#search_console_query) | search_console | ✓ | Query Google Search Console organic search performance for a property: |
| [`update_dashboard`](#update_dashboard) | update |  | Change the user's live dashboard (the one `live_dashboard` opens). Send 1 to 10 operations; they are applied in order and atomically (if one fails nothing is saved and the error names it), and the new version is shown to the user. Pass base_version only to apply the change if the dashboard is still at that version; without it the change applies to the latest version. |

## connect

### `connect_source`

**Título:** Connect data source  
**Usada por las skills:** sí

Get the OAuth authorization URL to connect or reconnect a data source.

Returns a URL that the user must open in their browser to authorize access.
After authorization, they can retry the data tool that failed.

Args:
    connector_type: One of: meta_ads, facebook_pages, instagram_business_account,
                    google_ads, google_analytics_4, google_search_console.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `connector_type` | string | sí |  |

**Salida estructurada:** ninguno.

## dashboard

### `dashboard_facebook_data`

**Título:** Marketing dashboard: Facebook data  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

Loads the Facebook section of the marketing dashboard for one Facebook Page. Daily datasets of periods over 28 days are fetched in 28-day windows, each with its is_from_ads breakdown call, returned in calls. Internal data tool of the marketing dashboard interface; call marketing_dashboard instead. date_from and date_to are the current period (at most 180 days); the previous period and the 7/30-day windows are derived from them. Returns {datasets: {id: {answer, calls?} | {error}}}.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `page_id` | string | sí |  |
| `date_from` | string | sí | YYYY-MM-DD<br>patrón: `^\d{4}-\d{2}-\d{2}$` |
| `date_to` | string | sí | YYYY-MM-DD<br>patrón: `^\d{4}-\d{2}-\d{2}$` |

**Salida estructurada:** ninguno.

### `dashboard_ga4_data`

**Título:** Marketing dashboard: GA4 data  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

Loads the Web (Google Analytics 4) section of the marketing dashboard for one GA4 property. Internal data tool of the marketing dashboard interface; call marketing_dashboard instead. date_from and date_to are the current period (at most 180 days); the previous period and the 7/30-day windows are derived from them. Returns {datasets: {id: {answer, calls?} | {error}}}.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `property_id` | string | sí |  |
| `date_from` | string | sí | YYYY-MM-DD<br>patrón: `^\d{4}-\d{2}-\d{2}$` |
| `date_to` | string | sí | YYYY-MM-DD<br>patrón: `^\d{4}-\d{2}-\d{2}$` |

**Salida estructurada:** ninguno.

### `dashboard_instagram_data`

**Título:** Marketing dashboard: Instagram data  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

Loads the Instagram section of the marketing dashboard for one Instagram Business account. Daily datasets of periods over 28 days are fetched in 28-day windows, each with its follow_type breakdown call, returned in calls. Internal data tool of the marketing dashboard interface; call marketing_dashboard instead. date_from and date_to are the current period (at most 180 days); the previous period and the 7/30-day windows are derived from them. Returns {datasets: {id: {answer, calls?} | {error}}}.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `ig_id` | string | sí |  |
| `date_from` | string | sí | YYYY-MM-DD<br>patrón: `^\d{4}-\d{2}-\d{2}$` |
| `date_to` | string | sí | YYYY-MM-DD<br>patrón: `^\d{4}-\d{2}-\d{2}$` |

**Salida estructurada:** ninguno.

### `dashboard_meta_ads_data`

**Título:** Marketing dashboard: Meta Ads data  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

Loads the Meta Ads sections (Performance, Awareness, Creatives) of the marketing dashboard for one or more ad accounts (ids with or without act_). Internal data tool of the marketing dashboard interface; call marketing_dashboard instead. date_from and date_to are the current period (at most 180 days); the previous period and the 7/30-day windows are derived from them. Returns {datasets: {id: {answer, calls?} | {error}}}.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `account_ids` | array<string> | sí |  |
| `date_from` | string | sí | YYYY-MM-DD<br>patrón: `^\d{4}-\d{2}-\d{2}$` |
| `date_to` | string | sí | YYYY-MM-DD<br>patrón: `^\d{4}-\d{2}-\d{2}$` |

**Salida estructurada:** ninguno.

## ga4

### `ga4_list_properties`

**Título:** Google Analytics 4 properties  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the Google Analytics 4 properties the user can access.

Returns a flat list with one item per property: id (numeric, the value
ga4_report expects in property_id), name, account_id and account_name.
Returns an empty list if the user has no properties.

**Parámetros:** ninguno.

**Salida estructurada:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `result` | array<object> | sí |  |

### `ga4_report`

**Título:** Google Analytics 4 report  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Run a Google Analytics 4 standard report: metrics broken down by
dimensions over a date range.

Returns row_count, dimension_headers, metric_headers and rows; each row has
a "dimensions" and a "metrics" dict keyed by name, with values as strings.
The date dimension is returned as YYYYMMDD.

Args:
    property_id: GA4 property ID, numeric without the 'properties/' prefix
        (the id from ga4_list_properties).
    dimensions: Dimension names (camelCase API names). Can be empty for
        property totals.
    metrics: Metric names (camelCase API names), at least one.
    date_from: Start date: YYYY-MM-DD, or relative: today, yesterday,
        NdaysAgo (e.g. 30daysAgo). Relative dates use the property's
        time zone.
    date_to: End date, same formats (e.g. yesterday).
    limit: Maximum rows (default 10000).

Common dimensions:
  date, sessionDefaultChannelGroup, sessionSource, sessionMedium,
  sessionCampaignName, country, city, deviceCategory, pagePath,
  pageTitle, landingPage, eventName, newVsReturning.

Common metrics:
  sessions, totalUsers, newUsers, activeUsers, screenPageViews,
  engagedSessions, engagementRate, averageSessionDuration, bounceRate,
  eventCount, keyEvents, totalRevenue.

Custom dimensions and metrics use their scope prefix, e.g.
customEvent:<parameter_name> or customUser:<property_name>. An unknown or
misspelled name is rejected with GA4's suggestion ("Did you mean ...?").

Example (sessions and users by channel, last 30 days):
  dimensions=["sessionDefaultChannelGroup"],
  metrics=["sessions", "totalUsers"],
  date_from="30daysAgo", date_to="yesterday"

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `property_id` | string | sí |  |
| `dimensions` | array<string> | sí |  |
| `metrics` | array<string> | sí |  |
| `date_from` | string | sí |  |
| `date_to` | string | sí |  |
| `limit` | integer | no | por defecto: `10000` |

**Salida estructurada:** ninguno.

## google_ads

### `google_ads_describe_resource`

**Título:** Google Ads GAQL resource description  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Describe one GAQL resource before querying it with google_ads_search.

Returns its selectable attributes (type, enum values, and filterable or
sortable when false), its attributed resources (whose fields can also be
selected from it), the compatible segments with their type and enum
values, and the names of the compatible metrics. Works without a Google
Ads connection.

Args:
    resource: GAQL resource name, e.g. "campaign" or "keyword_view"
        (see google_ads_list_resources).

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `resource` | string | sí |  |

**Salida estructurada:** ninguno.

### `google_ads_list_customers`

**Título:** Google Ads accounts  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the Google Ads customer accounts the user can access.

Returns one item per customer: id (digits only, the value
google_ads_search expects in customer_id), name, currency_code, time_zone
and is_manager. Metadata fields are null when they could not be read.
Returns an empty list if the user has no accessible customers.

**Parámetros:** ninguno.

**Salida estructurada:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `result` | array<object> | sí |  |

### `google_ads_list_resources`

**Título:** Google Ads GAQL resources  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the GAQL resources that can be used as `resource` (the FROM clause)
in google_ads_search.

Each item has the resource name and `reporting`, which is true only when
the resource accepts metrics. Use google_ads_describe_resource to see the
fields, segments and metrics of one resource. Works without a Google Ads
connection.

**Parámetros:** ninguno.

**Salida estructurada:** ninguno.

### `google_ads_search`

**Título:** Google Ads GAQL query  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Run a Google Ads GAQL query (SELECT fields FROM resource WHERE conditions
ORDER BY orderings LIMIT limit) and return one flat dict per row, keyed by
field path.

Workflow:
  1. google_ads_list_customers gives the customer_id.
  2. google_ads_list_resources lists the resources (reporting=true means it
     accepts metrics).
  3. google_ads_describe_resource(resource=...) gives the exact fields,
     segments and metrics that can be combined with that resource.
Do not guess field names: the query is checked against the GAQL catalog
before it reaches Google Ads, and unknown or incompatible names are
rejected with suggestions.

Args:
    customer_id: Google Ads customer ID, 10 digits without hyphens
        (e.g. "6351833939").
    fields: Field paths to SELECT: '<resource>.<name>', fields of an
        attributed resource (e.g. 'campaign.name' from ad_group),
        'segments.<name>' and 'metrics.<name>'.
    resource: GAQL resource for the FROM clause (e.g. "campaign").
    conditions: WHERE conditions, joined with AND. Each one starts with a
        field path, e.g. "campaign.status = 'ENABLED'".
    orderings: ORDER BY clauses, e.g. "metrics.clicks DESC".
    limit: Maximum number of rows.

Common reporting resources:
  customer (account totals), campaign, ad_group, ad_group_ad (ads),
  keyword_view (keywords), search_term_view (search terms),
  geographic_view, age_range_view, gender_view, campaign_budget.

Common metrics:
  metrics.impressions, metrics.clicks, metrics.ctr, metrics.average_cpc,
  metrics.cost_micros, metrics.conversions, metrics.conversions_value,
  metrics.cost_per_conversion, metrics.all_conversions,
  metrics.search_impression_share.
  Values ending in _micros, and average_cpc and cost_per_conversion, are in
  millionths of the account currency: divide by 1,000,000.

Dates:
  - Filter with segments.date even when it is not selected:
    "segments.date DURING LAST_30_DAYS" (also TODAY, YESTERDAY,
    LAST_7_DAYS, LAST_14_DAYS, THIS_MONTH, LAST_MONTH) or
    "segments.date BETWEEN '2025-01-01' AND '2025-01-31'" (YYYY-MM-DD).
  - Without a date condition, metrics cover the resource's whole lifetime.
  - Selecting a segment (segments.date, segments.device, ...) splits the
    rows by its values; select segments.date for a daily series.

Example (clicks and cost per enabled campaign, last 30 days):
  resource="campaign",
  fields=["campaign.id", "campaign.name", "metrics.clicks", "metrics.cost_micros"],
  conditions=["campaign.status = 'ENABLED'", "segments.date DURING LAST_30_DAYS"],
  orderings=["metrics.cost_micros DESC"], limit=50

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `customer_id` | string | sí |  |
| `fields` | array<string> | sí |  |
| `resource` | string | sí |  |
| `conditions` | array<string> \| null | no | por defecto: `null` |
| `orderings` | array<string> \| null | no | por defecto: `null` |
| `limit` | integer \| null | no | por defecto: `null` |

**Salida estructurada:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `result` | array<object> | sí |  |

## instagram

### `instagram_insights`

**Título:** Instagram organic insights  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Get organic insights of an Instagram Business account for a date range.

Args:
    ig_id: Instagram Business account ID (the id returned by instagram_list_accounts).
    metrics: Account metric names, e.g. ["reach", "views", "total_interactions"].
        Time series: reach, follower_count (follower_count only covers the last 30 days).
        Per-day totals: total_interactions, likes, comments, shares, saves, views,
        accounts_engaged, profile_links_taps, follows_and_unfollows, replies, reposts.
    granularity: "day" for one row per day, or "total" for the aggregate of the
        whole period as computed by Meta.
    date_from: Start date YYYY-MM-DD.
    date_to: End date YYYY-MM-DD.
    breakdown: Optional breakdown dimension, e.g. "follow_type" (followers vs
        non-followers) or "media_product_type".

IMPORTANT — unique-person metrics: "reach" and "accounts_engaged" count distinct
people per day. Do NOT sum daily values across days; that double-counts people
who appear on several days. For deduplicated reach over a period, use
granularity="total".

Returns:
    Dict with keys:
      rows: Long-format rows {date?, metric, breakdown?, value}. Rows have no
            date when granularity is "total".
      columns: Column names.
      cut: Always false.
      warnings: Metrics or days Meta did not return, if any.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `ig_id` | string | sí |  |
| `metrics` | array<string> | sí |  |
| `granularity` | string | sí | valores: `day`, `total` |
| `date_from` | string | sí |  |
| `date_to` | string | sí |  |
| `breakdown` | string \| null | no | por defecto: `null` |

**Salida estructurada:** ninguno.

### `instagram_list_accounts`

**Título:** Instagram Business accounts  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the Instagram Business accounts the user can access.

Returns one item per account: id (the value the instagram_* tools expect in
ig_id), name, username, page_id and page_name (the linked Facebook page) and
access_status ("full", or "limited" when no page token could be obtained).
Returns an empty list if the user has no Instagram Business accounts.

**Parámetros:** ninguno.

**Salida estructurada:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `result` | array<object> | sí |  |

### `instagram_media`

**Título:** Instagram media  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the posts or stories an Instagram Business account published in a date range,
optionally with per-item metrics.

Args:
    ig_id: Instagram Business account ID (the id returned by instagram_list_accounts).
    date_from: Start date YYYY-MM-DD (by publication time).
    date_to: End date YYYY-MM-DD.
    edge: "media" for feed posts and reels (default) or "stories" for stories
        (Meta only keeps stories for 24 hours).
    fields: Graph API fields per item. Default: id, timestamp, media_type,
        media_product_type, caption, permalink. Other examples: like_count,
        comments_count, media_url.
    insight_metrics: Per-item metrics joined as columns. Default: reach, views,
        likes, comments, shares, saved, total_interactions. Pass an explicit list
        to override. Items whose metrics Meta no longer returns (e.g. expired
        stories) get null.
    breakdown: Optional breakdown for insight_metrics, e.g. "is_from_ads" to split
        each metric into _organic and _paid columns.
    limit: Maximum number of items to return (1-500, default 100).

Returns:
    Dict with keys:
      rows: One flat row per item with its fields and metric columns.
      columns: Column names.
      cut: True if the range has more items than 'limit'.
      warnings: Notices, including a truncation notice when cut is true.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `ig_id` | string | sí |  |
| `date_from` | string | sí |  |
| `date_to` | string | sí |  |
| `edge` | string | no | valores: `media`, `stories`; por defecto: `"media"` |
| `fields` | array<string> \| null | no | por defecto: `null` |
| `insight_metrics` | array<string> \| null | no | por defecto: `["reach", "views", "likes", "comments", "shares", "saved", "total_interactions"]` |
| `breakdown` | string \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `500`; por defecto: `100` |

**Salida estructurada:** ninguno.

### `instagram_profile`

**Título:** Instagram account profile  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Read fields of an Instagram Business account (profile data, not metrics over time).

Args:
    ig_id: Instagram Business account ID (the id returned by instagram_list_accounts).
    fields: Graph API fields of the IG User object to return. Default: username,
        name, followers_count, follows_count, media_count. Other examples:
        biography, website, profile_picture_url.

Returns:
    Dict with keys:
      rows: One row with exactly the requested fields.
      columns: The field names.
      cut: Always false.
      warnings: List of notices (empty when none).

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `ig_id` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |

**Salida estructurada:** ninguno.

## live

### `live_dashboard`

**Título:** Live dashboard  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

Open the user's live dashboard: a single, persistent dashboard per user that is built and changed from the chat with `update_dashboard`, and shown as an interactive panel where the client supports it. Use it when the user wants to see their dashboard, or before changing it to know its current components. The first time, it is created with default components for each connected source that has a single account (Meta Ads, Google Analytics 4, Instagram, Facebook Page).

The result has the dashboard document (title, version, filters, components with their queries; never data rows), the resolved dates of the period and the previous period, and the state of each source: pending sources list their accounts (ask the user with names, then use the seed_source operation of `update_dashboard`); not connected sources carry their reconnect message (`connect_source`). Clients without interactive UI get a text with the exact tool call behind each component.

**Parámetros:** ninguno.

### `live_dashboard_data`

**Título:** Live dashboard: data  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

Internal data tool of the live dashboard interface; call live_dashboard instead. Runs the queries of the stored dashboard (all components, or component_ids) with its period and returns {version, dates, components: {id: {rows, columns, cut, warnings, previous?} | {error}}}. version is the one the interface shows; the result always uses the stored version.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `version` | integer \| null | no | mín: `0`; por defecto: `null` |
| `component_ids` | array<string> \| null | no | por defecto: `null` |

**Salida estructurada:** ninguno.

### `live_dashboard_version`

**Título:** Live dashboard: version  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

Internal tool of the live dashboard interface: returns {version} of the stored dashboard (0 if there is none) without running queries.

**Parámetros:** ninguno.

**Salida estructurada:** ninguno.

## marketing

### `marketing_dashboard`

**Título:** Marketing dashboard  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Open the interactive marketing dashboard (Meta Ads, Instagram, Facebook Page and Google Analytics 4) with 8 tabs: Summary, Meta · Performance, Meta · Awareness, Meta · Creatives, Instagram, Facebook, Web and Sources & method. Each tab compares the period with the previous one of the same length, with prioritized alerts, best and worst items and charts. Use it when the user asks for a marketing dashboard, report or panel of their ads, Instagram, Facebook Page or website.

Choosing accounts: every account parameter is optional. When the user has a single account of a type it is used automatically. When there are several and none is given, that source is returned as pending with its options: ask the user with a multiple-choice question that shows names, never ids, then call this tool again with the chosen ids (from `meta_list_accounts`, `instagram_list_accounts`, `page_list` and `ga4_list_properties`). Several Meta ad accounts can be combined. If a source is not connected, say so with its reconnect message (`connect_source`) and continue with the rest. Propose the brand name from the accounts if the user has not given one. The user can also change accounts and the period inside the dashboard.

Clients without interactive UI get a text summary with the accounts, the dates and which tools to query for each area.

Reading the numbers: reach and accounts engaged count distinct people, so they are not added across days, campaigns or accounts (frequency = impressions / reach of the same set); views, interactions, clicks, spend and conversions are added. Meta campaigns are compared within their type (Messages, Web sales, Traffic, Awareness) by their own result and cost per result. Hook rate = 3-second video plays / impressions; retention = ThruPlays / 3-second plays. New Instagram followers exist only for the last 30 days. Facebook Page views replaced impressions in November 2025. In GA4, a sharp drop in the last funnel step points to a payment or purchase-tracking problem, and sales attributed to a payment domain hide the real channel. Alert priority: High (costs money or breaks measurement), Medium, Low, Opportunity.

When the dashboard asks for a reading of a tab, write 4 to 7 points in the user's language, each starting with a bold one-sentence conclusion followed by the number or example behind it and what to do. Use real names, only what the data says (mark hypotheses as such), money and measurement problems first, and do not repeat the tab's automatic alerts. For the Summary, write a plan of 4 to 6 ordered steps.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `meta_account_ids` | array<string> \| null | no | por defecto: `null` |
| `page_id` | string \| null | no | por defecto: `null` |
| `ig_id` | string \| null | no | por defecto: `null` |
| `ga4_property_id` | string \| null | no | por defecto: `null` |
| `brand` | string \| null | no | por defecto: `null` |
| `period` | string | no | valores: `last_15d`, `last_30d`, `last_90d`, `last_180d`; por defecto: `"last_15d"` |

## meta

### `meta_ads_by_account`

**Título:** Meta Ads ads by account  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

List the ads of a Meta Ads ad account.

Args:
    account_id: Ad account ID, with or without the 'act_' prefix (the id returned by meta_list_accounts).
    fields: Graph API ad fields to return. Default: id, name, status,
        effective_status, adset_id, campaign_id, creative, created_time,
        updated_time.
    limit: Maximum number of ads to return (1-200, default 100).

Returns:
    Dict with keys:
      data: List of ads.
      cut: True if the account has more ads than 'limit'. List by campaign
           (meta_ads_by_campaign) or ad set (meta_ads_by_adset) to narrow it.
      warning: Present only when cut is true.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `account_id` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `200`; por defecto: `100` |

**Salida estructurada:** ninguno.

### `meta_ads_by_adset`

**Título:** Meta Ads ads by ad set  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

List the ads of a Meta Ads ad set.

Args:
    adset_id: Ad set ID (the id returned by meta_adsets_by_account or meta_adsets_by_campaign).
    fields: Graph API ad fields to return. Default: id, name, status,
        effective_status, adset_id, campaign_id, creative, created_time,
        updated_time.
    limit: Maximum number of ads to return (1-200, default 100).

Returns:
    Dict with keys:
      data: List of ads.
      cut: True if the ad set has more ads than 'limit'.
      warning: Present only when cut is true.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `adset_id` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `200`; por defecto: `100` |

**Salida estructurada:** ninguno.

### `meta_ads_by_campaign`

**Título:** Meta Ads ads by campaign  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

List the ads of a Meta Ads campaign.

Args:
    campaign_id: Campaign ID (the id returned by meta_campaigns_by_account).
    fields: Graph API ad fields to return. Default: id, name, status,
        effective_status, adset_id, campaign_id, creative, created_time,
        updated_time.
    limit: Maximum number of ads to return (1-200, default 100).

Returns:
    Dict with keys:
      data: List of ads.
      cut: True if the campaign has more ads than 'limit'. List by ad set
           (meta_ads_by_adset) to narrow it.
      warning: Present only when cut is true.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `campaign_id` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `200`; por defecto: `100` |

**Salida estructurada:** ninguno.

### `meta_adsets_by_account`

**Título:** Meta Ads ad sets by account  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

List the ad sets of a Meta Ads ad account.

Args:
    account_id: Ad account ID, with or without the 'act_' prefix (the id returned by meta_list_accounts).
    fields: Graph API ad set fields to return. Default: id, name, status,
        effective_status, campaign_id, optimization_goal, start_time,
        created_time, updated_time.
    limit: Maximum number of ad sets to return (1-200, default 100).

Returns:
    Dict with keys:
      data: List of ad sets. Each id is accepted as adset_id by meta_ads_by_adset.
      cut: True if the account has more ad sets than 'limit'.
      warning: Present only when cut is true.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `account_id` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `200`; por defecto: `100` |

**Salida estructurada:** ninguno.

### `meta_adsets_by_campaign`

**Título:** Meta Ads ad sets by campaign  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

List the ad sets of a Meta Ads campaign.

Args:
    campaign_id: Campaign ID (the id returned by meta_campaigns_by_account).
    fields: Graph API ad set fields to return. Default: id, name, status,
        effective_status, campaign_id, optimization_goal, start_time,
        created_time, updated_time.
    limit: Maximum number of ad sets to return (1-200, default 100).

Returns:
    Dict with keys:
      data: List of ad sets. Each id is accepted as adset_id by meta_ads_by_adset.
      cut: True if the campaign has more ad sets than 'limit'.
      warning: Present only when cut is true.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `campaign_id` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `200`; por defecto: `100` |

**Salida estructurada:** ninguno.

### `meta_campaigns_by_account`

**Título:** Meta Ads campaigns by account  
**Anotaciones:** solo lectura  
**Usada por las skills:** no

List the campaigns of a Meta Ads ad account.

Args:
    account_id: Ad account ID, with or without the 'act_' prefix (the id returned by meta_list_accounts).
    fields: Graph API campaign fields to return. Default: id, name, status,
        effective_status, objective, bid_strategy, start_time, stop_time,
        created_time, updated_time.
    limit: Maximum number of campaigns to return (1-200, default 100).

Returns:
    Dict with keys:
      data: List of campaigns. Each id is accepted as campaign_id by
            meta_adsets_by_campaign and meta_ads_by_campaign.
      cut: True if the account has more campaigns than 'limit'.
      warning: Present only when cut is true.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `account_id` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `200`; por defecto: `100` |

**Salida estructurada:** ninguno.

### `meta_insights`

**Título:** Meta Ads Insights query  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Run a Meta Ads Insights query and return one flat row per object (and per
time period or breakdown value).

Workflow:
  1. meta_list_accounts gives the account id, its currency and its time zone.
     Every monetary value (spend, action_values_*, cpc, cpm...) is in the
     account currency; you can also add "account_currency" to fields.
  2. meta_campaigns_by_account gives each campaign's objective and id.
  3. meta_insights with the level and fields you need. Use campaign_ids to
     focus on the campaigns that matter (e.g. those with most spend).

Args:
    account_ids: List of ad account IDs (with or without 'act_' prefix).
    fields: Insight fields to retrieve, e.g. ["campaign_name", "spend",
        "impressions", "clicks", "actions", "action_values"].
    level: Aggregation level: "account", "campaign" (default), "adset" or "ad".
    date_from: Start date YYYY-MM-DD (default: 28 days ago).
    date_to: End date YYYY-MM-DD (default: today).
    time_increment: Row granularity: "1" (daily), "7" (weekly), "monthly" or
        "all_days" (whole period, the default).
    breakdowns: Optional breakdown dimensions, e.g. ["age", "gender"].
    filters: Optional list of filter dicts with keys field, operator, value,
        e.g. {"field": "ad.effective_status", "operator": "IN", "value": ["ACTIVE"]}.
    limit: Maximum number of rows to return (default 1000).
    include_creative: If True (and level="ad"), adds a "creatives" object keyed by
        ad_id with body (first 200 characters), title, call_to_action_type and
        media_type. Rows keep ad_id and have no creative fields.
    action_attribution_windows: Optional attribution windows for action metrics
        (e.g. ["7d_click", "1d_view"]). When omitted, Meta uses the account's
        default attribution setting.
    action_types: Meta action types returned in actions, action_values and the
        other per-action fields (cost_per_action_type...). Default:
        omni_purchase, omni_add_to_cart, omni_initiated_checkout,
        omni_view_content, lead, link_click, landing_page_view, video_view,
        post_engagement. The omni_*
        types are the ones Ads Manager shows (web + app + offline). Use ["all"]
        to see every action type the account returns.
    campaign_ids: Optional list of campaign IDs. Limits the query to those
        campaigns; combined with filters.

Common fields:
  Delivery: spend, impressions, reach, frequency, cpm
  Link clicks: inline_link_clicks, inline_link_click_ctr, cost_per_inline_link_click, outbound_clicks
  All clicks: clicks, ctr, cpc
  Conversions: actions, action_values, cost_per_action_type, purchase_roas, conversions
  Video: video_thruplay_watched_actions, video_p25_watched_actions, video_p50_watched_actions, video_p75_watched_actions, video_p100_watched_actions, video_avg_time_watched_actions

Clicks: clicks, ctr and cpc count every click (all), including reactions,
comments, profile and "see more" clicks. When the user asks for CTR or CPC,
report inline_link_click_ctr and cost_per_inline_link_click, which match the
link-click columns of Ads Manager.

Which action to read for each campaign objective:
  OUTCOME_SALES -> omni_purchase (count) and action_values_omni_purchase (revenue)
  OUTCOME_LEADS -> lead
  OUTCOME_TRAFFIC -> link_click or landing_page_view
  OUTCOME_ENGAGEMENT -> post_engagement or video_view
  OUTCOME_AWARENESS -> reach and impressions (plus video_view for video ads)

Action fields: only actions and action_values become columns, actions_<type>
(count) and action_values_<type> (value in the account currency), as numbers.
cost_per_action_type, purchase_roas, conversions, outbound_clicks and the
video_*_actions fields arrive as
lists of {"action_type", "value"} with value as text, e.g.
purchase_roas: [{"action_type": "omni_purchase", "value": "4.2"}].
action_types filters these lists too: outbound_clicks (type outbound_click)
and custom conversions are outside the default set, so request their types
in action_types or use ["all"].

Breakdowns:
  Demographics: age, gender (alone or together)
  Geography: country, region (one at a time)
  Placement: publisher_platform, platform_position, impression_device (platform_position needs publisher_platform)
  Device: device_platform (alone)
Do not mix groups (e.g. age with country). Meta rejects unsupported
combinations and the tool returns its "Meta API error: ..." message.

IMPORTANT: reach and frequency count unique people. Do NOT sum or average
them across rows (campaigns, ads or days). For the total reach of a period,
query level="account" (or the parent object) with time_increment="all_days".
Ratios (ctr, cpc, cpm) must also be recomputed from totals, not summed.

Returns:
    Dict with keys:
      rows: List of flat row dicts. Keys with no value are omitted.
      columns: Every column present in at least one row.
      cut: True if rows were dropped because of 'limit' or the response size limit.
      warning: Present only when cut is true; says how to narrow the query.
      creatives: Present only with include_creative=True and level="ad".

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `account_ids` | array<string> | sí |  |
| `fields` | array<string> | sí |  |
| `level` | string \| null | no | por defecto: `null` |
| `date_from` | string \| null | no | por defecto: `null` |
| `date_to` | string \| null | no | por defecto: `null` |
| `time_increment` | string \| null | no | por defecto: `null` |
| `breakdowns` | array<string> \| null | no | por defecto: `null` |
| `filters` | array<object> \| null | no | por defecto: `null` |
| `limit` | integer | no | por defecto: `1000` |
| `include_creative` | boolean | no | por defecto: `false` |
| `action_attribution_windows` | array<string> \| null | no | por defecto: `null` |
| `action_types` | array<string> \| null | no | por defecto: `null` |
| `campaign_ids` | array<string> \| null | no | por defecto: `null` |

**Salida estructurada:** ninguno.

### `meta_list_accounts`

**Título:** Meta Ads ad accounts  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the Meta Ads ad accounts the user can access.

Returns one item per ad account: id (without the 'act_' prefix, accepted by
meta_insights in account_ids), name, account_status (Meta's numeric
status code, 1 = active), currency (ISO 4217 code of the account currency,
e.g. "EUR"; every monetary value of meta_insights for this account is in it)
and timezone_name (IANA time zone of the account, e.g. "Europe/Madrid"; daily
rows of meta_insights follow it). currency and timezone_name are null when
Meta does not return them. Returns an empty list if the user has no ad accounts.

**Parámetros:** ninguno.

**Salida estructurada:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `result` | array<object> | sí |  |

## page

### `page_info`

**Título:** Facebook Page info  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Read fields of a Facebook Page (page data, not metrics over time).

Args:
    page_id: Facebook Page ID (the id returned by page_list).
    fields: Graph API fields of the Page object to return. Default: id, name,
        category, followers_count, link. Other examples: about, website, username.

Returns:
    Dict with keys:
      rows: One row with exactly the requested fields.
      columns: The field names.
      cut: Always false.
      warnings: List of notices (empty when none).

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `page_id` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |

**Salida estructurada:** ninguno.

### `page_insights`

**Título:** Facebook Page organic insights  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Get organic insights of a Facebook Page for a date range.

Args:
    page_id: Facebook Page ID (the id returned by page_list).
    metrics: Page metric names, e.g. ["page_media_view", "page_post_engagements"].
        Views: page_media_view, page_total_media_view_unique (unique people).
        Engagement: page_post_engagements, page_total_actions,
        page_actions_post_reactions_total, page_views_total.
        Followers: page_follows, page_daily_follows, page_daily_follows_unique,
        page_daily_unfollows, page_daily_unfollows_unique.
        Video: page_video_views, page_video_views_paid, page_video_views_organic,
        page_video_complete_views_30s, page_video_view_time.
        page_impressions* and page_fans* were retired by Meta in November 2025.
    granularity: "day" for one row per day, or "total" for the aggregate of the
        whole period.
    date_from: Start date YYYY-MM-DD.
    date_to: End date YYYY-MM-DD.
    breakdown: Optional breakdown dimension, e.g. "is_from_ads" (paid vs organic)
        or "is_from_followers", supported by page_media_view.

IMPORTANT — page_total_media_view_unique counts distinct people per day. Do NOT
sum its daily values across days.

Returns:
    Dict with keys:
      rows: Long-format rows {date?, metric, breakdown?, value}. Rows have no
            date when granularity is "total".
      columns: Column names.
      cut: Always false.
      warnings: Metrics or days Meta did not return, if any.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `page_id` | string | sí |  |
| `metrics` | array<string> | sí |  |
| `granularity` | string | sí | valores: `day`, `total` |
| `date_from` | string | sí |  |
| `date_to` | string | sí |  |
| `breakdown` | string \| null | no | por defecto: `null` |

**Salida estructurada:** ninguno.

### `page_list`

**Título:** Facebook Pages  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the Facebook pages the user manages.

Returns one item per page: id (the value page_info, page_insights and
page_posts expect in page_id), name and tasks (what the user can do on the page).
Returns an empty list if the user manages no pages.

**Parámetros:** ninguno.

**Salida estructurada:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `result` | array<object> | sí |  |

### `page_posts`

**Título:** Facebook Page posts  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the posts a Facebook Page published in a date range, optionally with
per-post metrics.

Args:
    page_id: Facebook Page ID (the id returned by page_list).
    date_from: Start date YYYY-MM-DD (by creation time).
    date_to: End date YYYY-MM-DD.
    fields: Graph API fields per post. Default: id, created_time, message,
        permalink_url. Field expressions are supported, e.g.
        "reactions.summary(total_count)", "comments.summary(total_count)", "shares".
    insight_metrics: Optional per-post metrics joined as columns, e.g.
        ["post_media_view", "post_total_media_view_unique", "post_clicks",
        "post_reactions_by_type_total", "post_video_views"].
    breakdown: Optional breakdown for insight_metrics, e.g. "is_from_ads" to split
        each metric into _organic and _paid columns.
    limit: Maximum number of posts to return (1-500, default 100).

Returns:
    Dict with keys:
      rows: One flat row per post with its fields and metric columns.
      columns: Column names.
      cut: True if the range has more posts than 'limit'.
      warnings: Notices, including a truncation notice when cut is true.

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `page_id` | string | sí |  |
| `date_from` | string | sí |  |
| `date_to` | string | sí |  |
| `fields` | array<string> \| null | no | por defecto: `null` |
| `insight_metrics` | array<string> \| null | no | por defecto: `null` |
| `breakdown` | string \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `500`; por defecto: `100` |

**Salida estructurada:** ninguno.

## search_console

### `search_console_list_sites`

**Título:** Search Console sites  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

List the Google Search Console properties the user has verified access to.

Returns a flat list with one item per property: id (the exact property
URL, the value search_console_query expects in site_url: either
"sc-domain:example.com" for a domain property or "https://www.example.com/"
for a URL-prefix property, trailing slash included), name (the property
without the "sc-domain:" prefix) and permission_level (siteOwner,
siteFullUser or siteRestrictedUser). Unverified properties are left out.
Returns an empty list if the user has no verified properties.

**Parámetros:** ninguno.

**Salida estructurada:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `result` | array<object> | sí |  |

### `search_console_query`

**Título:** Search Console query  
**Anotaciones:** solo lectura  
**Usada por las skills:** sí

Query Google Search Console organic search performance for a property:
clicks, impressions, CTR and average position, optionally grouped by
dimensions.

Returns {rows, columns, cut, warnings}. columns lists the requested
dimensions in order, followed by clicks, impressions, ctr and position;
each row is a flat object with those keys. clicks and impressions are
integers, ctr is a fraction between 0 and 1 (0.05 = 5%) and position is the
average ranking position (1 = top). Without dimensions, the single row is
the property total. cut is true when there were more rows than limit.

Args:
    site_url: Property exactly as returned in the id of
        search_console_list_sites, e.g. "sc-domain:example.com" (domain
        property) or "https://www.example.com/" (URL prefix, trailing
        slash included).
    date_from: Start date, YYYY-MM-DD only (no relative dates).
    date_to: End date, YYYY-MM-DD, on or after date_from.
    dimensions: Group by any of: query, page, country, device,
        searchAppearance, date (in the order given, no repeats). country
        is an ISO 3166-1 alpha-3 code in lowercase (e.g. "esp"); device is
        DESKTOP, MOBILE or TABLET; date is returned as YYYY-MM-DD.
    search_type: web (default), image, video, news, discover or
        googleNews. discover and googleNews do not support the query
        dimension.
    filters: Text filters, all combined with AND, each written as
        "<dimension> <operator> <expression>". Dimensions: query, page,
        country, device, searchAppearance (date cannot be filtered: use
        date_from and date_to). Operators (camelCase): equals, notEquals,
        contains, notContains, includingRegex, excludingRegex (RE2
        syntax). The expression is the rest of the text and may contain
        spaces. A regex containing commas must be quoted or the filters
        sent as an array.
    limit: Maximum rows, 1-25000 (default 1000). Prefer filters or fewer
        dimensions over very large limits.

Dates are in Pacific Time (America/Los_Angeles), and data usually lags 2-3
days behind, so a range ending today or yesterday returns partial or no
data for the last days.

Anonymized queries: when results are grouped or filtered by query, Search
Console omits rare queries hidden for privacy, so the sum of the rows can
be lower than the property totals. The response then includes a warning.
Compare against a call without the query dimension for the real totals.

Example (top queries of the blog in October):
  site_url="sc-domain:example.com", date_from="2026-10-01",
  date_to="2026-10-31", dimensions=["query"],
  filters=["page contains /blog/"], limit=50

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `site_url` | string | sí |  |
| `date_from` | string | sí |  |
| `date_to` | string | sí |  |
| `dimensions` | array<string> \| null | no | por defecto: `null` |
| `search_type` | string | no | valores: `web`, `image`, `video`, `news`, `discover`, `googleNews`; por defecto: `"web"` |
| `filters` | array<string> \| null | no | por defecto: `null` |
| `limit` | integer | no | mín: `1`; máx: `25000`; por defecto: `1000` |

**Salida estructurada:** ninguno.

## update

### `update_dashboard`

**Título:** Update live dashboard  
**Usada por las skills:** no

Change the user's live dashboard (the one `live_dashboard` opens). Send 1 to 10 operations; they are applied in order and atomically (if one fails nothing is saved and the error names it), and the new version is shown to the user. Pass base_version only to apply the change if the dashboard is still at that version; without it the change applies to the latest version.

Operations ("op"):
- add_component: {"op": "add_component", "component": {...}, "position": 0} (position optional, 0-based).
- update_component: {"op": "update_component", "id": "...", "title"?, "type"?, "query"?, "encoding"?} (encoding must be complete for the resulting type).
- remove_component: {"op": "remove_component", "id": "..."}.
- reorder: {"op": "reorder", "ids": [all current ids in the new order]}.
- set_filters: {"op": "set_filters", "period": "last_7d" | "last_15d" | "last_30d" | "last_90d", "compare": "none" | "previous_period"}.
- set_title: {"op": "set_title", "title": "..."}.
- seed_source: {"op": "seed_source", "source": "meta_ads" | "ga4" | "instagram" | "facebook", "account_id": "..."} adds the default components of a source for the chosen account.

Component: {"id": "a-z0-9_ (max 40)", "type": "kpi" | "line" | "bar" | "table", "title": "...", "query": {"tool": "...", "args": {...}}, "encoding": {...}}. At most 12 components.
- kpi: {"value": column, "format"?}. Shows the first row only, so query a single row (no date dimension). With compare=previous_period it shows the change against the previous period.
- line / bar: {"x": column, "y": [1 to 4 columns], "format"?}.
- table: {"columns"?: [up to 12 columns], "format"?}.
format is "number" (default), "currency" (the dashboard currency) or "percent" (expects a fraction: 0.25 is shown as 25 %; in a table it applies to every numeric column).

query.tool must be one of meta_insights, ga4_report, search_console_query, google_ads_search, instagram_insights, page_insights, instagram_media and page_posts (the last two only in tables), with the same args as calling that tool directly, except user_id. Dates are placeholders so the dashboard period applies: date_from must be "$from" and date_to "$to"; google_ads_search needs a condition "segments.date BETWEEN '$from' AND '$to'". Fixed dates are rejected. When a component is added or its query changes, the query runs once with the current period: if it fails, or an encoding column is not in the response, the error lists the available columns. If unsure about columns, call the tool first.

Response columns: meta_insights returns the requested fields (plus date_start with time_increment); ga4_report returns dimensions then metrics (date as YYYY-MM-DD); instagram_insights and page_insights return one row per day with a column per metric (metric.value with a breakdown); google_ads_search returns the requested field paths.

Examples of query:
- {"tool": "meta_insights", "args": {"account_ids": ["123"], "level": "campaign", "fields": ["campaign_name", "spend"], "date_from": "$from", "date_to": "$to"}}
- {"tool": "ga4_report", "args": {"property_id": "987", "dimensions": ["country"], "metrics": ["sessions"], "date_from": "$from", "date_to": "$to"}}
- {"tool": "instagram_insights", "args": {"ig_id": "555", "metrics": ["reach"], "granularity": "day", "date_from": "$from", "date_to": "$to"}}
- {"tool": "google_ads_search", "args": {"customer_id": "111", "resource": "campaign", "fields": ["campaign.name", "metrics.clicks"], "conditions": ["segments.date BETWEEN '$from' AND '$to'"]}}

**Parámetros:**

| Nombre | Tipo | Obligatorio | Descripción |
| --- | --- | --- | --- |
| `operations` | array<object \| object \| object \| object \| object \| object \| object> | sí | elem. mín: `1`; elem. máx: `10` |
| `operations[].op` | string | sí | constante: `add_component` |
| `operations[].component` | object \| object \| object \| object | sí |  |
| `operations[].component.id` | string | sí | Unique component id (a-z, 0-9, _).<br>patrón: `^[a-z0-9_]{1,40}$` |
| `operations[].component.query` | object | sí | Call to an existing data tool. Dates must use the $from and $to placeholders. |
| `operations[].component.query.tool` | string | sí | Data tool to call.<br>long. mín: `1`; long. máx: `60` |
| `operations[].component.query.args` | object | no | Arguments of that tool. |
| `operations[].component.type` | string | sí | constante: `kpi` |
| `operations[].component.encoding` | object | sí | A single value from the first row of the response. |
| `operations[].component.encoding.value` | string | sí | long. mín: `1`; long. máx: `200` |
| `operations[].component.encoding.format` | string | no | valores: `number`, `currency`, `percent`; por defecto: `"number"` |
| `operations[].position` | integer \| null | no | mín: `0`; por defecto: `null` |
| `base_version` | integer \| null | no | mín: `1`; por defecto: `null` |
