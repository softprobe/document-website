---
title: Self-host Blackbox
---

# Self-host Blackbox

Use `blackbox up` for [local development](/en/blackbox/getting-started#run-on-your-machine). Use `blackbox serve` when you want to configure storage and run Blackbox as a service. Both serve Explorer, telemetry ingestion, the query API, and MCP from one process.

## Run one server with PostgreSQL

This example runs one Blackbox workspace on loopback. It uses a PostgreSQL database for the DuckLake catalog and a persistent directory for Parquet files. Use the executable from the [Quick start](/en/blackbox/getting-started#run-on-your-machine) and a PostgreSQL database that the Blackbox process can reach.

Save this as `blackbox.yaml`. Replace the example database credentials and warehouse path with your own.

```yaml
ducklake:
  metadata_path: "host=127.0.0.1 port=5432 dbname=blackbox user=blackbox password=REPLACE_ME"
  data_path: "/var/lib/blackbox/warehouse/"
  workspace_scope_mode: isolated
query:
  cache_dir: null
```

Give the Blackbox process write access to the warehouse directory and restrict access to the configuration file if it contains a database password. Start the server from the unpacked Blackbox directory.

```bash
CONFIG_FILE=/absolute/path/to/blackbox.yaml \
  AUTH_MODE=local \
  SOFTPROBE_LISTEN_ADDR=off \
  SOFTPROBE_BLACKBOX_UI_LISTEN_ADDR=127.0.0.1:8090 \
  ./bin/blackbox serve --roles all
```

This example uses only the Blackbox HTTP listener. Open `http://127.0.0.1:8090` for Explorer, use `http://127.0.0.1:8090/mcp` for MCP, and point OTLP/HTTP trace exporters at `http://127.0.0.1:8090/v1/traces`.

The server accepts SQLite with isolated workspace storage, or PostgreSQL with isolated or shared workspace storage. Isolated storage gives each workspace its own Parquet location. Use `AUTH_MODE=local` on loopback for single-workspace access without sign-in. For network access, configure `AUTH_MODE=supabase` with your Supabase project and serve the endpoint over HTTPS. See [CLI and configuration](/en/blackbox/cli#save-a-connection-profile) to connect the CLI to a hosted instance.

## Run Explorer with Docker Compose

The Explorer repository also provides a local Docker Compose setup with one workspace in `AUTH_MODE=local`.

### 1. Start the local stack

Clone the repository and start Explorer with Docker Compose:

```bash
git clone https://github.com/softprobe/explorer.git
cd explorer
docker compose up -d
```

Explorer starts in `AUTH_MODE=local` and opens directly into a local workspace at `http://127.0.0.1:8787` without a login screen.

### 2. Send telemetry to your local Explorer

Open `http://127.0.0.1:8787`, go to **Settings → Ingestion Keys** (or call `get_ingestion_key` / `bootstrap_project` on local MCP), and copy your Workspace Ingestion Key (`spk_...`). Point your OpenTelemetry trace exporter at the local ingest endpoint:

```bash
export OTEL_SERVICE_NAME="my-agent"
export SOFTPROBE_AGENT_NAME="my-agent"
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:8787/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

Run your application or agent, then open `http://127.0.0.1:8787` to inspect captured Sessions, spans, and traces.

### 3. Connect local MCP

Connect your coding agent to the local MCP server at `http://127.0.0.1:8787/mcp` under `blackbox-local`:

For OpenCode, run the setup command from the project directory where you want to use this server. OpenCode writes it to the project config by default.

::: code-group

```bash [Claude Code]
claude mcp remove blackbox-local 2>/dev/null; claude mcp add --transport http blackbox-local http://127.0.0.1:8787/mcp
```

```bash [Codex]
codex mcp add blackbox-local --url http://127.0.0.1:8787/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox-local": {
      "url": "http://127.0.0.1:8787/mcp"
    }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox-local": {
      "url": "http://127.0.0.1:8787/mcp"
    }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox-local --url http://127.0.0.1:8787/mcp
```

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox-local": {
      "type": "http",
      "url": "http://127.0.0.1:8787/mcp"
    }
  }
}
```

```json [Gemini CLI]
{
  "mcpServers": {
    "blackbox-local": {
      "httpUrl": "http://127.0.0.1:8787/mcp"
    }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox-local": {
      "serverUrl": "http://127.0.0.1:8787/mcp"
    }
  }
}
```

:::

When `AUTH_MODE=local` is enabled, local MCP requests use the local workspace directly and do not require OAuth sign-in. Ask your coding agent to call `list_agents` or `search_sessions` to confirm the connection.

## Switch to Managed Cloud

When you are ready for shared team workspaces, hosted storage, and OAuth-backed MCP access without running containers, sign in at [explorer.softprobe.ai](https://explorer.softprobe.ai) and follow the [Quick start](/en/blackbox/getting-started).

## Next

- [Quick start](/en/blackbox/getting-started)
- [Investigate with a coding agent](/en/blackbox/coding-agent-skills)
- [End-to-end session tracing](/en/blackbox/end-to-end-session-tracing)
