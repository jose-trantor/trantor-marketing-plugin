---
name: google-ads
description: Analiza en texto la cuenta de Google Ads (campañas, grupos de anuncios, anuncios, palabras clave y términos de búsqueda) comparando con el periodo anterior (inversión, clics, conversiones, coste por conversión, ROAS y cuota de impresiones). Úsala cuando el usuario pregunte cómo van sus campañas de Google Ads o de búsqueda de pago, en qué búsquedas o palabras clave gasta sin vender, qué palabras clave negativizar o qué anuncios funcionan. Responde en el chat; no crea dashboards ni artifacts.
---

# Análisis: Google Ads

Consulta `google_ads_search` y explica en texto cuánto se invierte, qué devuelve y dónde se pierde dinero. No crees artifacts, páginas ni gráficos: la respuesta es texto en el chat.

## 1. Cuenta

Sigue la skill **onboarding** con scope `google_ads`: pregunta solo por la cuenta de Google Ads. Si en esta conversación ya está elegida, úsala sin volver a preguntar. Necesitas de `google_ads_list_customers` su `id` (el `customer_id`), su `name`, su `currency_code` y su `is_manager`.

### Cuentas de administrador

Una cuenta de administrador (`is_manager: true`) no tiene campañas propias: no consultes sus métricas. Lista sus cuentas cliente con la consulta "Cuentas cliente de una cuenta de administrador" de [references/consultas.md](references/consultas.md) y pregunta cuál analizar (una), mostrando su `descriptive_name` y su moneda. Si solo hay una, úsala y dilo en una línea. Usa el `customer_client.id` elegido como `customer_id` y su `currency_code` como moneda.

### Varias cuentas

Cada análisis es de una cuenta. Si el usuario pide varias, analízalas por separado y no sumes importes de cuentas con monedas distintas.

## 2. Periodo

- **Por defecto:** los últimos 15 días completos (de hace 15 días hasta ayer) frente a los 15 días anteriores.
- **Periodo pedido:** si el usuario dice "octubre", del 1 al 31 de octubre frente a septiembre completo; si dice "este mes", del día 1 hasta ayer frente a los mismos días del mes anterior; si dice "los últimos 30 días", 30 días hasta ayer frente a los 30 anteriores.
- Filtra siempre con `segments.date BETWEEN '<inicio>' AND '<fin>'` (fechas `YYYY-MM-DD`). Sin condición de fecha, las métricas son de toda la vida de la campaña.
- Escribe siempre las fechas exactas de los dos periodos en la respuesta.

## 3. Consultas

Usa las consultas de [references/consultas.md](references/consultas.md): ya tienen los campos correctos para cada recurso.

**Comparación de periodos: dos consultas.** Haz una llamada a `google_ads_search` por periodo, con los mismos argumentos salvo las fechas de `segments.date BETWEEN`. No selecciones `segments.date` para comparar: devolvería una fila por día y campaña, mezclaría los periodos y podría cortarse por el límite de filas. Selecciona `segments.date` solo si el usuario pide la evolución diaria.

Según la pregunta:

| Pregunta | Consultas |
| --- | --- |
| "¿Cómo van mis campañas?" (análisis por defecto) | **Campañas**, periodo actual y anterior (2 llamadas) |
| "¿En qué búsquedas gasto sin vender?", "¿qué negativizo?" | **Términos de búsqueda**, periodo actual (1 llamada) |
| Palabras clave, nivel de calidad | **Palabras clave**, periodo actual; añade el anterior solo si pide comparar |
| Anuncios que funcionan | **Anuncios**, periodo actual |
| Grupos de anuncios | **Grupos de anuncios**, periodo actual y anterior |
| Dispositivos o edades | **Dispositivos** o **Edades**, periodo actual |

### Recursos y campos que no están en las consultas habituales

No adivines nombres de recursos ni de campos:

1. Si no sabes qué recurso usar, llama a `google_ads_list_resources` (los que tienen `reporting: true` aceptan métricas).
2. Antes de consultar un recurso o un campo que no esté en `references/consultas.md`, llama a `google_ads_describe_resource` con ese recurso y usa solo los campos, segmentos y métricas que devuelve.
3. Si `google_ads_search` rechaza un campo y sugiere alternativas, corrige la consulta con la sugerencia y reintenta **una sola vez**. Si vuelve a fallar, dile al usuario en una línea qué no se ha podido consultar.

## 4. Cómo leer los datos

- **Importes:** `metrics.cost_micros`, `metrics.average_cpc`, `metrics.cost_per_conversion`, `campaign_budget.amount_micros` y cualquier campo terminado en `_micros` vienen en millonésimas: divide entre 1.000.000 y muéstralos con la moneda de la cuenta (`currency_code`), con dos decimales y el formato del usuario. Ejemplo: `metrics.cost_micros: 125430000` en una cuenta en EUR son **125,43 €**. `metrics.conversions_value` ya viene en la moneda, sin micros.
- **Se suman** entre filas: impresiones, clics, coste, conversiones y valor de conversión. **No se suman** CTR, CPC medio, coste por conversión ni cuotas de impresiones: recalcúlalos con los totales (CTR = clics ÷ impresiones, CPC = coste ÷ clics, coste por conversión = coste ÷ conversiones, ROAS = valor de conversión ÷ coste).
- `metrics.conversions` puede tener decimales (atribución): redondea a un decimal al mostrarla.
- **Compara cada campaña con las de su tipo** (`campaign.advertising_channel_type`): búsqueda con búsqueda, Performance Max con Performance Max. No compares costes por conversión entre tipos distintos.
- **Cuota de impresiones (campañas de búsqueda):** si la campaña es rentable y pierde mucha cuota por presupuesto (`search_budget_lost_impression_share` alto), le falta presupuesto; si la pierde por ranking, revisa pujas, calidad y anuncios.
- **Términos de búsqueda que gastan sin vender:** los que tienen coste y 0 conversiones, ordenados por coste. Señala primero los que gastan más que el coste por conversión medio de su campaña y propón **añadirlos como palabras clave negativas** (si el término no tiene relación con lo que vende). No propongas negativizar los que ya tienen `status` `EXCLUDED`. Si un término convierte bien y su `status` es `NONE`, propón añadirlo como palabra clave.
- **Medición:** si hay clics en todas las campañas y las conversiones caen a cero o casi frente al periodo anterior, probablemente se ha roto la medición de conversiones. Es lo primero que hay que contar: recomienda revisar las acciones de conversión en Google Ads.
- Ignora las filas con menos de 10 clics en el periodo para sacar conclusiones de coste por conversión: no dan para conclusiones.

**Qué buscar primero:** problemas de medición, dinero gastado sin conversiones (campañas, palabras clave o términos), campañas rentables limitadas por presupuesto y caídas fuertes frente al periodo anterior.

## 5. Respuesta

1. Una línea con la cuenta, la moneda y los dos periodos con fechas: "Mi Marca (EUR), del 1 al 15 de diciembre frente al 16 al 30 de noviembre".
2. **De 4 a 7 puntos**, cada uno con una conclusión en negrita, el dato que la respalda (con el periodo anterior) y qué hacer. Si hay un problema de medición, va el primero. Marca las hipótesis como tales.
3. Si ayuda, una tabla corta por campaña: inversión, clics, conversiones, coste por conversión (o ROAS) y variación.

Ejemplo de punto:

> **"Zapatillas gratis" se lleva 84,20 € sin una sola venta.** 61 clics y 0 conversiones del 1 al 15 de diciembre en la campaña Búsqueda · Genérica (su coste por conversión medio es 22,40 €). Añádelo como palabra clave negativa de frase: "gratis".

## Ahorro de consultas

Cada llamada a Trantor puede gastar un crédito del usuario:

- Usa las consultas de `references/consultas.md` y pide todos los campos de un periodo y nivel en una sola consulta. No hagas llamadas de prueba ni repitas una consulta para ver su formato.
- Llama a `google_ads_describe_resource` solo para lo que no está en `references/consultas.md`.
- Para preguntas de seguimiento sobre la misma cuenta y fechas, responde con los datos que ya tienes.
- Si el usuario pide algo que necesita muchas consultas (varios periodos, varios niveles, varias cuentas), dile antes cuántas consultas harás y pregunta si sigue.

## Si algo falla

- **Error de conexión o de permisos de Google Ads:** sigue el apartado "Reconexión de fuentes" del onboarding (`connector_type: "google_ads"`).
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue el apartado "Errores de acceso a Trantor" del onboarding.
- **Sin filas en el periodo:** dilo en una línea y comprueba con el usuario que es la cuenta correcta y que tenía campañas activas en esas fechas.
