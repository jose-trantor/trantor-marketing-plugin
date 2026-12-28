---
name: instagram
description: Analiza en texto la cuenta de Instagram (alcance, visualizaciones, interacciones, seguidores y mejores y peores publicaciones) comparando con el periodo anterior. Úsala cuando el usuario pregunte cómo va su Instagram, qué publicaciones o reels funcionaron mejor, cuánta gente le ve o si gana seguidores. Responde en el chat; no crea dashboards ni artifacts.
---

# Análisis: Instagram

Consulta `instagram_insights`, `instagram_media` e `instagram_profile` y explica en texto cómo va la cuenta y qué publicaciones funcionan. No crees artifacts, páginas ni gráficos: la respuesta es texto en el chat. Si el usuario quiere verlo en un panel, usa la skill **dashboard-marketing**.

## 1. Cuenta

Sigue la skill **onboarding** con scope `instagram`: pregunta solo por la cuenta de Instagram. Si en esta conversación ya está elegida, úsala sin volver a preguntar. Necesitas su id (`ig_id`) y su `@usuario`.

## 2. Periodo

- **Por defecto:** los últimos 15 días completos (de hace 15 días hasta ayer) frente a los 15 días anteriores.
- **Periodo pedido:** si el usuario dice "octubre", del 1 al 31 de octubre frente a septiembre completo; si dice "este mes", del día 1 hasta ayer frente a los mismos días del mes anterior; si dice "los últimos 30 días", 30 días hasta ayer frente a los 30 anteriores.
- Escribe siempre las fechas exactas de los dos periodos en la respuesta.

## 3. Consultas

Un análisis por defecto hace **cuatro llamadas**, como mucho una por tool y periodo. Hazlas a la vez:

1. `instagram_insights`, periodo actual, totales del periodo:

   ```json
   {"ig_id": "<id>", "granularity": "total", "date_from": "<inicio>", "date_to": "<fin>",
    "metrics": ["reach", "views", "total_interactions", "likes", "comments", "shares", "saves", "accounts_engaged", "profile_links_taps"]}
   ```

2. `instagram_insights`, periodo anterior: los mismos argumentos con sus fechas.
3. `instagram_media`, periodo actual: `{"ig_id": "<id>", "date_from": "<inicio>", "date_to": "<fin>"}`. Con las métricas por defecto trae, por publicación, alcance, visualizaciones, me gusta, comentarios, compartidos, guardados e interacciones, además del texto, el tipo y el enlace.
4. `instagram_profile`: `{"ig_id": "<id>"}` (seguidores y número de publicaciones actuales).

Solo si el usuario lo pide, haz **una** consulta más:

- **Nuevos seguidores por día:** `instagram_insights` con `metrics: ["follower_count"]`, `granularity: "day"` y los últimos 30 días.
- **Alcance a no seguidores:** `instagram_insights` con `metrics: ["reach"]`, `granularity: "total"` y `breakdown: "follow_type"`.
- **Publicaciones del periodo anterior:** `instagram_media` con sus fechas, para comparar publicación a publicación.

## 4. Cómo leer los datos

- **Alcance (`reach`) y cuentas que interactúan (`accounts_engaged`) cuentan personas distintas.** El alcance del periodo no es la suma de los días ni la suma del alcance de las publicaciones: usa el total de la consulta con `granularity: "total"`. Las visualizaciones, interacciones, me gusta, comentarios, compartidos y guardados sí se suman.
- **Tasa de interacción** de cada publicación = interacciones ÷ alcance de esa publicación. Úsala para comparar publicaciones con alcances distintos.
- **% de alcance a no seguidores** = alcance a no seguidores ÷ alcance total (con el desglose `follow_type`). Un porcentaje alto indica que el contenido llega a gente nueva.
- **Nuevos seguidores** solo existen para los últimos 30 días: Meta no guarda más. Si el periodo es más largo, dilo.
- **Mejores y peores publicaciones:** ordénalas por alcance y por tasa de interacción. Mira si hay un patrón en el tipo (reel, carrusel, imagen) o en el tema del texto. Si propones un patrón por tema, márcalo como hipótesis.
- Compara también cuánto se publicó: menos publicaciones suele explicar menos alcance.

**Qué buscar primero:** caídas fuertes de alcance o visualizaciones frente al periodo anterior y su causa probable (menos publicaciones, otro tipo de contenido), el tipo de publicación que más alcance da y los guardados y compartidos, que indican contenido útil.

## 5. Respuesta

1. Una línea con la cuenta y los dos periodos con fechas: "@mimarca, del 1 al 15 de diciembre frente al 16 al 30 de noviembre".
2. **De 4 a 7 puntos**, cada uno con una conclusión en negrita, el dato que la respalda (con el periodo anterior) y qué hacer. Cita las publicaciones por su fecha y el inicio de su texto, con su enlace. Marca las hipótesis como tales.
3. Si ayuda, una tabla corta con las 3 mejores y las 3 peores publicaciones.

## Ahorro de consultas

Cada llamada a Trantor puede gastar un crédito del usuario:

- Pide todas las métricas de un periodo en una sola consulta. No hagas llamadas de prueba ni repitas una consulta para ver su formato.
- Para preguntas de seguimiento sobre la misma cuenta y fechas (por ejemplo, "¿cuál tuvo más alcance?"), responde con los datos que ya tienes, sin volver a llamar a `instagram_media`.
- Si el usuario pide algo que necesita muchas consultas (varios periodos, historias, varios desgloses), dile antes cuántas consultas harás y pregunta si sigue.

## Si algo falla

- **Error de conexión o de permisos:** sigue el apartado "Reconexión de fuentes" del onboarding.
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue el apartado "Errores de acceso a Trantor" del onboarding.
- **Métricas que faltan** (vienen en `warnings`): sigue sin ellas y dilo en una línea.
