# Consultas habituales de Search Console

Argumentos de `search_console_query` para los casos frecuentes.

En todas:

- `site_url`: el `id` exacto de la propiedad que devuelve `search_console_list_sites` (`sc-domain:mimarca.com` o `https://www.mimarca.com/`, con la barra final).
- `<inicio>` y `<fin>`: fechas `YYYY-MM-DD`; `<fin>` es por defecto 3 días antes de hoy. Para comparar, repite la misma consulta con las fechas del periodo anterior.
- La respuesta es `{rows, columns, cut, warnings}`. Cada fila trae las dimensiones pedidas y `clicks`, `impressions`, `ctr` (fracción: 0,05 = 5 %) y `position` (posición media; 1 = la primera).
- `cut: true` significa que había más filas que `limit`: dilo si afecta a la conclusión.

## Totales de la propiedad

```json
{ "site_url": "<id>", "date_from": "<inicio>", "date_to": "<fin>" }
```

Sin dimensiones: una sola fila con los totales reales (incluye las búsquedas anonimizadas). Es la referencia de clics e impresiones totales.

## Consultas (búsquedas)

```json
{ "site_url": "<id>", "date_from": "<inicio>", "date_to": "<fin>", "dimensions": ["query"], "limit": 500 }
```

La suma de las filas es menor que el total por las búsquedas anonimizadas: la respuesta lo indica en `warnings`. Pide siempre también los **totales de la propiedad** del mismo periodo.

## Páginas

```json
{ "site_url": "<id>", "date_from": "<inicio>", "date_to": "<fin>", "dimensions": ["page"], "limit": 200 }
```

Agrupar por página no pierde las búsquedas anonimizadas: la suma se acerca al total.

## Consultas de una página o sección

```json
{ "site_url": "<id>", "date_from": "<inicio>", "date_to": "<fin>", "dimensions": ["query"], "filters": ["page contains /blog/"], "limit": 200 }
```

## Países

```json
{ "site_url": "<id>", "date_from": "<inicio>", "date_to": "<fin>", "dimensions": ["country"], "limit": 50 }
```

`country` es el código ISO de 3 letras en minúsculas (`esp`, `mex`, `usa`): muéstralo con el nombre del país.

## Dispositivos

```json
{ "site_url": "<id>", "date_from": "<inicio>", "date_to": "<fin>", "dimensions": ["device"] }
```

`device`: `DESKTOP`, `MOBILE` o `TABLET`.

## Evolución por día

```json
{ "site_url": "<id>", "date_from": "<inicio>", "date_to": "<fin>", "dimensions": ["date"] }
```

Sirve para ver cuándo empezó una caída. Las fechas están en hora del Pacífico.

## Oportunidades de posición

Es la consulta **Consultas** del periodo actual. Filtra en la respuesta las filas con posición media entre 4 y 15, muchas impresiones y CTR bajo (ver la skill).
