---
name: meta-awareness
description: Analiza en texto las campañas de alcance y reconocimiento de Meta Ads (alcance, frecuencia, coste por 1.000 personas, reproducciones de vídeo, enganche y retención) comparando con el periodo anterior. Úsala cuando el usuario pregunte cuánta gente ven sus anuncios, por su alcance, frecuencia, CPM, notoriedad o vídeos de Meta. Responde en el chat; no crea dashboards ni artifacts.
---

# Análisis: Meta · Awareness

Consulta `meta_insights` para las campañas de reconocimiento, alcance e interacción, y explica en texto a cuánta gente llegan, cuánto cuesta y si el público se está cansando. No crees artifacts, páginas ni gráficos: la respuesta es texto en el chat. Si el usuario quiere verlo en un panel, usa la skill **dashboard-marketing**.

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
  "fields": ["account_name", "campaign_id", "campaign_name", "objective", "spend", "impressions", "reach", "frequency", "actions", "video_thruplay_watched_actions", "estimated_ad_recallers"],
  "filters": [{"field": "campaign.objective", "operator": "IN", "value": ["OUTCOME_AWARENESS", "OUTCOME_ENGAGEMENT", "REACH", "BRAND_AWARENESS", "VIDEO_VIEWS", "POST_ENGAGEMENT"]}],
  "action_types": ["video_view", "post_engagement"]
}
```

Añade `campaign_ids` si el usuario eligió campañas. `actions_video_view` son las reproducciones de 3 segundos; `video_thruplay_watched_actions` llega como lista de `{action_type, value}` con las reproducciones completas (ThruPlays).

Solo si el usuario lo pide, haz **una** consulta más del periodo actual:

- **Alcance conjunto de varias campañas:** los mismos argumentos con `level: "account"` y `fields: ["account_name", "spend", "impressions", "reach", "frequency"]`.
- **Mejores y peores anuncios:** `level: "ad"` con `ad_name` y los mismos campos.

Si no hay campañas de estos objetivos en el periodo, dilo y no hagas la consulta del periodo anterior.

## 4. Cómo leer los datos

- **Alcance y frecuencia cuentan personas distintas.** No sumes el alcance de varias campañas, cuentas ni días: la misma persona contaría varias veces. Para el alcance conjunto, consulta a nivel de cuenta (apartado 3). Frecuencia = impresiones ÷ alcance del mismo conjunto. Las impresiones, la inversión y las reproducciones sí se suman.
- **Coste por 1.000 personas alcanzadas** = inversión ÷ alcance × 1.000. **CPM** = inversión ÷ impresiones × 1.000. Recalcula los ratios a partir de los totales; no promedies ratios.
- **Enganche (hook rate)** = reproducciones de 3 segundos ÷ impresiones. **Retención** = ThruPlays ÷ reproducciones de 3 segundos. Solo tienen sentido en campañas con vídeo.
- **Frecuencia alta:** por encima de 3 en un periodo de 15 días, el público empieza a cansarse; por encima de 5, el coste por persona nueva sube. Recomienda ampliar el público o renovar creatividades.
- Compara cada campaña con su propio periodo anterior y con las demás campañas de awareness, nunca con campañas de venta, mensajes o tráfico.
- Todas las cantidades de dinero, en la moneda de la cuenta.

**Qué buscar primero:** inversión con un alcance que no crece (frecuencia que sube), coste por 1.000 personas que se dispara frente al periodo anterior, vídeos que casi nadie ve más de 3 segundos (enganche bajo) o que se abandonan enseguida (retención baja).

## 5. Respuesta

1. Una línea con las cuentas y los dos periodos con fechas: "MI MARCA, del 1 al 15 de diciembre frente al 16 al 30 de noviembre".
2. **De 4 a 7 puntos**, cada uno con una conclusión en negrita, el dato que la respalda (con el periodo anterior) y qué hacer. Primero lo que cuesta dinero; después, oportunidades. Usa los nombres reales de las campañas. Marca las hipótesis como tales.
3. Si ayuda, una tabla corta por campaña: inversión, alcance, frecuencia, coste por 1.000 personas y variación.

## Ahorro de consultas

Cada llamada a Trantor puede gastar un crédito del usuario:

- Pide todos los campos de un periodo en una sola consulta. No hagas llamadas de prueba ni repitas una consulta para ver su formato.
- Para preguntas de seguimiento sobre las mismas cuentas y fechas, usa los datos que ya tienes (también los de **meta-rendimiento** si ya se consultaron).
- Si el usuario pide algo que necesita muchas consultas (varios periodos, desgloses por edad, ubicación o día), dile antes cuántas consultas harás y pregunta si sigue.

## Si algo falla

- **Error de conexión o de permisos de Meta:** sigue el apartado "Reconexión de fuentes" del onboarding.
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue el apartado "Errores de acceso a Trantor" del onboarding.
- Si la respuesta viene recortada (`cut: true`), sigue con lo recibido y dilo; no repitas la consulta sin que el usuario lo pida.
