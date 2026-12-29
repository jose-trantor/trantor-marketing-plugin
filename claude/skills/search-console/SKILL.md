---
name: search-console
description: Analiza en texto la búsqueda orgánica de la web en Google Search Console (clics, impresiones, CTR y posición media por búsqueda, página, país o dispositivo) comparando con el periodo anterior, y detecta oportunidades de SEO. Úsala cuando el usuario pregunte por qué búsquedas le encuentran en Google, cómo va su SEO o su tráfico orgánico de Google, qué páginas posicionan, por qué ha bajado en Google o qué oportunidades de posicionamiento tiene. Responde en el chat; no crea dashboards ni artifacts.
---

# Análisis: Search Console

Consulta `search_console_query` y explica en texto por qué búsquedas aparece la web en Google, cuántos clics recibe, qué gana y qué pierde, y dónde hay oportunidades. No crees artifacts, páginas ni gráficos: la respuesta es texto en el chat.

## 1. Web

Sigue la skill **onboarding** con scope `search_console`: pregunta solo por la web de Search Console. Si en esta conversación ya está elegida, úsala sin volver a preguntar. Necesitas de `search_console_list_sites` su `id` (el `site_url`, exactamente como viene) y su `name` (el que muestras al usuario).

## 2. Periodo

Los datos de Search Console llegan con 2 o 3 días de retraso y en hora del Pacífico. Para no comparar días incompletos con días completos, **el periodo termina 3 días antes de hoy** salvo que el usuario pida otras fechas:

- **Por defecto:** 15 días que terminan 3 días antes de hoy, frente a los 15 días anteriores. Por ejemplo, si hoy es 2026-12-04: del 2026-11-17 al 2026-12-01, frente al 2026-11-02 al 2026-11-16.
- **Periodo pedido:** si el usuario dice "octubre", del 1 al 31 de octubre frente a septiembre completo; si dice "este mes", del día 1 hasta 3 días antes de hoy frente a los mismos días del mes anterior; si dice "los últimos 30 días", 30 días que terminan 3 días antes de hoy frente a los 30 anteriores. Si un periodo pedido termina en los últimos 3 días, avisa de que esos días aún pueden estar incompletos.
- Las fechas de las consultas son siempre absolutas (`YYYY-MM-DD`): calcula los dos periodos a partir de la fecha de hoy.
- En la respuesta, escribe las fechas exactas de los dos periodos y explica en una frase que los últimos días aún no tienen datos completos.

## 3. Consultas

Usa las consultas de [references/consultas.md](references/consultas.md).

Un análisis por defecto ("¿por qué búsquedas me encuentran en Google?", "¿cómo va mi SEO?") hace **tres llamadas**:

1. **Totales de los dos periodos** en una sola llamada: `dimensions: ["date"]`, desde el inicio del periodo anterior hasta el fin del actual. Suma las filas de cada periodo para tener sus clics e impresiones totales, y calcula el CTR (clics ÷ impresiones). Esta llamada no agrupa por búsqueda, así que incluye las búsquedas anonimizadas, y además da la evolución por día.
2. **Consultas** (`dimensions: ["query"]`) del periodo actual.
3. **Consultas** del periodo anterior, con los mismos argumentos salvo las fechas.

Solo si el usuario lo pide, haz más consultas del periodo actual (y del anterior si pide comparar): **Páginas**, **Consultas de una página o sección**, **Países** o **Dispositivos**. Si una consulta no agrupa por `query` (páginas, países, dispositivos), su suma ya es el total y no necesita la llamada 1.

### Totales y búsquedas anonimizadas

Google oculta las búsquedas poco frecuentes por privacidad, así que **la suma de las filas por búsqueda es menor que el total**. Cuando agrupes o filtres por `query`:

- Da siempre como total el de una llamada sin la dimensión `query` (la llamada 1), nunca la suma de búsquedas.
- Avisa de la diferencia con cifras: "1.140 clics en total; 320 vienen de búsquedas que Google no muestra por privacidad".
- Si la respuesta trae `warnings`, tenlos en cuenta, pero no los copies tal cual.

## 4. Cómo leer los datos

- **Se suman** clics e impresiones. **No se suman** CTR ni posición media: el CTR se recalcula (clics ÷ impresiones) y la posición media de un grupo es la media ponderada por impresiones.
- **CTR** viene como fracción: 0,034 = 3,4 %. **Posición** 1 es el primer resultado; una posición media de 8 está al final de la primera página.
- **Búsquedas que ganan y pierden:** cruza las filas por `query` entre los dos periodos y ordena por diferencia de clics. Destaca las que más ganan y más pierden, y si pierden por posición (la posición empeora) o por demanda (caen las impresiones con la posición estable).
- **Búsquedas de marca:** separa las que contienen el nombre de la marca o la web de las genéricas; las de marca dependen de la notoriedad, no del SEO.
- **Oportunidades de posición:** búsquedas con posición media **entre 4 y 15**, muchas impresiones (de las que más tiene la web) y **CTR bajo** para su posición. Están cerca de los primeros resultados: mejorar la página que posiciona (título, descripción, contenido que responda a la búsqueda) puede traer muchos clics. Si necesitas saber qué página posiciona, usa **Consultas de una página o sección** o pide **Páginas**.
- **Caída general:** si caen los clics de casi todas las búsquedas a la vez, mira la evolución por día de la llamada 1 para fechar el inicio; puede ser una actualización de Google, un problema técnico de la web o la temporada. Márcalo como hipótesis.
- Ignora las búsquedas con menos de 10 impresiones en el periodo para sacar conclusiones.

**Qué buscar primero:** caídas fuertes de clics totales, búsquedas o páginas importantes que pierden posiciones, y oportunidades de posición con muchas impresiones.

## 5. Respuesta

1. Una línea con la web y los dos periodos con fechas, y por qué terminan hace 3 días: "mimarca.com, del 2026-11-17 al 2026-12-01 frente al 2026-11-02 al 2026-11-16 (los últimos días aún no tienen datos completos en Search Console)".
2. **De 4 a 7 puntos**, cada uno con una conclusión en negrita, el dato que la respalda (con el periodo anterior) y qué hacer. Marca las hipótesis como tales. Uno de ellos, o una nota al final, explica el total y la parte de búsquedas anonimizadas.
3. Si ayuda, una tabla corta de búsquedas: clics, impresiones, CTR, posición y variación de clics.

Ejemplo de punto:

> **"zapatillas trail mujer" está a punto de entrar en los primeros resultados.** 4.800 impresiones y solo 1,1 % de CTR en posición media 7,4. Mejora el título y la descripción de la página de zapatillas de trail para que respondan a esa búsqueda.

## Ahorro de consultas

Cada llamada a Trantor puede gastar un crédito del usuario:

- Haz las tres llamadas del análisis por defecto y no más, salvo que el usuario pida otro desglose. No hagas llamadas de prueba ni repitas una consulta para ver su formato.
- La llamada sin `query` solo hace falta cuando el análisis agrupa o filtra por búsqueda.
- Para preguntas de seguimiento sobre la misma web y fechas, responde con los datos que ya tienes.
- Si el usuario pide algo que necesita muchas consultas (varios periodos, varios desgloses), dile antes cuántas consultas harás y pregunta si sigue.

## Si algo falla

- **Error de conexión o de permisos de Google:** sigue el apartado "Reconexión de fuentes" del onboarding (`connector_type: "google_search_console"`).
- **Error de acceso a Trantor** (cuenta no activa, plan sin MCP, sin créditos): sigue el apartado "Errores de acceso a Trantor" del onboarding.
- **Sin filas en el periodo:** dilo en una línea y comprueba con el usuario que es la web correcta. Si la propiedad es nueva, Search Console puede tardar unos días en tener datos.
