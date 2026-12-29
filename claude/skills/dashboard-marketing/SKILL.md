---
name: dashboard-marketing
description: Abre el dashboard de diagnóstico de marketing de Trantor (8 pestañas de Meta Ads, Instagram, Facebook y web) llamando a la tool marketing_dashboard del servidor. Úsala cuando el usuario pida un dashboard, cuadro de mando o informe visual de su marketing, de sus anuncios, de sus redes o de su web, o cuando el panel pida la lectura de una pestaña. Si habla de "mi panel" o quiere añadir, cambiar o quitar un indicador o gráfico de su panel guardado, usa panel-vivo. No construyas un artifact ni una página propia para esto.
---

# Dashboard de marketing

El dashboard lo genera el servidor de Trantor: la tool `marketing_dashboard` abre un panel interactivo con 8 pestañas (Resumen, Meta · Rendimiento, Meta · Awareness, Meta · Creatividades, Instagram, Facebook, Web y Fuentes y método). Tu trabajo es llamarla con las cuentas y el periodo correctos, resolver lo que quede pendiente y no estorbar al panel.

## Lo que no debes hacer

- **No construyas un artifact, una página HTML, un documento ni gráficos propios** con estos datos, aunque otras skills de artifacts, dashboards o gráficos parezcan encajar. El dashboard es el de `marketing_dashboard`.
- **No copies al chat las cifras, tablas ni alertas del panel.** El usuario ya las ve en el panel.
- No llames a las tools de datos (`meta_insights`, `instagram_insights`, `ga4_report`…) para abrir el dashboard: el panel carga sus propios datos.

## 1. Conexión

Si es la primera vez en la conversación que se usa Trantor, sigue la skill **onboarding** solo en su parte de conexión (pasos 1 a 3). No hagas la selección de cuentas del onboarding: el dashboard elige las suyas en el paso 3 de esta skill.

Si el onboarding ya se hizo en esta conversación y hay cuentas elegidas, pásalas a `marketing_dashboard` en el paso 2.

## 2. Llamar a `marketing_dashboard`

Parámetros (todos opcionales):

| Parámetro | Qué es |
| --- | --- |
| `meta_account_ids` | Cuentas publicitarias de Meta (varias se combinan) |
| `page_id` | Página de Facebook |
| `ig_id` | Cuenta de Instagram |
| `ga4_property_id` | Web (propiedad de Google Analytics 4) |
| `brand` | Nombre de la marca que muestra el panel |
| `period` | `last_15d` (por defecto), `last_30d`, `last_90d` o `last_180d` |

- **Cuentas:** pasa las que el usuario ya eligió en la conversación. Si no hay ninguna elegida, llama sin cuentas: cuando el usuario tiene una sola cuenta de un tipo, el servidor la usa sola.
- **Periodo:** traduce lo que pida el usuario al valor más cercano: "dos semanas" → `last_15d`, "este mes" o "el último mes" → `last_30d`, "el trimestre" o "tres meses" → `last_90d`, "seis meses" o "el semestre" → `last_180d`. Si pide más de 180 días ("el último año"), usa `last_180d` y dile en una línea que es el periodo más largo disponible. Si pide fechas concretas (por ejemplo, "octubre"), usa el periodo que las cubra y dile que puede afinar las fechas dentro del panel.
- **Marca:** si el usuario la dijo, úsala. Si no, propón una a partir de los nombres de las cuentas (sin sufijos como "S.A.S", "2" o símbolos) y pásala en `brand`. Con varias marcas: "Marca A + Marca B".

## 3. Leer la respuesta

La respuesta trae, por cada fuente, su estado: `ok`, `pending` (con `options`) o `error` (con `message`).

### Fuentes pendientes

Si alguna fuente viene como `pending`, pregunta con la herramienta de preguntas de opciones (AskUserQuestion), todas en una sola llamada (hasta 4 preguntas):

- Muestra **nombres, nunca identificadores**: el nombre de la cuenta publicitaria, el `@usuario` de Instagram, el nombre de la página, el nombre de la web.
- **Cuentas publicitarias de Meta:** `multiSelect: true`. El resto (página, Instagram, web): una sola.
- `header` de 12 caracteres como mucho: "Anuncios", "Página FB", "Instagram", "Web". Pregunta "¿Qué Instagram analizamos?", "¿Qué página de Facebook?", "¿Qué web?", "¿Qué cuentas publicitarias incluimos?".
- Ordena primero la opción más parecida al nombre de la marca y márcala "(Recomendada)".
- Si hay más de 4 opciones de un tipo, repártelas en varias preguntas ("Instagram (1/2)", "Instagram (2/2)").
- Si la herramienta de preguntas no está disponible, pregunta en texto con una lista numerada y pide que responda con los números.

Después vuelve a llamar a `marketing_dashboard` con los ids elegidos y las fuentes que ya estaban bien. Si el usuario no elige nada para una fuente, llama sin ella y di en una línea que queda fuera del panel.

### Fuentes con error o sin conectar

No bloquean el dashboard: el panel se abre con el resto. Por cada una, di en una línea qué pasa y, si es un problema de conexión, da el enlace de reconexión siguiendo el apartado "Reconexión de fuentes" del **onboarding** (`connect_source`). Si el error es de acceso a Trantor (cuenta no activa, plan sin MCP o sin créditos), sigue el apartado "Errores de acceso a Trantor" del onboarding y no ofrezcas reconectar.

## 4. Cerrar

Cuando no quede nada pendiente, responde en **una o dos líneas**: las cuentas y el periodo que muestra el panel, y la invitación al informe en texto. Por ejemplo:

> Aquí tienes el dashboard de **Mi Marca** (últimos 15 días): anuncios de MI MARCA, @mimarca, la página Mi Marca y mimarca.com. Si no ves el panel, dímelo y te lo resumo en texto.

Añade, si aplica, la línea de las fuentes que se han quedado fuera. Nada más: ni cifras, ni tablas, ni alertas.

## 5. Lecturas que pide el panel

Cuando el panel te pida la lectura de una pestaña, escríbela en el idioma del usuario siguiendo las reglas de lectura de la descripción de `marketing_dashboard`:

- Pestañas de área: de 4 a 7 puntos, cada uno con una conclusión en negrita, el dato o ejemplo que la respalda y qué hacer.
- Resumen: un plan de 4 a 6 pasos ordenados.
- Nombres reales de campañas, anuncios y publicaciones; solo lo que dicen los datos (marca las hipótesis como tales); primero los problemas que cuestan dinero o rompen la medición; no repitas las alertas automáticas de la pestaña.

## 6. Informe en texto si el panel no se ve

Si el usuario dice que no ve el panel ("no veo nada", "no me sale") o pide un resumen en texto, entrega un informe en texto **con las mismas cuentas y el mismo periodo** del dashboard, sin crear un artifact:

1. Antes de empezar, avisa en una línea de que el informe necesita varias consultas (unas dos por área) y pregunta si lo quiere completo o solo de algunas áreas.
2. Para cada área incluida, sigue su skill de análisis con esas cuentas y ese periodo: **meta-rendimiento** (y **meta-awareness** o **meta-creatividades** si el usuario las pide), **instagram**, **facebook** y **ga4**.
3. Un apartado por área con su título (Meta, Instagram, Facebook, Web), y al final un plan de 4 a 6 pasos ordenados con lo más importante de todas.
