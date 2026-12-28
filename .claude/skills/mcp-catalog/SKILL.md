---
name: mcp-catalog
description: Genera o actualiza la referencia de las tools que expone el servidor MCP de Trantor (skull-api) en dev/mcp-catalog.md y dev/mcp-catalog.json, con descripciones completas, parámetros, salida y anotaciones, y resume qué ha cambiado desde la versión anterior. Úsala cuando el usuario pida actualizar, regenerar o revisar el catálogo o la documentación de las tools del MCP, quiera saber qué tools hay o qué parámetros aceptan, o antes de diseñar una skill o un cambio que dependa de tools que todavía no usa el plugin.
---

# Catálogo de tools del MCP de Trantor

El catálogo es la referencia del proyecto sobre lo que ofrece el MCP externo. Vive en el repo (no forma parte de los zips):

- `dev/mcp-catalog.md`: referencia legible. Índice, un apartado por grupo de tools (`meta`, `ga4`, `instagram`, `page`, `google_ads`…), descripción completa, tabla de parámetros (tipo, obligatorio, valores, por defecto), salida estructurada y si alguna skill la usa ya (según `dev/mcp-tools.txt`).
- `dev/mcp-catalog.json`: respuesta cruda de `initialize` + `tools/list`, con los schemas sin resumir. Es la fuente de verdad cuando la tabla del Markdown no basta (schemas anidados, `$defs`, `anyOf`).

Lo genera `make mcp-catalog` (comando `catalog` de `dev/mcp_client.py`). **No edites esos archivos a mano**: vuelve a generarlos.

## Pasos

### 1. Elige el servidor

Usa el que indique el usuario. Si no dice nada, usa **staging**: es donde aparecen antes las tools nuevas y donde se pueden generar tokens en local.

| Servidor | Variables                  | Token                                                         |
| -------- | -------------------------- | ------------------------------------------------------------- |
| local    | `MCP_TARGET=local`         | `make mcp-token USER_ID=<id>` (skull-api corriendo en :8001)  |
| staging  | `MCP_TARGET=staging`       | `make mcp-token MCP_TARGET=staging USER_ID=<id>` (AWS SSM)    |
| prod     | `MCP_TARGET=prod`          | No se generan en local: el usuario tiene que darte uno         |

El catálogo de `tools/list` no depende del usuario, pero el token sí tiene que ser válido.

### 2. Consigue el token

Las variables de entorno no se conservan entre llamadas a Bash, así que genera el token y el catálogo **en el mismo comando**.

- Si `MCP_TOKEN` ya está en el entorno, úsalo tal cual.
- Si no, pide al usuario un `USER_ID` (o el token, para prod). No te inventes uno.

### 3. Genera el catálogo

```sh
# con token ya exportado
make mcp-catalog MCP_TARGET=staging

# generando el token en el mismo comando
MCP_TOKEN=$(make --no-print-directory mcp-token MCP_TARGET=staging USER_ID=<id> \
  | grep -E '^eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+$' | head -1) \
  && [ -n "$MCP_TOKEN" ] && MCP_TOKEN=$MCP_TOKEN make mcp-catalog MCP_TARGET=staging
```

No imprimas el token en tu respuesta. Si falla con 401, el token ha caducado o es de otro entorno: genera otro. Si falla la conexión en local, recuerda al usuario que arranque skull-api (`make -C ../skull-api run`).

### 4. Revisa qué ha cambiado

Compara con la versión del repo:

```sh
git diff --stat -- dev/mcp-catalog.json dev/mcp-catalog.md
git diff -- dev/mcp-catalog.json
```

Si los archivos son nuevos (no hay diff), resume el contenido en lugar de los cambios. Para listar altas y bajas de tools de forma fiable:

```sh
python3 -I -c 'import json,subprocess,sys
new={t["name"] for t in json.load(open("dev/mcp-catalog.json"))["tools"]}
try: old={t["name"] for t in json.loads(subprocess.run(["git","show","HEAD:dev/mcp-catalog.json"],capture_output=True,text=True,check=True).stdout)["tools"]}
except Exception: old=set()
print("nuevas:",sorted(new-old)); print("eliminadas:",sorted(old-new))'
```

### 5. Informa

Resume en pocas líneas:

- Servidor, versión y número de tools.
- Tools nuevas, eliminadas y con cambios en parámetros (obligatorios nuevos, parámetros renombrados o eliminados, enums cambiados).
- **Riesgos para las skills**: el aviso ⚠ del principio de `dev/mcp-catalog.md` lista las tools de `dev/mcp-tools.txt` que el servidor ya no expone. Si una tool usada por alguna skill cambia de parámetros, busca dónde la usan (`grep -rn <tool> claude/skills chatgpt/skills`) y dilo.
- Tools nuevas que podrían interesar al plugin, en una línea cada una.

No hagas commit salvo que el usuario lo pida. Si se hace, que vaya en un commit propio (`docs: Update MCP tools catalog`).

## Cómo usar el catálogo después

Cuando diseñes o implementes una skill, una propuesta de OpenSpec o un dataset del dashboard que llame a tools del MCP:

1. Lee `dev/mcp-catalog.md` (el índice primero, luego el apartado de cada tool) en lugar de suponer nombres o parámetros.
2. Si necesitas el detalle exacto de un schema, búscalo en `dev/mcp-catalog.json`.
3. Si el catálogo parece desactualizado (falta una tool que el usuario menciona, o tiene más de unas semanas), regéneralo con esta skill antes de seguir.
4. Si una skill empieza a usar una tool nueva, añádela a `dev/mcp-tools.txt` en el mismo cambio.
