# Spec Delta

## ADDED Requirements

### Requirement: Selección de Google Ads y Search Console
El onboarding SHALL admitir los scopes `google_ads` (pregunta solo por la cuenta de Google Ads, mostrando nombre y moneda) y `search_console` (pregunta solo por la propiedad, mostrando su nombre sin el prefijo `sc-domain:`). Si la fuente no está conectada, SHALL dar el enlace de `connect_source` con `google_ads` o `google_search_console`.

#### Scenario: Onboarding solo para Google Ads
- **WHEN** la skill `google-ads` solicita el onboarding con scope `["google_ads"]` y el usuario tiene dos cuentas
- **THEN** el onboarding pregunta solo por la cuenta de Google Ads y no pregunta por Meta, Instagram, Facebook ni GA4

#### Scenario: Search Console sin conectar
- **WHEN** la skill `search-console` solicita el onboarding y `search_console_list_sites` falla por falta de conexión
- **THEN** el onboarding llama a `connect_source` con `connector_type: "google_search_console"` y da el enlace al usuario
