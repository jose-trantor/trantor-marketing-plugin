# Spec Delta

## ADDED Requirements

### Requirement: Skill de análisis de Google Ads
El sistema SHALL tener una skill de análisis `google-ads` que consulte la cuenta con `google_ads_search` y cumpla los requisitos comunes de las skills de análisis (periodo y comparación, formato, onboarding parcial). Cubre campañas, grupos de anuncios, anuncios, palabras clave y términos de búsqueda.

#### Scenario: Rendimiento de campañas
- **WHEN** el usuario pregunta "¿cómo van mis campañas de Google Ads?"
- **THEN** la skill consulta el recurso `campaign` con clics, impresiones, coste y conversiones del periodo y del anterior, y responde en texto con el formato común

#### Scenario: Términos de búsqueda que gastan sin convertir
- **WHEN** el usuario pregunta "¿en qué búsquedas estoy gastando sin vender?"
- **THEN** la skill consulta `search_term_view` ordenado por coste y señala los términos con coste y sin conversiones, proponiendo negativizarlos

### Requirement: Las consultas GAQL no adivinan campos
Cuando la skill `google-ads` necesite un recurso o un campo que no conozca con certeza, SHALL consultar `google_ads_describe_resource` antes de `google_ads_search`. Si el servidor rechaza un campo y sugiere alternativas, SHALL corregir la consulta y reintentar una vez.

#### Scenario: Recurso poco habitual
- **WHEN** el usuario pide el rendimiento por franja de edad
- **THEN** la skill describe `age_range_view` antes de consultarlo y usa solo campos y métricas que devuelve la descripción

### Requirement: Importes de Google Ads en la moneda de la cuenta
La skill `google-ads` SHALL dividir entre 1.000.000 los valores en micros (`*_micros`, `average_cpc`, `cost_per_conversion`) y SHALL mostrar los importes con la moneda de la cuenta que devuelve `google_ads_list_customers`.

#### Scenario: Coste de una campaña
- **WHEN** la consulta devuelve `metrics.cost_micros: 125430000` en una cuenta en EUR
- **THEN** el análisis muestra 125,43 €

### Requirement: Las cuentas de administrador no se analizan directamente
Si la cuenta elegida es de administrador (`is_manager`), la skill `google-ads` SHALL pedir al usuario que elija una de sus cuentas cliente en lugar de consultar métricas de la cuenta administradora.

#### Scenario: Cuenta MCC
- **WHEN** el usuario solo tiene acceso a una cuenta administradora con tres cuentas cliente
- **THEN** la skill pregunta cuál de las tres cuentas cliente analizar, mostrando sus nombres

### Requirement: Skill de análisis de Search Console
El sistema SHALL tener una skill de análisis `search-console` que consulte la búsqueda orgánica con `search_console_query` (clics, impresiones, CTR y posición media) por consulta, página, país o dispositivo, y cumpla los requisitos comunes de las skills de análisis.

#### Scenario: Consultas principales
- **WHEN** el usuario pregunta "¿por qué búsquedas me encuentran en Google?"
- **THEN** la skill consulta la dimensión `query` del periodo y del anterior, y destaca las que más clics ganan y pierden

#### Scenario: Oportunidades de posición
- **WHEN** el usuario pide oportunidades de SEO
- **THEN** la skill señala consultas con muchas impresiones, CTR bajo y posición media entre 4 y 15

### Requirement: Retraso de datos de Search Console
La skill `search-console` SHALL terminar el periodo 3 días antes de hoy salvo que el usuario pida otra cosa, y SHALL indicarlo en la respuesta. Las fechas SHALL ser absolutas (YYYY-MM-DD).

#### Scenario: Periodo por defecto
- **WHEN** hoy es 2026-12-04 y el usuario pide un análisis sin fechas
- **THEN** el periodo termina el 2026-12-01 y la respuesta explica que los últimos días aún no tienen datos completos

### Requirement: Las consultas anonimizadas no se presentan como total
Cuando agrupe o filtre por consulta, la skill `search-console` SHALL obtener los totales con una llamada sin la dimensión `query` y SHALL avisar de que la suma de consultas es menor por las búsquedas anonimizadas.

#### Scenario: Total de clics
- **WHEN** la suma de clics por consulta es 820 y el total de la propiedad es 1.140
- **THEN** el análisis da 1.140 como total y explica que 320 clics vienen de búsquedas que Google no muestra
