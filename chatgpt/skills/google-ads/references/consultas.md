# Consultas habituales de Google Ads

Argumentos de `google_ads_search` para los casos frecuentes. Con estas consultas no hace falta llamar a `google_ads_describe_resource`. Si necesitas un campo que no está aquí, describe el recurso antes (ver la skill).

En todas:

- `customer_id`: el id de la cuenta cliente elegida, solo dígitos.
- `<inicio>` y `<fin>`: fechas `YYYY-MM-DD` del periodo. Para comparar, repite la misma consulta con las fechas del periodo anterior (dos llamadas, sin seleccionar `segments.date`).
- Cada fila llega como un objeto plano con el nombre completo de cada campo como clave: `campaign.name`, `metrics.cost_micros`…
- `metrics.cost_micros`, `metrics.average_cpc` y `metrics.cost_per_conversion` vienen en millonésimas de la moneda: divide entre 1.000.000.
- `metrics.ctr` es una fracción (0,05 = 5 %).

## Totales de la cuenta

```json
{
  "customer_id": "<id>",
  "resource": "customer",
  "fields": ["customer.currency_code", "metrics.impressions", "metrics.clicks", "metrics.cost_micros", "metrics.conversions", "metrics.conversions_value"],
  "conditions": ["segments.date BETWEEN '<inicio>' AND '<fin>'"]
}
```

Una fila con los totales del periodo. Úsala cuando solo hagan falta los totales; si ya tienes la consulta de campañas, suma sus filas (clics, impresiones, coste, conversiones y valor sí se suman).

## Campañas

```json
{
  "customer_id": "<id>",
  "resource": "campaign",
  "fields": [
    "campaign.id", "campaign.name", "campaign.status", "campaign.advertising_channel_type", "campaign.bidding_strategy_type",
    "campaign_budget.amount_micros",
    "metrics.impressions", "metrics.clicks", "metrics.ctr", "metrics.average_cpc", "metrics.cost_micros",
    "metrics.conversions", "metrics.conversions_value", "metrics.cost_per_conversion",
    "metrics.search_impression_share", "metrics.search_budget_lost_impression_share", "metrics.search_rank_lost_impression_share"
  ],
  "conditions": ["campaign.status != 'REMOVED'", "segments.date BETWEEN '<inicio>' AND '<fin>'"],
  "orderings": ["metrics.cost_micros DESC"],
  "limit": 100
}
```

| Columna | Uso |
| --- | --- |
| `campaign.advertising_channel_type` | Tipo: `SEARCH`, `PERFORMANCE_MAX`, `DISPLAY`, `SHOPPING`, `VIDEO`, `DEMAND_GEN`… Compara campañas dentro de su tipo. |
| `campaign_budget.amount_micros` | Presupuesto diario (en micros). |
| `metrics.search_impression_share` | Cuota de impresiones en búsqueda (fracción). Solo tiene valor en campañas de búsqueda. |
| `metrics.search_budget_lost_impression_share` | Cuota perdida por presupuesto: si es alta y la campaña es rentable, falta presupuesto. |
| `metrics.search_rank_lost_impression_share` | Cuota perdida por ranking (puja o calidad). |

Las campañas sin impresiones en el periodo no salen.

## Grupos de anuncios

```json
{
  "customer_id": "<id>",
  "resource": "ad_group",
  "fields": [
    "campaign.name", "ad_group.id", "ad_group.name", "ad_group.status",
    "metrics.impressions", "metrics.clicks", "metrics.ctr", "metrics.average_cpc", "metrics.cost_micros",
    "metrics.conversions", "metrics.conversions_value", "metrics.cost_per_conversion"
  ],
  "conditions": ["ad_group.status != 'REMOVED'", "segments.date BETWEEN '<inicio>' AND '<fin>'"],
  "orderings": ["metrics.cost_micros DESC"],
  "limit": 100
}
```

## Anuncios

```json
{
  "customer_id": "<id>",
  "resource": "ad_group_ad",
  "fields": [
    "campaign.name", "ad_group.name", "ad_group_ad.ad.id", "ad_group_ad.ad.type", "ad_group_ad.status",
    "ad_group_ad.ad.final_urls", "ad_group_ad.ad.responsive_search_ad.headlines",
    "metrics.impressions", "metrics.clicks", "metrics.ctr", "metrics.cost_micros", "metrics.conversions", "metrics.cost_per_conversion"
  ],
  "conditions": ["ad_group_ad.status != 'REMOVED'", "segments.date BETWEEN '<inicio>' AND '<fin>'"],
  "orderings": ["metrics.cost_micros DESC"],
  "limit": 50
}
```

`ad_group_ad.ad.responsive_search_ad.headlines` es una lista de títulos y solo tiene valor en anuncios de búsqueda adaptables. Para nombrar el anuncio, usa su primer título; si no tiene, la URL final.

## Palabras clave

```json
{
  "customer_id": "<id>",
  "resource": "keyword_view",
  "fields": [
    "campaign.name", "ad_group.name",
    "ad_group_criterion.keyword.text", "ad_group_criterion.keyword.match_type", "ad_group_criterion.status",
    "ad_group_criterion.quality_info.quality_score",
    "metrics.impressions", "metrics.clicks", "metrics.ctr", "metrics.average_cpc", "metrics.cost_micros",
    "metrics.conversions", "metrics.cost_per_conversion"
  ],
  "conditions": ["ad_group_criterion.status != 'REMOVED'", "segments.date BETWEEN '<inicio>' AND '<fin>'"],
  "orderings": ["metrics.cost_micros DESC"],
  "limit": 100
}
```

| Columna | Uso |
| --- | --- |
| `ad_group_criterion.keyword.match_type` | `EXACT`, `PHRASE` o `BROAD` (exacta, de frase o amplia). |
| `ad_group_criterion.quality_info.quality_score` | Nivel de calidad de 1 a 10; vacío si no hay datos suficientes. Por debajo de 5 encarece cada clic. |

## Términos de búsqueda

```json
{
  "customer_id": "<id>",
  "resource": "search_term_view",
  "fields": [
    "campaign.name", "ad_group.name", "search_term_view.search_term", "search_term_view.status",
    "metrics.impressions", "metrics.clicks", "metrics.cost_micros", "metrics.conversions", "metrics.conversions_value"
  ],
  "conditions": ["segments.date BETWEEN '<inicio>' AND '<fin>'", "metrics.cost_micros > 0"],
  "orderings": ["metrics.cost_micros DESC"],
  "limit": 200
}
```

| Columna | Uso |
| --- | --- |
| `search_term_view.search_term` | Lo que escribió la persona en Google. |
| `search_term_view.status` | `ADDED` (ya es palabra clave), `EXCLUDED` (ya es negativa), `ADDED_EXCLUDED` o `NONE`. No propongas negativizar los `EXCLUDED`. |

Solo cubre campañas de búsqueda (y la parte de búsqueda de Shopping). Performance Max no aparece aquí.

## Dispositivos

```json
{
  "customer_id": "<id>",
  "resource": "campaign",
  "fields": [
    "campaign.name", "segments.device",
    "metrics.impressions", "metrics.clicks", "metrics.cost_micros", "metrics.conversions", "metrics.conversions_value"
  ],
  "conditions": ["campaign.status != 'REMOVED'", "segments.date BETWEEN '<inicio>' AND '<fin>'"],
  "orderings": ["metrics.cost_micros DESC"],
  "limit": 200
}
```

Una fila por campaña y dispositivo (`MOBILE`, `DESKTOP`, `TABLET`, `CONNECTED_TV`, `OTHER`). Suma por `segments.device` para el total de la cuenta.

## Edades

```json
{
  "customer_id": "<id>",
  "resource": "age_range_view",
  "fields": [
    "campaign.name", "ad_group_criterion.age_range.type",
    "metrics.impressions", "metrics.clicks", "metrics.cost_micros", "metrics.conversions", "metrics.conversions_value"
  ],
  "conditions": ["segments.date BETWEEN '<inicio>' AND '<fin>'"],
  "orderings": ["metrics.cost_micros DESC"],
  "limit": 200
}
```

`ad_group_criterion.age_range.type`: `AGE_RANGE_18_24`, `AGE_RANGE_25_34`, `AGE_RANGE_35_44`, `AGE_RANGE_45_54`, `AGE_RANGE_55_64`, `AGE_RANGE_65_UP` o `AGE_RANGE_UNDETERMINED` (edad desconocida). Suma por franja para el total. No incluye Performance Max.

## Cuentas cliente de una cuenta de administrador

Sin métricas ni fechas, con el `customer_id` de la cuenta de administrador:

```json
{
  "customer_id": "<id de la administradora>",
  "resource": "customer_client",
  "fields": [
    "customer_client.id", "customer_client.descriptive_name", "customer_client.currency_code",
    "customer_client.manager", "customer_client.status", "customer_client.level"
  ],
  "conditions": ["customer_client.level = 1", "customer_client.manager = FALSE", "customer_client.status = 'ENABLED'"]
}
```

`customer_client.id` es el `customer_id` que hay que usar en el resto de consultas.
