---
title: Self-host Blackbox
---

# Self-host Blackbox

Run Blackbox on your own machine or cluster using either the standalone `blackbox` executable (`SQLite` DuckLake + local Parquet, zero auth), Docker Compose, or the role-split Kubernetes Helm chart (`PostgreSQL` DuckLake + S3 object storage).

If you want a managed setup with team workspaces, OAuth sign-in, and zero infrastructure to maintain, use [Softprobe Explorer Cloud](https://explorer.softprobe.ai) instead.

| Option | Endpoint | Auth / Storage | Best for |
|--------|----------|----------------|----------|
| **Managed Cloud** | `https://explorer.softprobe.ai` | Browser OAuth, hosted DuckLake + S3 | Zero-ops teams and shared production debugging |
| **Single binary (`blackbox up`)** | `http://127.0.0.1:8090` | Zero-auth, SQLite DuckLake + `~/.blackbox` | Local dev, AI coding agents, portable `.blackbox/cases` replay |
| **Docker Compose (`explorer`)** | `http://127.0.0.1:8787` | `AUTH_MODE=local`, Postgres + MinIO | Single-host container evaluation |
| **Kubernetes Helm (`sp-backend`)** | Cluster Ingress (`:8090`) | Multi-role split (`ingest`, `api`, `admin`, `worker`) + S3 | Scalable team and production self-hosting |

## 1. Option A: Single-binary local daemon (`blackbox up`)

```bash
curl -fsSL https://install.softprobe.ai/install.sh | bash -s -- --product blackbox
blackbox up
```

`blackbox up` listens on `http://127.0.0.1:8090` (Explorer UI, `/api/*`, and `/mcp`), `127.0.0.1:4318` (OTLP/HTTP), and `127.0.0.1:4317` (OTLP/gRPC). Wrap commands with `blackbox run -- <cmd>` or send OTLP directly without an ingestion key:

```bash
export OTEL_SERVICE_NAME="my-agent"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:4318/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

Connect coding agents over HTTP at `http://127.0.0.1:8090/mcp`, or run `blackbox mcp` as a `stdio` MCP server command.

## 2. Option B: Role-split Kubernetes deployment (Helm) {#kubernetes-helm}

The `deploy/helm/sp-backend/` chart packages `softprobe-server` as independent role-scoped Deployments backed by PostgreSQL (DuckLake catalog) and S3-compatible object storage:

- **`ingest`**: receives `/v1/traces`, `/v1/logs`, and `/v1/metrics`
- **`api` (`query,mcp,ui`)**: serves Explorer UI, trace/session query endpoints, and `/mcp`
- **`admin`**: serves workspace and ingestion-key administration
- **`worker` (`session-summary,maintenance`)**: runs session reduction and DuckLake compaction/retention

Enable the optional Arex JVM record-and-replay extension sidecar (`arex-server` on `:8091`) by passing `--set arex.enabled=true` (wired automatically into `SOFTPROBE_EXTENSIONS="arex=http://<release>-arex:8091"`):

```bash
helm install blackbox ./deploy/helm/sp-backend \
  --namespace softprobe --create-namespace \
  --set storage.s3.bucket=blackbox-telemetry \
  --set arex.enabled=false
```

To enable single-pod PVC mode with SQLite DuckLake instead of multi-role Postgres/S3, set `server.singleContainer.enabled=true` in Helm values.

## 3. Option C: Standalone Explorer Docker Compose (`AUTH_MODE=local`)

Clone the `explorer` repository and start it with Docker Compose:

```bash
git clone https://github.com/softprobe/explorer.git
cd explorer
docker compose up -d
```

Explorer starts in `AUTH_MODE=local` and opens directly into a local workspace at `http://127.0.0.1:8787` without a login screen.

### Send telemetry to Docker Compose Explorer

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

## 4. Connect local MCP

Connect your coding agent to your local `/mcp` endpoint (`http://127.0.0.1:8090/mcp` for `blackbox up`, or `http://127.0.0.1:8787/mcp` for Docker Compose) under `blackbox-local`, or configure `"command": "blackbox", "args": ["mcp"]` for `stdio` clients:

For OpenCode, run the setup command from the project directory where you want to use this server. OpenCode writes it to the project config by default.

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

When local mode is enabled (`blackbox up` or `AUTH_MODE=local`), local MCP requests use the local workspace directly and do not require OAuth sign-in. Ask your coding agent to call `list_agents` or `search_sessions` to confirm the connection.

## Switch to Managed Cloud

When you are ready for shared team workspaces, hosted storage, and OAuth-backed MCP access without running containers, sign in at [explorer.softprobe.ai](https://explorer.softprobe.ai) and follow the [Quick start](/en/blackbox/getting-started).

## Next

- [Quick start](/en/blackbox/getting-started)
- [Investigate with a coding agent](/en/blackbox/coding-agent-skills)
- [End-to-end session tracing](/en/blackbox/end-to-end-session-tracing)
