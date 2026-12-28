---
name: ga4
description: Analiza en texto la web con Google Analytics 4 (sesiones, canales, embudo de compra, pedidos e ingresos) comparando con el periodo anterior, y detecta problemas de medición. Úsala cuando el usuario pregunte qué tal va su web o su tienda online, de dónde viene su tráfico, cuánto vende o por qué caen las ventas. Responde en el chat; no crea dashboards ni artifacts.
---

# Análisis: Web (Google Analytics 4)

Consulta `ga4_report` y explica en texto cuánto tráfico llega, de qué canales, cuánto convierte y si la medición es fiable. No crees artifacts, páginas ni gráficos: la respuesta es texto en el chat. Si el usuario quiere verlo en un panel, usa la skill **dashboard-marketing**.

## 1. Web

Sigue la skill **onboarding** con scope `ga4`: pregunta solo por la web (propiedad de Google Analytics 4). Si en esta conversación ya está elegida, úsala sin volver a preguntar. Necesitas su id numérico (`property_id`) y su nombre.

## 2. Periodo

- **Por defecto:** los últimos 15 días completos (de hace 15 días hasta ayer) frente a los 15 días anteriores.
- **Periodo pedido:** si el usuario dice "octubre", del 1 al 31 de octubre frente a septiembre completo; si dice "este mes", del día 1 hasta ayer frente a los mismos días del mes anterior; si dice "los últimos 30 días", 30 días hasta ayer frente a los 30 anteriores.
- Escribe siempre las fechas exactas de los dos periodos en la respuesta (en formato `YYYY-MM-DD` en la consulta).

## 3. Consultas

Un análisis por defecto hace **dos llamadas** a `ga4_report`, una por periodo, con los mismos argumentos salvo las fechas:

```json
{
  "property_id": "<id>",
  "date_from": "<inicio>", "date_to": "<fin>",
  "dimensions": ["sessionDefaultChannelGroup", "sessionSourceMedium"],
  "metrics": ["sessions", "engagedSessions", "addToCarts", "checkouts", "ecommercePurchases", "purchaseRevenue"]
}
```

Con esa consulta salen los totales (suma de todas las filas), los canales (suma por `sessionDefaultChannelGroup`), las fuentes (por `sessionSourceMedium`) y el embudo.

Solo si el usuario lo pide, haz **una** consulta más del periodo actual:

- **Páginas de entrada:** `dimensions: ["landingPage"]`, `metrics: ["sessions", "engagedSessions", "addToCarts", "ecommercePurchases", "purchaseRevenue"]`.
- **Productos:** `dimensions: ["itemName"]`, `metrics: ["itemsViewed", "itemsAddedToCart", "itemsPurchased", "itemRevenue"]`.
- **Dispositivo y usuarios nuevos o recurrentes:** `dimensions: ["deviceCategory", "newVsReturning"]`.
- **Evolución por día:** `dimensions: ["date"]`, `metrics: ["sessions", "ecommercePurchases", "purchaseRevenue"]`.
- **Ciudades:** `dimensions: ["city"]`.

Si un nombre de métrica no existe, la respuesta trae la sugerencia de GA4 ("Did you mean…?"): corrígela y repite esa consulta una sola vez.

## 4. Cómo leer los datos

- **Sesiones, sesiones con interacción, carritos, pagos, pedidos e ingresos se suman** entre filas. Los usuarios no (cuentan personas): si los necesitas, pídelos en una consulta sin dimensiones.
- **Tasa de interacción** = sesiones con interacción ÷ sesiones. **Conversión** = pedidos ÷ sesiones. **Ticket medio** = ingresos ÷ pedidos.
- **Embudo:** sesiones → añadir al carrito → inicio de pago → compra. Una **caída brusca en el último paso** (muchos inicios de pago y casi ninguna compra, o compras que caen a cero mientras los pagos se mantienen) apunta a un problema de pago o de medición del evento `purchase`. Es lo primero que hay que contar: recomienda comparar con los pedidos reales de la tienda.
- **Pasarela de pago como fuente:** si una parte relevante de las ventas se atribuye a un dominio de pago (`paypal.com`, `stripe.com`, `mercadopago`, etc. en `sessionSourceMedium`), se pierde el canal real. Recomienda añadir ese dominio a las referencias no deseadas de GA4.
- Ignora las fuentes y páginas de entrada con menos de 20 sesiones en el periodo, y las ciudades con menos de 100: no dan para conclusiones.
- Si la web no tiene comercio electrónico (pedidos siempre a cero y ningún carrito), analiza solo tráfico e interacción y no hables de embudo.

**Qué buscar primero:** problemas de medición (rompen todas las demás cifras), canales que pierden muchas sesiones o ventas frente al periodo anterior, y canales con mucho tráfico y poca conversión.

## 5. Respuesta

1. Una línea con la web y los dos periodos con fechas: "mimarca.com, del 1 al 15 de diciembre frente al 16 al 30 de noviembre".
2. **De 4 a 7 puntos**, cada uno con una conclusión en negrita, el dato que la respalda (con el periodo anterior) y qué hacer. Si hay un problema de medición, va el primero y avisa de que, mientras exista, las cifras de canales no son fiables. Marca las hipótesis como tales.
3. Si ayuda, una tabla corta por canal: sesiones, pedidos, ingresos y variación.

Ejemplo de primer punto:

> **Las compras no se están midiendo desde el 8 de diciembre.** 0 compras con 46 inicios de pago (antes, 31 compras con 52 pagos). Compara con los pedidos reales de la tienda y revisa el evento `purchase`.

## Ahorro de consultas

Cada llamada a Trantor puede gastar un crédito del usuario:

- Pide todas las métricas de un periodo en una sola consulta. No hagas llamadas de prueba ni repitas una consulta para ver su formato.
- Para preguntas de seguimiento sobre la misma web y fechas (por ejemplo, "¿y cuánto trajo Instagram?"), responde con los datos que ya tienes.
- Si el usuario pide algo que necesita muchas consultas (varios periodos, varios desgloses), dile antes cuántas consultas harás y pregunta si sigue.

## Si algo falla

- **Error de conexión o de permisos de Google:** sigue el apartado "Reconexión de fuentes" del onboarding.
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue el apartado "Errores de acceso a Trantor" del onboarding.
- **Sin sesiones en el periodo:** dilo en una línea y comprueba con el usuario que es la web correcta.
