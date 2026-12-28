# Spec Delta

## REMOVED Requirements

### Requirement: El orchestrator es el punto de entrada único para crear y ampliar dashboards
**Reason**: El dashboard lo genera el servidor (`marketing_dashboard`) con todas sus pestañas; no hay áreas que instalar una a una.
**Migration**: La skill `dashboard-marketing` es el punto de entrada para el dashboard (spec `marketing-dashboard`).

### Requirement: El orchestrator gestiona el Resumen automáticamente
**Reason**: La pestaña Resumen forma parte del dashboard del servidor.
**Migration**: Ninguna; el Resumen aparece siempre en el dashboard del servidor.

### Requirement: El orchestrator informa del estado actual del dashboard
**Reason**: No hay estado local del dashboard que mostrar.
**Migration**: El dashboard del servidor muestra sus cuentas y su periodo; `dashboard-marketing` los resume en su mensaje de cierre.
