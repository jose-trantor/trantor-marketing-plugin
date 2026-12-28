# Spec: marketing-dashboard

## Purpose

Skill que abre el dashboard de marketing del servidor de Trantor (MCP App de 8 pestañas) desde una conversación: resuelve cuentas y fuentes, escribe las lecturas que pide el panel y ofrece un informe en texto cuando el panel no se ve.

## Requirements

### Requirement: El dashboard se abre con la tool del servidor
Cuando el usuario pida un dashboard, panel o informe visual de su marketing, la skill `dashboard-marketing` SHALL llamar a `marketing_dashboard`. La skill MUST NOT construir un artifact, una página HTML ni gráficos propios con esos datos.

#### Scenario: Petición de dashboard
- **WHEN** el usuario escribe "enséñame el dashboard de marketing"
- **THEN** la skill llama a `marketing_dashboard` y no publica ningún artifact

#### Scenario: Una sola cuenta por fuente
- **WHEN** el usuario tiene una sola cuenta de cada fuente conectada
- **THEN** la skill llama a `marketing_dashboard` sin preguntar por cuentas

### Requirement: Las fuentes pendientes se resuelven preguntando con nombres
Si la respuesta de `marketing_dashboard` trae fuentes pendientes con opciones, la skill SHALL preguntar al usuario con preguntas de opciones que muestren nombres, nunca identificadores, y SHALL volver a llamar a la tool con los ids elegidos. Las cuentas publicitarias de Meta admiten selección múltiple; el resto, una sola.

#### Scenario: Varias cuentas de Instagram
- **WHEN** la respuesta marca Instagram como pendiente con 5 opciones
- **THEN** la skill pregunta "¿Qué Instagram analizamos?" mostrando los `@usuario` y vuelve a llamar a `marketing_dashboard` con el `ig_id` elegido

#### Scenario: El usuario salta la pregunta
- **WHEN** el usuario no elige ninguna opción para una fuente pendiente
- **THEN** la skill vuelve a llamar sin esa fuente y dice en una línea que queda fuera del panel

### Requirement: Las fuentes con error o sin conectar no bloquean el dashboard
Si una fuente viene con error o sin conectar, la skill SHALL decírselo al usuario en una línea, con el enlace de reconexión de `connect_source` cuando aplique, y SHALL seguir con el resto de fuentes.

#### Scenario: Meta sin conectar
- **WHEN** la respuesta de `marketing_dashboard` trae Meta Ads con estado de error de conexión
- **THEN** la skill ofrece el enlace de reconexión de Meta y el panel se abre con Instagram, Facebook y web

### Requirement: La respuesta no repite el panel
Tras abrir el dashboard, la skill SHALL cerrar con un mensaje de una o dos líneas con las cuentas y el periodo que muestra el panel, y la invitación a pedir un resumen en texto si no lo ve. MUST NOT copiar al chat las cifras, tablas o alertas del panel.

#### Scenario: Cierre tras abrir el panel
- **WHEN** `marketing_dashboard` responde sin fuentes pendientes
- **THEN** la skill responde con las cuentas y el periodo, y "Si no ves el panel, dímelo y te lo resumo en texto", sin tablas de datos

### Requirement: Lecturas que pide el panel
Cuando el panel pida la lectura de una pestaña, la skill SHALL escribirla en el idioma del usuario siguiendo las reglas de lectura de la descripción de `marketing_dashboard`: de 4 a 7 puntos (un plan de 4 a 6 pasos ordenados para el Resumen), con nombres reales y sin repetir las alertas automáticas de la pestaña.

#### Scenario: Lectura de Meta · Rendimiento
- **WHEN** el panel pide la lectura de la pestaña Meta · Rendimiento
- **THEN** la skill responde con 4 a 7 puntos, cada uno con una conclusión en negrita, el dato que la respalda y qué hacer

#### Scenario: Lectura del Resumen
- **WHEN** el panel pide la lectura del Resumen
- **THEN** la skill responde con un plan de 4 a 6 pasos ordenados

### Requirement: Informe en texto cuando el panel no se ve
Si el usuario dice que no ve el panel o pide un resumen en texto, la skill SHALL entregar un informe en texto con las mismas cuentas y periodo, usando las skills de análisis de cada área incluida.

#### Scenario: El usuario no ve el panel
- **WHEN** tras abrir el dashboard el usuario responde "no veo nada"
- **THEN** la skill genera un informe en texto por área (Meta, Instagram, Facebook, web) con las cuentas y el periodo del dashboard, sin crear un artifact

### Requirement: Cambio de periodo o de marca
La skill SHALL aceptar el periodo (`last_15d`, `last_30d`, `last_90d`, `last_180d`) y la marca que pida el usuario, y SHALL proponer una marca a partir de los nombres de las cuentas cuando el usuario no la dé.

#### Scenario: Periodo pedido
- **WHEN** el usuario pide "el dashboard del último trimestre"
- **THEN** la skill llama a `marketing_dashboard` con `period: "last_90d"`

#### Scenario: Periodo no disponible
- **WHEN** el usuario pide "el último año"
- **THEN** la skill usa `last_180d` y dice que es el periodo más largo disponible
