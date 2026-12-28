#!/usr/bin/env python3
"""Cliente MCP mínimo (streamable HTTP) para los comandos de desarrollo.

Solo usa la librería estándar. Lo llaman los targets de development.mk:

    python3 -I dev/mcp_client.py ping     --url URL
    python3 -I dev/mcp_client.py tools    --url URL
    python3 -I dev/mcp_client.py contract --url URL --tools-file dev/mcp-tools.txt
    python3 -I dev/mcp_client.py catalog  --url URL --md dev/mcp-catalog.md --json dev/mcp-catalog.json

El token Bearer se lee de --token o de la variable de entorno MCP_TOKEN.
Termina con código 0 si todo va bien y 1 si hay cualquier error.
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

PROTOCOL_VERSION = "2025-06-18"
CLIENT_INFO = {"name": "trantor-marketing-dev", "version": "0.1.0"}
TIMEOUT = 30


class McpError(Exception):
    """Error que se muestra tal cual al usuario."""


class McpSession:
    def __init__(self, url, token):
        self.url = url
        self.token = token
        self.session_id = None
        self.protocol_version = None
        self._next_id = 0

    # --- transporte ---------------------------------------------------------

    def _headers(self):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "Authorization": f"Bearer {self.token}",
        }
        if self.session_id:
            headers["Mcp-Session-Id"] = self.session_id
        if self.protocol_version:
            headers["MCP-Protocol-Version"] = self.protocol_version
        return headers

    def _open(self, method, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.url, data=data, method=method, headers=self._headers())
        try:
            return urllib.request.urlopen(req, timeout=TIMEOUT)
        except urllib.error.HTTPError as e:
            raise McpError(_describe_http_error(self.url, e)) from None
        except urllib.error.URLError as e:
            raise McpError(f"No se pudo conectar a {self.url}: {e.reason}") from None
        except (TimeoutError, OSError) as e:
            raise McpError(f"No se pudo conectar a {self.url}: {e}") from None

    def request(self, method, params=None):
        self._next_id += 1
        msg_id = self._next_id
        body = {"jsonrpc": "2.0", "id": msg_id, "method": method}
        if params is not None:
            body["params"] = params
        with self._open("POST", body) as resp:
            if self.session_id is None:
                self.session_id = resp.headers.get("Mcp-Session-Id")
            message = _read_response(resp, msg_id)
        if "error" in message:
            err = message["error"]
            raise McpError(f"Error JSON-RPC en {method}: {err.get('message')} (código {err.get('code')})")
        return message.get("result", {})

    def notify(self, method):
        with self._open("POST", {"jsonrpc": "2.0", "method": method}):
            pass

    def close(self):
        """Cierra la sesión en el servidor; si falla, no importa."""
        if not self.session_id:
            return
        try:
            with self._open("DELETE"):
                pass
        except McpError:
            pass

    # --- operaciones MCP ----------------------------------------------------

    def initialize(self):
        result = self.request(
            "initialize",
            {"protocolVersion": PROTOCOL_VERSION, "capabilities": {}, "clientInfo": CLIENT_INFO},
        )
        self.protocol_version = result.get("protocolVersion", PROTOCOL_VERSION)
        self.notify("notifications/initialized")
        return result

    def list_tools(self):
        tools, cursor = [], None
        while True:
            result = self.request("tools/list", {"cursor": cursor} if cursor else {})
            tools.extend(result.get("tools", []))
            cursor = result.get("nextCursor")
            if not cursor:
                return tools


def _describe_http_error(url, e):
    body = e.read().decode("utf-8", "replace")
    if e.code == 401:
        try:
            description = json.loads(body).get("error_description")
        except ValueError:
            description = None
        description = description or e.headers.get("WWW-Authenticate") or "sin detalle"
        return (
            f"El servidor {url} rechazó el token (401): {description}.\n"
            "  Genera uno nuevo con `make mcp-token USER_ID=<id>` y expórtalo como MCP_TOKEN."
        )
    snippet = body.strip().replace("\n", " ")[:300]
    return f"El servidor {url} respondió HTTP {e.code}: {snippet or e.reason}"


def _read_response(resp, msg_id):
    """Devuelve el mensaje JSON-RPC con id == msg_id, venga como JSON o como SSE."""
    content_type = resp.headers.get("Content-Type", "")
    if "text/event-stream" in content_type:
        for message in _iter_sse(resp):
            if isinstance(message, dict) and message.get("id") == msg_id:
                return message
        raise McpError("El stream SSE terminó sin respuesta del servidor")
    raw = resp.read().decode("utf-8")
    try:
        message = json.loads(raw)
    except ValueError:
        raise McpError(f"Respuesta no JSON del servidor: {raw[:200]}") from None
    if isinstance(message, list):  # batch
        message = next((m for m in message if m.get("id") == msg_id), {})
    return message


def _iter_sse(resp):
    data_lines = []
    for raw_line in resp:
        line = raw_line.decode("utf-8").rstrip("\r\n")
        if line.startswith("data:"):
            data_lines.append(line[5:].lstrip())
        elif line == "" and data_lines:
            try:
                yield json.loads("\n".join(data_lines))
            except ValueError:
                pass
            data_lines = []
    if data_lines:
        try:
            yield json.loads("\n".join(data_lines))
        except ValueError:
            pass


def _first_line(text):
    for line in (text or "").strip().splitlines():
        if line.strip():
            return line.strip()
    return ""


def _read_tools_file(path):
    names = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            name = line.split("#", 1)[0].strip()
            if name:
                names.append(name)
    return names


# --- comandos ---------------------------------------------------------------


def cmd_ping(session, args):
    result = session.initialize()
    info = result.get("serverInfo", {})
    print(f"✓ {session.url}")
    print(f"  Servidor:  {info.get('name', '?')} {info.get('version', '')}".rstrip())
    print(f"  Protocolo: {session.protocol_version}")


def cmd_tools(session, args):
    session.initialize()
    tools = sorted(session.list_tools(), key=lambda t: t["name"])
    width = max((len(t["name"]) for t in tools), default=0)
    for tool in tools:
        print(f"  {tool['name']:<{width}}  {_first_line(tool.get('description'))}")
    print(f"\n{len(tools)} tools en {session.url}")


def cmd_contract(session, args):
    try:
        required = _read_tools_file(args.tools_file)
    except OSError as e:
        raise McpError(f"No se pudo leer {args.tools_file}: {e}") from None
    session.initialize()
    available = {t["name"] for t in session.list_tools()}
    missing = [name for name in required if name not in available]
    extra = sorted(available - set(required))
    if extra:
        print(f"⚠ {len(extra)} tools del servidor no están en {args.tools_file} (no es un error):")
        for name in extra:
            print(f"    {name}")
    if missing:
        for name in missing:
            print(f"✗ {name}: está en {args.tools_file} pero el servidor no la expone")
        raise McpError(f"Faltan {len(missing)} de {len(required)} tools en {session.url}")
    print(f"✓ Las {len(required)} tools de {args.tools_file} existen en {session.url}")


def cmd_catalog(session, args):
    """Vuelca el catálogo completo de tools: JSON crudo y referencia en Markdown."""
    init = session.initialize()
    tools = sorted(session.list_tools(), key=lambda t: t["name"])
    try:
        used = set(_read_tools_file(args.tools_file))
    except OSError:
        used = set()
    server = init.get("serverInfo", {})
    catalog = {
        "url": session.url,
        "server": {"name": server.get("name"), "version": server.get("version")},
        "protocolVersion": session.protocol_version,
        "instructions": init.get("instructions"),
        "tools": tools,
    }
    if args.json:
        _write(args.json, json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")
        print(f"✓ {args.json}")
    if args.md:
        _write(args.md, _render_catalog(catalog, used, args.tools_file))
        print(f"✓ {args.md}")
    print(f"  {len(tools)} tools en {session.url}")


def _write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


# --- render Markdown del catálogo -------------------------------------------

ANNOTATION_LABELS = {
    "readOnlyHint": "solo lectura",
    "destructiveHint": "destructiva",
    "idempotentHint": "idempotente",
    "openWorldHint": "mundo abierto",
}


def _group(name):
    """Agrupa por prefijo: meta_insights → meta, google_ads_x → google_ads."""
    for prefix in ("google_ads", "google_search_console", "search_console"):
        if name.startswith(prefix + "_"):
            return prefix
    return name.split("_", 1)[0] if "_" in name else "otras"


def _md_cell(text):
    return " ".join(str(text).split()).replace("|", "\\|")


def _schema_type(schema):
    if not isinstance(schema, dict):
        return "any"
    if "$ref" in schema:
        return schema["$ref"].rsplit("/", 1)[-1]
    for key in ("anyOf", "oneOf"):
        if key in schema:
            return " \\| ".join(_schema_type(s) for s in schema[key])
    t = schema.get("type", "object" if "properties" in schema else "any")
    if isinstance(t, list):
        return " \\| ".join(t)
    if t == "array":
        return f"array<{_schema_type(schema.get('items', {}))}>"
    if schema.get("format"):
        return f"{t} ({schema['format']})"
    return t


def _schema_notes(schema):
    notes = []
    if not isinstance(schema, dict):
        return notes
    variants = [schema] + [s for k in ("anyOf", "oneOf") for s in schema.get(k, []) if isinstance(s, dict)]
    for s in variants:
        if "enum" in s:
            notes.append("valores: " + ", ".join(f"`{v}`" for v in s["enum"]))
        if "const" in s:
            notes.append(f"constante: `{s['const']}`")
        for key, label in (("minimum", "mín"), ("maximum", "máx"), ("minLength", "long. mín"),
                           ("maxLength", "long. máx"), ("minItems", "elem. mín"), ("maxItems", "elem. máx"),
                           ("pattern", "patrón")):
            if key in s:
                notes.append(f"{label}: `{s[key]}`")
        items = s.get("items")
        if isinstance(items, dict) and "enum" in items:
            notes.append("valores: " + ", ".join(f"`{v}`" for v in items["enum"]))
    if "default" in schema:
        notes.append(f"por defecto: `{json.dumps(schema['default'], ensure_ascii=False)}`")
    return notes


def _object_props(schema):
    """Propiedades de un objeto, también si viene envuelto en anyOf/array."""
    if not isinstance(schema, dict):
        return None, set()
    if schema.get("type") == "array":
        return _object_props(schema.get("items"))
    for key in ("anyOf", "oneOf"):
        for s in schema.get(key, []):
            props, req = _object_props(s)
            if props:
                return props, req
    if "properties" in schema:
        return schema["properties"], set(schema.get("required", []))
    return None, set()


def _resolve(schema, defs):
    if isinstance(schema, dict) and "$ref" in schema:
        name = schema["$ref"].rsplit("/", 1)[-1]
        if name in defs:
            merged = dict(defs[name])
            merged.update({k: v for k, v in schema.items() if k != "$ref"})
            return merged
    return schema


def _param_rows(schema, defs, prefix="", depth=0, seen=()):
    props, required = _object_props(_resolve(schema, defs))
    rows = []
    for name, sub in (props or {}).items():
        raw = sub
        sub = _resolve(sub, defs)
        full = f"{prefix}{name}"
        desc = sub.get("description") or raw.get("description") or sub.get("title") or ""
        notes = _schema_notes(sub)
        cell = "<br>".join(p for p in (_md_cell(desc), "; ".join(notes)) if p)
        rows.append(f"| `{full}` | {_schema_type(raw)} | {'sí' if name in required else 'no'} | {cell} |")
        items = raw.get("items")
        ref = raw.get("$ref") or (items.get("$ref") if isinstance(items, dict) else None)
        if depth < 3 and (ref is None or ref not in seen):
            child_prefix = f"{full}[]." if _schema_type(sub).startswith("array") else f"{full}."
            rows.extend(_param_rows(sub, defs, child_prefix, depth + 1, seen + (ref,)))
    return rows


def _schema_section(title, schema):
    if not isinstance(schema, dict) or not schema:
        return []
    defs = {**schema.get("$defs", {}), **schema.get("definitions", {})}
    rows = _param_rows(schema, defs)
    if not rows:
        return [f"**{title}:** ninguno.", ""]
    return [f"**{title}:**", "", "| Nombre | Tipo | Obligatorio | Descripción |",
            "| --- | --- | --- | --- |", *rows, ""]


def _render_tool(tool, used):
    name = tool["name"]
    lines = [f"### `{name}`", ""]
    meta = []
    title = tool.get("title") or (tool.get("annotations") or {}).get("title")
    if title:
        meta.append(f"**Título:** {title}")
    hints = [label for key, label in ANNOTATION_LABELS.items() if (tool.get("annotations") or {}).get(key)]
    if hints:
        meta.append("**Anotaciones:** " + ", ".join(hints))
    meta.append("**Usada por las skills:** " + ("sí" if name in used else "no"))
    lines += ["  \n".join(meta), ""]
    desc = (tool.get("description") or "").strip()
    lines += [desc or "_Sin descripción._", ""]
    lines += _schema_section("Parámetros", tool.get("inputSchema"))
    if tool.get("outputSchema"):
        lines += _schema_section("Salida estructurada", tool["outputSchema"])
    return lines


def _render_catalog(catalog, used, tools_file):
    tools = catalog["tools"]
    names = {t["name"] for t in tools}
    server = catalog["server"]
    groups = {}
    for t in tools:
        groups.setdefault(_group(t["name"]), []).append(t)

    out = [
        "# Referencia de tools del MCP de Trantor",
        "",
        "<!-- Generado con `make mcp-catalog`. No lo edites a mano: vuelve a generarlo. -->",
        "",
        f"- **Servidor:** {server.get('name') or '?'} {server.get('version') or ''}".rstrip(),
        f"- **URL:** `{catalog['url']}`",
        f"- **Protocolo MCP:** {catalog['protocolVersion']}",
        f"- **Tools:** {len(tools)} ({len(names & used)} usadas por las skills, según `{tools_file}`)",
        "- **JSON completo** (schemas sin resumir): `mcp-catalog.json`, junto a este archivo",
        "",
    ]
    missing = sorted(used - names)
    if missing:
        out += ["> ⚠ Estas tools están en " f"`{tools_file}` pero el servidor no las expone: "
                + ", ".join(f"`{n}`" for n in missing), ""]
    if catalog.get("instructions"):
        out += ["## Instrucciones del servidor", "", catalog["instructions"].strip(), ""]

    out += ["## Índice", "", "| Tool | Grupo | Skills | Resumen |", "| --- | --- | --- | --- |"]
    for t in tools:
        out.append(f"| [`{t['name']}`](#{t['name'].lower()}) | {_group(t['name'])} | "
                   f"{'✓' if t['name'] in used else ''} | {_md_cell(_first_line(t.get('description')))} |")
    out.append("")

    for group in sorted(groups):
        out += [f"## {group}", ""]
        for t in groups[group]:
            out += _render_tool(t, used)
    return "\n".join(out).rstrip() + "\n"


COMMANDS = {"ping": cmd_ping, "tools": cmd_tools, "contract": cmd_contract, "catalog": cmd_catalog}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Cliente MCP mínimo para desarrollo")
    parser.add_argument("command", choices=sorted(COMMANDS))
    parser.add_argument("--url", required=True, help="URL del servidor MCP")
    parser.add_argument("--token", default=os.environ.get("MCP_TOKEN"), help="Token Bearer (por defecto, $MCP_TOKEN)")
    parser.add_argument("--tools-file", default="dev/mcp-tools.txt", help="Lista de tools requeridas (contract, catalog)")
    parser.add_argument("--md", help="Ruta del Markdown de referencia (catalog)")
    parser.add_argument("--json", help="Ruta del JSON crudo del catálogo (catalog)")
    args = parser.parse_args(argv)

    if not args.token:
        print("✗ Falta el token: pasa --token o exporta MCP_TOKEN (make mcp-token USER_ID=<id>)", file=sys.stderr)
        return 1

    session = McpSession(args.url, args.token)
    try:
        COMMANDS[args.command](session, args)
    except McpError as e:
        print(f"✗ {e}", file=sys.stderr)
        return 1
    finally:
        session.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
