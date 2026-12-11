---
title: Quick start
---

# Quick start

Open a failing trace in Explorer and follow it to the downstream call that failed. With your app connected, you can also replay the captured browser UI and read model generations and tool calls in the same session.

| What you want to do | Where to start |
| --- | --- |
| Debug on your machine | [Run Blackbox locally](#run-on-your-machine) and open a sample checkout failure. |
| Keep capturing sessions from deployed apps | [Connect an app to Managed Cloud](#connect-an-app-to-managed-cloud) or [self-host Blackbox](/en/blackbox/self-hosting) with persistent storage. |

## Run on your machine {#run-on-your-machine}

1. Download the `blackbox-linux-amd64` artifact from a successful `main` run in [Blackbox CI](https://github.com/softprobe/blackbox/actions/workflows/ci.yml). Sign in to GitHub to download it. See [Blackbox Releases](https://github.com/softprobe/blackbox/releases) for versioned builds.
2. Unpack `blackbox-linux-amd64.tar.gz` and run the following command from the unpacked directory. Keep `bin/` and `lib/` together. The first start downloads DuckDB extensions over HTTPS.

   ```bash
   ./bin/blackbox up
   ```

3. Open [Explorer on your machine](http://127.0.0.1:8090). Blackbox starts one local workspace with SQLite and local Parquet files. You can open Explorer and send telemetry right away.
4. [Send the sample checkout](/en/blackbox/workflows#try-a-failed-checkout). Open its trace and see how a `503` response from `payments` led to checkout returning `502`.

When you are ready to connect your own app, [choose the OpenTelemetry endpoint](/en/blackbox/configuration#send-telemetry) and [confirm the first session](/en/blackbox/workflows#confirm-your-first-session). To query from your coding agent, connect it directly to `http://127.0.0.1:8090/mcp`.

## Connect an app to Managed Cloud {#connect-an-app-to-managed-cloud}

Use Managed Cloud for ongoing capture and investigation with your team. [Sign in to Explorer](https://explorer.softprobe.ai) and open your workspace.

### Choose how to connect your app {#direct-otlp-export-for-existing-opentelemetry-apps}

In **Manual**, copy the Default key from [Workspace Ingestion Keys in Explorer Settings](https://explorer.softprobe.ai/?settings=1) and configure your existing OpenTelemetry exporter. To use a coding agent, select its tab and connect it to hosted MCP. See [client sign-in instructions](/en/blackbox/coding-agent-skills) for all supported clients.

::: code-group

```bash [Manual]
# Paste the Default Workspace Ingestion Key when prompted.
read -rsp 'Workspace Ingestion Key: ' INGESTION_KEY
printf '\n'
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

```bash [Codex]
codex mcp add blackbox --url https://explorer.softprobe.ai/mcp
codex mcp login blackbox
```

```bash [Claude Code]
claude mcp add --transport http blackbox https://explorer.softprobe.ai/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox": { "url": "https://explorer.softprobe.ai/mcp" }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox": { "url": "https://explorer.softprobe.ai/mcp" }
  }
}
```

:::

For the agent path, complete browser sign-in from your client. Then send this prompt from your app repository.

> Set up Blackbox capture for this app. Use Blackbox MCP to call get_ingestion_key for the Default key in my workspace. Put the key in my app's local environment and configure export for the instrumentation this app uses.

For the manual path, use the [integration guide for your stack](/en/blackbox/#instrument-your-app) if you still need to instrument the app. See [Configuration](/en/blackbox/configuration#send-telemetry) for exporter settings.

### Confirm the first capture

Run a request or agent turn you can recognize. Open **Sessions** in Explorer and look for that run. [Check which services and payloads arrived](/en/blackbox/workflows#confirm-your-first-session), then [ask your agent to investigate](/en/blackbox/workflows#investigate-with-mcp).

## Run Blackbox as a service you manage {#self-host}

For long-term capture on your infrastructure, follow [Self-host Blackbox](/en/blackbox/self-hosting). The walkthrough starts with a single workspace on loopback and a persistent PostgreSQL catalog and Parquet warehouse. Configure authentication separately for a team deployment.
