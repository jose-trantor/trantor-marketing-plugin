# Spec Delta

## REMOVED Requirements

### Requirement: El skill resumen crea o actualiza la pestaña Resumen a partir de las áreas instaladas
**Reason**: La pestaña Resumen la calcula el dashboard del servidor.
**Migration**: Ninguna; se elimina la skill `resumen`.

### Requirement: El Resumen muestra solo las métricas de las áreas instaladas
**Reason**: El dashboard del servidor indica qué fuentes faltan o fallan.
**Migration**: `dashboard-marketing` avisa de las fuentes sin conectar (spec `marketing-dashboard`).
