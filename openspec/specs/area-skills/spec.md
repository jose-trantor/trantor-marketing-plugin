# Spec: area-skills

## Purpose

Skills de análisis por área (Meta · Rendimiento, Meta · Awareness, Meta · Creatividades, Instagram, Facebook y GA4) que consultan las tools de datos de Trantor y entregan un análisis en texto comparado con el periodo anterior, con las mínimas consultas y sin crear artifacts, datasets ni pestañas.

## Requirements

### Requirement: Cada área tiene una skill de análisis
El sistema SHALL tener 6 skills de análisis: `meta-rendimiento`, `meta-awareness`, `meta-creatividades`, `instagram`, `facebook` y `ga4`. Cada una consulta las tools de datos de Trantor de su área y entrega un análisis en texto. Ninguna crea artifacts, datasets ni pestañas.

#### Scenario: Análisis de rendimiento de Meta
- **WHEN** el usuario pregunta "¿cómo van mis campañas de Meta este mes?"
- **THEN** la skill `meta-rendimiento` consulta `meta_insights` y responde en texto, sin crear un artifact

#### Scenario: Análisis de Instagram
- **WHEN** el usuario pregunta "¿qué publicaciones de Instagram funcionaron mejor?"
- **THEN** la skill `instagram` consulta `instagram_media` y responde con las mejores y peores publicaciones del periodo

### Requirement: El análisis compara con el periodo anterior
Salvo que el usuario pida otra cosa, cada skill de análisis SHALL usar los últimos 15 días y compararlos con los 15 anteriores, e indicar las fechas exactas en la respuesta.

#### Scenario: Periodo por defecto
- **WHEN** el usuario pide un análisis sin decir fechas
- **THEN** la respuesta indica el periodo actual y el anterior con fechas, y compara las métricas principales entre ambos

#### Scenario: Periodo pedido
- **WHEN** el usuario pide "octubre"
- **THEN** la skill analiza del 1 al 31 de octubre y lo compara con septiembre completo

### Requirement: El análisis sigue un formato común
Cada análisis SHALL empezar con 4 a 7 puntos, cada uno con una conclusión en negrita, el dato que la respalda y qué hacer, y SHALL priorizar los problemas que cuestan dinero o rompen la medición. Las hipótesis SHALL marcarse como tales.

#### Scenario: Problema de medición
- **WHEN** las compras de GA4 caen a cero mientras los inicios de pago se mantienen
- **THEN** el primer punto del análisis de `ga4` es ese problema de medición, con las cifras y la recomendación de comparar con los pedidos reales

### Requirement: Las métricas de personas únicas no se suman
Las skills de análisis MUST NOT sumar alcance ni cuentas que interactúan entre días, campañas o cuentas. Para el total de un periodo SHALL pedirlo agregado a la tool (`granularity: "total"` o `time_increment: "all_days"` al nivel del conjunto).

#### Scenario: Alcance de Instagram de un periodo
- **WHEN** la skill `instagram` necesita el alcance de 30 días
- **THEN** consulta `instagram_insights` con `granularity: "total"` y no suma el alcance diario

#### Scenario: Alcance de varias campañas
- **WHEN** la skill `meta-awareness` informa del alcance conjunto de tres campañas
- **THEN** consulta `meta_insights` a nivel de cuenta para el periodo, no suma el alcance de cada campaña

### Requirement: Las campañas de Meta se comparan dentro de su tipo
Las skills de Meta SHALL agrupar las campañas por tipo según su objetivo (Mensajes, Venta web, Tráfico, Alcance) y comparar cada una con su propio resultado y coste por resultado. MUST NOT comparar costes por resultado entre tipos distintos.

#### Scenario: Campañas de mensajes y de venta
- **WHEN** la cuenta tiene una campaña de mensajes y otra de venta web
- **THEN** el análisis da el coste por conversación de la primera y el coste por compra y el ROAS de la segunda, sin compararlos entre sí

### Requirement: El skill de análisis usa el onboarding parcial para obtener solo las cuentas necesarias
Cada skill de análisis SHALL invocar el onboarding únicamente para las cuentas de su área. Si el onboarding ya completó esas cuentas en la conversación actual, no vuelve a preguntar.

#### Scenario: Meta requiere solo cuenta publicitaria
- **WHEN** la skill `meta-rendimiento` necesita la selección y el onboarding ya tiene la cuenta publicitaria elegida
- **THEN** usa esa selección directamente sin volver a preguntar por página de Facebook, Instagram o GA4

#### Scenario: Instagram requiere solo cuenta de Instagram
- **WHEN** la skill `instagram` necesita la selección
- **THEN** el onboarding pregunta solo por la cuenta de Instagram si no está ya elegida

### Requirement: Las skills de análisis hacen las mínimas consultas
Cada llamada a una tool de Trantor puede consumir un crédito del usuario. Las skills de análisis SHALL pedir en una misma consulta todos los campos que necesiten de un periodo y nivel, SHALL reutilizar en la conversación los resultados ya obtenidos para las mismas cuentas y fechas, y MUST NOT repetir una consulta solo para comprobar su formato.

#### Scenario: Rendimiento de campañas con comparación
- **WHEN** la skill `meta-rendimiento` analiza las campañas de una cuenta con comparación
- **THEN** hace una consulta a `meta_insights` para el periodo actual y otra para el anterior, cada una con todos los campos que usa el análisis

#### Scenario: Pregunta de seguimiento
- **WHEN** tras un análisis de Instagram el usuario pregunta por la publicación con más alcance del mismo periodo
- **THEN** la skill responde con los datos ya obtenidos, sin volver a llamar a `instagram_media`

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
