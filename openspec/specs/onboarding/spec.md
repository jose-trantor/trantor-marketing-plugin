# Spec: onboarding

## Purpose

Skill que verifica la conexión con Trantor, guía al usuario en la selección de cuentas, reconecta fuentes con `connect_source` y explica los errores de acceso a Trantor. Soporta selección parcial por área para las skills de análisis; antes del dashboard solo comprueba la conexión, porque el dashboard elige sus propias cuentas.

## Requirements

### Requirement: El onboarding soporta selección parcial por área
El onboarding SHALL funcionar con selección parcial: puede completarse pidiendo solo las cuentas necesarias para un área específica, sin requerir que el usuario tenga todas las fuentes conectadas. La skill de análisis indica al onboarding qué tipos de cuentas necesita.

#### Scenario: Onboarding solo para Meta Ads
- **WHEN** la skill `meta-rendimiento` solicita el onboarding con scope `["meta_ads"]`
- **THEN** el onboarding solo ejecuta los pasos de verificación de conector, fuentes Meta y selección de cuentas publicitarias y campañas; no pregunta por página de Facebook, Instagram ni GA4

#### Scenario: Onboarding solo para Instagram
- **WHEN** la skill `instagram` solicita el onboarding con scope `["instagram"]`
- **THEN** el onboarding solo ejecuta los pasos de verificación de conector, fuentes Instagram y selección de cuenta de Instagram; no pregunta por cuentas publicitarias, página de Facebook ni GA4

#### Scenario: Onboarding solo para Facebook
- **WHEN** la skill `facebook` solicita el onboarding con scope `["facebook"]`
- **THEN** el onboarding solo ejecuta los pasos de verificación de conector, fuentes Facebook y selección de página; no pregunta por cuentas publicitarias, Instagram ni GA4

#### Scenario: Onboarding solo para GA4
- **WHEN** la skill `ga4` solicita el onboarding con scope `["ga4"]`
- **THEN** el onboarding solo ejecuta los pasos de verificación de conector, fuentes GA4 y selección de propiedad; no pregunta por Meta ni Instagram

#### Scenario: La selección previa se reutiliza sin preguntar
- **WHEN** en la misma conversación ya se ejecutó el onboarding para Meta Ads y ahora la skill `instagram` necesita el onboarding
- **THEN** el onboarding no repite los pasos ya completados (conector verificado, marca elegida) y solo pregunta por la cuenta de Instagram

### Requirement: El dashboard elige sus propias cuentas
Cuando el onboarding se ejecuta antes de abrir el dashboard, SHALL limitarse a comprobar la conexión (conector disponible y alguna fuente conectada) y MUST NOT hacer la selección de cuentas: la resuelve `dashboard-marketing` con las fuentes pendientes que devuelve `marketing_dashboard`.

#### Scenario: Dashboard pedido por un usuario nuevo
- **WHEN** el usuario pide un dashboard y es la primera vez en la conversación que se usa Trantor
- **THEN** el onboarding comprueba la conexión y pasa a `dashboard-marketing` sin preguntar por marca ni cuentas

### Requirement: Reconexión de fuentes
Cuando una fuente no esté conectada o su conexión haya caducado, el onboarding SHALL obtener el enlace de autorización con `connect_source` para esa fuente y dárselo al usuario, explicando que vuelva a pedir lo mismo después de autorizar.

#### Scenario: Conexión de Meta caducada
- **WHEN** una tool de Meta devuelve un error de conexión
- **THEN** el onboarding llama a `connect_source` con `connector_type: "meta_ads"` y da el enlace al usuario

#### Scenario: Fuente nunca conectada
- **WHEN** el usuario quiere analizar su web y no hay ninguna propiedad de GA4 conectada
- **THEN** el onboarding da el enlace de `connect_source` para `google_analytics_4`

### Requirement: Errores de acceso a Trantor
Cuando una tool de Trantor rechace la llamada por el acceso del usuario (cuenta no activa, plan sin MCP o sin créditos), el onboarding SHALL explicar la causa en una frase sin jerga y qué hacer (activar la cuenta, cambiar de plan o recargar créditos en Trantor), y MUST NOT tratarlo como una fuente desconectada ni ofrecer `connect_source`.

#### Scenario: Sin créditos
- **WHEN** una tool responde con un error de acceso que indica saldo de créditos agotado
- **THEN** el onboarding dice que se han agotado los créditos de Trantor y cómo recargarlos, sin ofrecer reconectar ninguna fuente

#### Scenario: Plan sin MCP
- **WHEN** una tool responde que el plan no incluye MCP
- **THEN** el onboarding dice que su plan de Trantor no incluye el uso desde el asistente (Claude o ChatGPT) y que debe cambiar a un plan que lo incluya

#### Scenario: Cuenta no activa
- **WHEN** una tool responde que el estado de la cuenta no es activo
- **THEN** el onboarding dice que su cuenta de Trantor no está activa y que la revise en Trantor antes de seguir

### Requirement: Selección de Google Ads y Search Console
El onboarding SHALL admitir los scopes `google_ads` (pregunta solo por la cuenta de Google Ads, mostrando nombre y moneda) y `search_console` (pregunta solo por la propiedad, mostrando su nombre sin el prefijo `sc-domain:`). Si la fuente no está conectada, SHALL dar el enlace de `connect_source` con `google_ads` o `google_search_console`.

#### Scenario: Onboarding solo para Google Ads
- **WHEN** la skill `google-ads` solicita el onboarding con scope `["google_ads"]` y el usuario tiene dos cuentas
- **THEN** el onboarding pregunta solo por la cuenta de Google Ads y no pregunta por Meta, Instagram, Facebook ni GA4

#### Scenario: Search Console sin conectar
- **WHEN** la skill `search-console` solicita el onboarding y `search_console_list_sites` falla por falta de conexión
- **THEN** el onboarding llama a `connect_source` con `connector_type: "google_search_console"` y da el enlace al usuario
