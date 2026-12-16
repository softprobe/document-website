---
title: Self-host Blackbox
---

# Self-host Blackbox

Run Blackbox on your infrastructure to keep recorded sessions in storage you manage. Each deployment provides Explorer, telemetry ingestion, the query API, and MCP.

## Choose a deployment

| Where you want to run Blackbox | What to use |
| --- | --- |
| Kubernetes | [Install with Helm](/en/blackbox/install-helm). Run one pod with SQLite or use PostgreSQL to scale workloads independently. |
| A server you manage | [Run one server with PostgreSQL](#run-one-server-with-postgresql). Use the Blackbox executable and a persistent Parquet directory. |
| A local container | [Run Explorer in Docker](#run-explorer-with-docker-compose). Start Blackbox with its built-in Explorer and a SQLite catalog. |

To try Blackbox on your machine with the executable, follow [Run Blackbox locally](/en/blackbox/getting-started#run-on-your-machine).

## Run one server with PostgreSQL

Start with one workspace on loopback and send telemetry directly to it. Blackbox uses a PostgreSQL database for the DuckLake catalog and a persistent directory for Parquet files. Use the executable from [Quick start](/en/blackbox/getting-started#run-on-your-machine) and a PostgreSQL database that the Blackbox process can reach.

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

With `AUTH_MODE=local`, apps send telemetry directly and users open Explorer and MCP without signing in. For a deployment reachable by your team, configure `AUTH_MODE=supabase` with your Supabase project and serve the endpoint over HTTPS. See [Configuration](/en/blackbox/configuration#save-a-connection-profile) for terminal access to an authenticated instance.

The server accepts SQLite with isolated workspace storage, or PostgreSQL with isolated or shared workspace storage. Isolated storage gives each workspace its own Parquet location.

## Run Explorer in Docker {#run-explorer-with-docker-compose}

Build the Blackbox image on a Linux machine with Docker and the [Blackbox build requirements](https://github.com/softprobe/blackbox#readme).

### 1. Start the local stack

Clone Blackbox, build the image, and start it with a persistent data volume.

```bash
git clone https://github.com/softprobe/blackbox.git
cd blackbox
make image IMAGE=blackbox:local
docker run -d --name blackbox -p 127.0.0.1:8090:8090 \
  -v blackbox-data:/home/softprobe blackbox:local \
  /app/bin/blackbox up --host 0.0.0.0 --otlp-http-port 0 --otlp-grpc-port 0
```

Open `http://127.0.0.1:8090`. With `AUTH_MODE=local`, Explorer opens your workspace without a sign-in prompt.

### 2. Send telemetry to your local Explorer

Point your OpenTelemetry trace exporter at the local ingest endpoint.

```bash
export OTEL_SERVICE_NAME="my-agent"
export SOFTPROBE_AGENT_NAME="my-agent"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:8090/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

Run your app or agent. Open Explorer to inspect the captured sessions, spans, and traces.

### 3. Connect local MCP

Connect your coding agent to `http://127.0.0.1:8090/mcp`. For OpenCode, run the command from your project directory so it saves the server to your project configuration.

::: code-group

```bash [Claude Code]
claude mcp remove blackbox-local 2>/dev/null; claude mcp add --transport http blackbox-local http://127.0.0.1:8090/mcp
```

```bash [Codex]
codex mcp add blackbox-local --url http://127.0.0.1:8090/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox-local": {
      "url": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox-local": {
      "url": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox-local --url http://127.0.0.1:8090/mcp
```

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox-local": {
      "type": "http",
      "url": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

```json [Gemini CLI]
{
  "mcpServers": {
    "blackbox-local": {
      "httpUrl": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox-local": {
      "serverUrl": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

:::

With `AUTH_MODE=local`, your agent can use MCP without signing in. Ask it to call `search_sessions` to confirm the connection.

## Confirm your installation

Send a trace from your app, open it in Explorer, and retrieve it with MCP. After a restart, check that the trace is still available. [Check a self-hosted workspace](/en/blackbox/how-to/verify-self-hosting)

## Use Managed Cloud

For hosted storage and shared team workspaces, [connect an app to Managed Cloud](/en/blackbox/getting-started#connect-an-app-to-managed-cloud).
