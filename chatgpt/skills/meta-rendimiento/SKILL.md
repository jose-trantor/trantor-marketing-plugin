---
name: meta-rendimiento
description: Analiza en texto el rendimiento de las campañas de Meta Ads (inversión, resultados, coste por resultado, ROAS, CTR) comparando con el periodo anterior. Úsala cuando el usuario pregunte cómo van sus campañas o anuncios de Meta, Facebook Ads o Instagram Ads, cuánto gasta, qué campaña funciona o cuál le sale cara. Responde en el chat; no crea dashboards ni artifacts.
---

# Análisis: Meta · Rendimiento

Consulta `meta_insights` y explica en texto qué campañas dan resultados, cuánto cuestan y qué hacer. No crees artifacts, páginas ni gráficos: la respuesta es texto en el chat. Si el usuario quiere verlo en un panel, usa la skill **dashboard-marketing**.

## 1. Cuentas

Sigue la skill **onboarding** con scope `meta_ads`: pregunta solo por las cuentas publicitarias y las campañas. Si en esta conversación ya están elegidas, úsalas sin volver a preguntar.

Necesitas los ids de las cuentas, la moneda y la zona horaria (de `meta_list_accounts`, que el onboarding ya ha consultado) y, si el usuario eligió campañas, sus `campaign_id`.

## 2. Periodo

- **Por defecto:** los últimos 15 días completos (de hace 15 días hasta ayer) frente a los 15 días anteriores.
- **Periodo pedido:** si el usuario dice "octubre", del 1 al 31 de octubre frente a septiembre completo; si dice "este mes", del día 1 hasta ayer frente a los mismos días del mes anterior; si dice "los últimos 30 días", 30 días hasta ayer frente a los 30 anteriores.
- Escribe siempre las fechas exactas de los dos periodos en la respuesta.

## 3. Consultas

Un análisis por defecto hace **dos llamadas** a `meta_insights`, una por periodo, con los mismos argumentos salvo las fechas:

```json
{
  "account_ids": ["<cuentas elegidas>"],
  "level": "campaign",
  "time_increment": "all_days",
  "date_from": "<inicio>", "date_to": "<fin>",
  "fields": ["account_name", "campaign_id", "campaign_name", "objective", "spend", "impressions", "reach", "frequency", "inline_link_clicks", "actions", "action_values"],
  "action_types": ["omni_purchase", "onsite_conversion.messaging_conversation_started_7d", "landing_page_view", "link_click", "lead", "omni_add_to_cart", "omni_initiated_checkout"]
}
```

Añade `campaign_ids` si el usuario eligió campañas. Las acciones llegan como columnas `actions_<tipo>` (cantidad) y `action_values_<tipo>` (valor en la moneda de la cuenta).

Solo si el usuario lo pide (mejores y peores anuncios, evolución por día), haz **una** consulta más del periodo actual: `level: "ad"` con `ad_name` y los mismos campos, o `level: "account"` con `time_increment: "1"`.

## 4. Cómo leer los datos

**Tipo de campaña.** Clasifica cada campaña por su `objective` y compárala solo con las de su tipo:

| Tipo | Objetivo | Resultado | Coste por resultado |
| --- | --- | --- | --- |
| Tráfico | `OUTCOME_TRAFFIC`, `LINK_CLICKS` | visitas a la web (`landing_page_view`) | coste por visita |
| Venta web | `OUTCOME_SALES`, `OUTCOME_LEADS`, `CONVERSIONS`, `MESSAGES`, `LEAD_GENERATION`, con más visitas a la web que conversaciones | compras (`omni_purchase`) e ingresos | coste por compra y ROAS (ingresos ÷ inversión) |
| Mensajes | los mismos objetivos (o `OUTCOME_ENGAGEMENT`), con más conversaciones que visitas | conversaciones iniciadas (`onsite_conversion.messaging_conversation_started_7d`) | coste por conversación |
| Alcance | el resto | personas alcanzadas | coste por 1.000 personas |

- **No compares costes por resultado entre tipos distintos:** el coste de un mensaje no se compara con el de una compra. Da el resultado y el coste de cada tipo por separado.
- Una campaña **funciona** si su coste por resultado está claramente por debajo de la media de su tipo (un 20 % o más), y **no funciona** si está claramente por encima. Con muy poca inversión (menos del 5 % del total), di que no hay datos para juzgarla.
- **CTR y CPC:** usa los clics en el enlace (`inline_link_clicks`): CTR = clics ÷ impresiones; CPC = inversión ÷ clics. Recalcula los ratios a partir de los totales; no sumes ni promedies ratios.
- **Alcance y frecuencia** cuentan personas distintas: no los sumes entre campañas ni cuentas. Si hace falta el alcance conjunto, pídelo con `level: "account"`. La inversión, las impresiones, los clics y las conversiones sí se suman.
- Todas las cantidades de dinero, en la moneda de la cuenta.

**Qué buscar primero:** inversión sin resultados, campañas que han encarecido mucho su coste por resultado frente al periodo anterior, ventas web con ROAS por debajo de 1, campañas de venta sin compras medidas (posible problema del píxel) y frecuencias por encima de 4 en campañas de mensajes, venta o tráfico (cansancio del público).

## 5. Respuesta

1. Una línea con las cuentas y los dos periodos con fechas: "MI MARCA, del 1 al 15 de diciembre frente al 16 al 30 de noviembre".
2. **De 4 a 7 puntos**, cada uno con una conclusión en negrita, el dato que la respalda (con el periodo anterior) y qué hacer. Primero lo que cuesta dinero o rompe la medición; después, oportunidades. Usa los nombres reales de las campañas. Marca las hipótesis como tales ("posiblemente", "habría que comprobar").
3. Si ayuda, una tabla corta por tipo de campaña: inversión, resultados, coste por resultado y variación.

Ejemplo de punto:

> **«Mensajes Navidad» trae conversaciones a la mitad de coste que el resto.** €1,20 por conversación frente a €2,40 de media en mensajes (antes, €1,50). Súbele el presupuesto un 20-30 % cada pocos días.

## Ahorro de consultas

Cada llamada a Trantor puede gastar un crédito del usuario:

- Pide todos los campos de un periodo en una sola consulta. No hagas llamadas de prueba ni repitas una consulta para ver su formato.
- Para preguntas de seguimiento sobre las mismas cuentas y fechas, usa los datos que ya tienes.
- Si el usuario pide algo que necesita muchas consultas (varios periodos, desgloses por edad, ubicación o día, muchas cuentas por separado), dile antes cuántas consultas harás y pregunta si sigue.

## Si algo falla

- **Error de conexión o de permisos de Meta:** sigue el apartado "Reconexión de fuentes" del onboarding.
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue el apartado "Errores de acceso a Trantor" del onboarding.
- **Sin inversión en el periodo:** dilo en una línea y ofrece mirar un periodo más largo.
- Si la respuesta viene recortada (`cut: true`), sigue con lo recibido y dilo; no repitas la consulta sin que el usuario lo pida.
