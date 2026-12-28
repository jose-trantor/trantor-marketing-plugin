---
name: meta-creatividades
description: Analiza en texto qué anuncios y creatividades de Meta Ads funcionan mejor (formato imagen, vídeo o carrusel, texto, botón y destino) comparando con el periodo anterior. Úsala cuando el usuario pregunte qué anuncios o creatividades funcionan, qué formato o copy rinde más, o qué anuncios debería pausar. Responde en el chat; no crea dashboards ni artifacts.
---

# Análisis: Meta · Creatividades

Consulta `meta_insights` a nivel de anuncio, con sus creatividades, y explica en texto qué anuncios, formatos y mensajes funcionan. No crees artifacts, páginas ni gráficos: la respuesta es texto en el chat. Si el usuario quiere verlo en un panel, usa la skill **dashboard-marketing**.

## 1. Cuentas

Sigue la skill **onboarding** con scope `meta_ads`: pregunta solo por las cuentas publicitarias y las campañas. Si en esta conversación ya están elegidas, úsalas sin volver a preguntar.

Necesitas los ids de las cuentas, la moneda y la zona horaria (de `meta_list_accounts`, que el onboarding ya ha consultado) y, si el usuario eligió campañas, sus `campaign_id`.

## 2. Periodo

- **Por defecto:** los últimos 15 días completos (de hace 15 días hasta ayer) frente a los 15 días anteriores.
- **Periodo pedido:** si el usuario dice "octubre", del 1 al 31 de octubre frente a septiembre completo; si dice "este mes", del día 1 hasta ayer frente a los mismos días del mes anterior; si dice "los últimos 30 días", 30 días hasta ayer frente a los 30 anteriores.
- Escribe siempre las fechas exactas de los dos periodos en la respuesta.

## 3. Consultas

Un análisis por defecto hace **dos llamadas** a `meta_insights`:

**Periodo actual**, con las creatividades:

```json
{
  "account_ids": ["<cuentas elegidas>"],
  "level": "ad",
  "time_increment": "all_days",
  "include_creative": true,
  "date_from": "<inicio>", "date_to": "<fin>",
  "fields": ["account_name", "campaign_name", "objective", "ad_id", "ad_name", "spend", "impressions", "reach", "inline_link_clicks", "actions", "action_values", "video_thruplay_watched_actions"],
  "action_types": ["omni_purchase", "onsite_conversion.messaging_conversation_started_7d", "landing_page_view", "link_click", "lead", "video_view"]
}
```

**Periodo anterior**, sin creatividades y con menos campos: `fields: ["account_name", "ad_id", "ad_name", "spend", "impressions", "inline_link_clicks", "actions"]`, los mismos `action_types`.

Añade `campaign_ids` si el usuario eligió campañas. Con `include_creative`, la respuesta trae un objeto `creatives` por `ad_id` con el texto principal (`body`, primeros 200 caracteres), el título, el botón (`call_to_action_type`) y el formato (`media_type`).

## 4. Cómo leer los datos

**Compara cada anuncio dentro de su tipo de campaña** (por el `objective`):

| Tipo | Objetivo | Resultado |
| --- | --- | --- |
| Tráfico | `OUTCOME_TRAFFIC`, `LINK_CLICKS` | visitas a la web (`landing_page_view`) |
| Venta web | `OUTCOME_SALES`, `OUTCOME_LEADS`, `CONVERSIONS`, `MESSAGES`, `LEAD_GENERATION`, con más visitas que conversaciones | compras (`omni_purchase`) |
| Mensajes | los mismos objetivos (o `OUTCOME_ENGAGEMENT`), con más conversaciones que visitas | conversaciones iniciadas |
| Alcance | el resto | personas alcanzadas |

No compares el coste por resultado de anuncios de tipos distintos.

**Agrupa las creatividades** para ver qué funciona, siempre dentro de un mismo tipo:

- **Formato:** imagen, vídeo o carrusel (`media_type`).
- **Destino**, por el botón: WhatsApp, Instagram Direct, perfil de Instagram o web.
- **Largo del texto**, por palabras del `body`: corto (hasta 15), medio (16 a 40) o largo (más de 40).
- Si el usuario lo pide, por **palabras del nombre del anuncio** (por ejemplo, "reseña", "promo", "evento"): propón los grupos a partir de cómo nombra sus anuncios y confírmalos antes de usarlos.

**Reglas:**

- Deja fuera los anuncios con menos del 1 % de la inversión y los grupos con poca inversión: no saques conclusiones de pocos datos.
- Un anuncio **funciona** si su coste por resultado está claramente por debajo de la media de su tipo (un 20 % o más) y **no funciona** si está claramente por encima.
- **Enganche (hook rate)** = reproducciones de 3 segundos ÷ impresiones. **Retención** = ThruPlays ÷ reproducciones de 3 segundos. Solo en vídeos.
- **CTR** = clics en el enlace ÷ impresiones. Compara el CTR de cada anuncio con su periodo anterior: si cae mucho con la misma inversión, la creatividad se está gastando.
- El alcance no se suma entre anuncios. La inversión, las impresiones, los clics y las conversiones sí.
- Todas las cantidades de dinero, en la moneda de la cuenta.

## 5. Respuesta

1. Una línea con las cuentas y los dos periodos con fechas.
2. **De 4 a 7 puntos**, cada uno con una conclusión en negrita, el dato que la respalda y qué hacer. Primero lo que cuesta dinero (anuncios caros con mucha inversión); después, qué formatos o mensajes escalar. Cita los anuncios por su nombre y, si ayuda, un fragmento de su texto. Marca las hipótesis como tales.
3. Si ayuda, una tabla corta con los 3 mejores y los 3 peores anuncios de cada tipo.

## Ahorro de consultas

Cada llamada a Trantor puede gastar un crédito del usuario:

- Pide todos los campos de un periodo en una sola consulta. No hagas llamadas de prueba ni repitas una consulta para ver su formato.
- Para preguntas de seguimiento sobre las mismas cuentas y fechas (por ejemplo, agrupar de otra forma), usa los datos que ya tienes.
- Si el usuario pide algo que necesita muchas consultas (varios periodos, desgloses por edad, ubicación o día), dile antes cuántas consultas harás y pregunta si sigue.

## Si algo falla

- **Error de conexión o de permisos de Meta:** sigue el apartado "Reconexión de fuentes" del onboarding.
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue el apartado "Errores de acceso a Trantor" del onboarding.
- **Sin anuncios con inversión en el periodo:** dilo en una línea y ofrece mirar un periodo más largo.
- Si la respuesta viene recortada (`cut: true`), sigue con lo recibido y dilo; no repitas la consulta sin que el usuario lo pida.
