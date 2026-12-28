# Spec Delta

## ADDED Requirements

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

## REMOVED Requirements

### Requirement: Cada área tiene un skill independiente que instala sus datasets y pestañas
**Reason**: El dashboard lo genera el servidor con `marketing_dashboard`; el plugin ya no tiene template ni datasets.
**Migration**: Para ver el dashboard, la skill `dashboard-marketing`. Para analizar un área, su skill de análisis (requisito "Cada área tiene una skill de análisis").

### Requirement: El skill de área usa el onboarding parcial para obtener solo las cuentas necesarias
**Reason**: Lo sustituye el requisito "El skill de análisis usa el onboarding parcial para obtener solo las cuentas necesarias", con los nombres actuales de las skills.
**Migration**: Mismo comportamiento, aplicado a las skills de análisis.

### Requirement: El skill de área genera el título del dashboard antes de la primera instalación
**Reason**: Las skills de área ya no crean dashboards. La marca del dashboard la propone `dashboard-marketing`.
**Migration**: Ver el requisito "Cambio de periodo o de marca" de `marketing-dashboard`.
