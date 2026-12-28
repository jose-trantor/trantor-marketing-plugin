# Spec Delta

## REMOVED Requirements

### Requirement: Manifest persiste el estado del dashboard
**Reason**: El plugin ya no guarda dashboards; el dashboard del servidor recibe las cuentas y el periodo en cada llamada.
**Migration**: Ninguna; se elimina `manifest.json` del template.

### Requirement: El JS lee el manifest para controlar la visibilidad de tabs
**Reason**: Se elimina el template HTML/JS del plugin.
**Migration**: Ninguna; la interfaz es la del servidor.
