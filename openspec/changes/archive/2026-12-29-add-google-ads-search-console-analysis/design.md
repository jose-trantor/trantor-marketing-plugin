# Design

## Context

Ver proposal.md (Why). Las skills nuevas siguen los requisitos comunes de las skills de análisis que define `adopt-server-dashboards` (spec `area-skills`): periodo de 15 días con comparación, formato de 4 a 7 puntos y onboarding parcial.

## Goals / Non-Goals

**Goals:**
- Consultas GAQL válidas a la primera en los casos habituales, sin depender de describir el recurso cada vez.
- Cifras de Search Console que no engañen por el retraso ni por las consultas anonimizadas.

**Non-Goals:**
- Recomendaciones de puja o de estructura de cuenta de Google Ads más allá de lo que digan los datos del periodo.

## Decisions

### D1. Consultas habituales en `references/`
Cada skill lleva un `references/consultas.md` con las consultas probadas de los casos frecuentes (campañas, palabras clave, términos de búsqueda, dispositivos y edades en Google Ads; consultas, páginas y países en Search Console). La descripción del recurso solo se pide para lo que no está ahí.
*Alternativa*: describir el recurso siempre (descartado: una llamada más en cada análisis).

### D2. Comparación de periodos en Google Ads con dos consultas
Se hacen dos llamadas a `google_ads_search` con `segments.date BETWEEN` (periodo actual y anterior) en vez de una con `segments.date` seleccionado, para no recibir una fila por día y campaña.

Son 2 llamadas (y créditos) por comparación, el mínimo posible: una consulta con `segments.date` mezclaría los dos periodos fila a fila y podría cortarse por el límite de filas.

### D3. Fin del periodo de Search Console 3 días antes de hoy
El servidor avisa de que los datos llegan con 2-3 días de retraso y en hora del Pacífico. Cortar 3 días antes evita comparar un periodo incompleto con uno completo.

## Risks / Trade-offs

- [Cuentas de Google Ads con moneda distinta en la misma conversación] → Cada análisis es de una cuenta; si el usuario pide varias, se muestran por separado, sin sumar importes.
- [`google_ads_describe_resource` y el total sin `query` de Search Console añaden llamadas que pueden costar créditos] → Las consultas habituales de `references/consultas.md` evitan describir recursos. El total sin `query` solo se pide cuando el análisis agrupa por consulta.
- [Search Console sin propiedades verificadas] → `search_console_list_sites` excluye las no verificadas; el onboarding explica cómo verificar la propiedad en Search Console.
