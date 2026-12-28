# Spec Delta

## MODIFIED Requirements

### Requirement: Instalación de Claude por marketplace sin cambios
El repo SHALL mantener `.claude-plugin/marketplace.json` en la raíz con el plugin `trantor-marketing` apuntando a `./claude`, para que el comando de instalación existente siga funcionando.

#### Scenario: Añadir el marketplace e instalar
- **WHEN** un usuario ejecuta `/plugin marketplace add <owner>/trantor-marketing-plugin` y luego instala `trantor-marketing`
- **THEN** se instala el plugin desde `claude/` con sus skills y el servidor MCP Trantor disponibles

#### Scenario: Skills que usan scripts compartidos
- **WHEN** se instala el plugin desde `claude/`
- **THEN** ninguna skill ejecuta scripts de otra skill: el plugin ya no incluye `dashboard-marketing/scripts/` y cada skill funciona solo con las tools del servidor MCP
