---
title: Quick start
---

# Quick start

Follow a request from the browser or agent into the backend, all the way to the HTTP body that shows what happened.

| What you want to do | Where to start |
| --- | --- |
| See how a diagnosis works | [Follow a recorded flight-booking session](/en/blackbox/how-to/investigate-a-failure). |
| Debug your app on your machine | [Run Blackbox locally](#run-on-your-machine) and send telemetry from your app. |
| Keep capturing sessions from deployed apps | [Connect an app to Managed Cloud](#connect-an-app-to-managed-cloud) or [self-host Blackbox](/en/blackbox/self-hosting) with persistent storage. |

## Run on your machine {#run-on-your-machine}

1. Download the archive and checksum for your operating system and architecture from [Blackbox v0.1.0-rc.1](https://github.com/softprobe/blackbox/releases/tag/v0.1.0-rc.1). The Linux archives require glibc 2.39 or later and were verified on Ubuntu 24.04. The macOS archives were verified on macOS 15.
2. Verify the downloaded checksum with `sha256sum -c` on Linux or `shasum -a 256 -c` on macOS. Unpack the archive and run the following command from the unpacked directory. Keep `bin/` and `lib/` together. Archives that include `lib/duckdb-core/` can start, receive local OTLP and query stored data offline. Earlier CI archives download extensions on first start.

   ```bash
   ./bin/blackbox up
   ```

3. Open [Explorer on your machine](http://127.0.0.1:8090). Blackbox starts one local workspace with SQLite and local Parquet files. You can open Explorer and send telemetry right away.
4. Send traces from your existing instrumentation [directly over OTLP](/en/blackbox/how-to/send-otlp-directly) or [through an OpenTelemetry Collector](/en/blackbox/how-to/send-otlp-with-collector). Run a request and [confirm your first session](/en/blackbox/how-to/confirm-first-session).

Blackbox accepts OTLP traces from any compatible SDK, auto-instrumentation, or Collector. It uses `session.id` to group a user journey and trace IDs to connect the calls across services in Session Graph. [How sessions are correlated](/en/blackbox/concepts#session)

If your app needs instrumentation, [pick a guide for your stack](/en/blackbox/instrumentation/). Explorer starts with an empty workspace. While you connect your app, [see what a captured session looks like](/en/blackbox/how-to/investigate-a-failure).

### Connect a coding agent to local MCP {#connect-local-mcp}

With Blackbox running on your machine, add its Streamable HTTP server in your client. The default local instance is ready to query without signing in.

::: code-group

```bash [Codex]
codex mcp add blackbox-local --url http://127.0.0.1:8090/mcp
```

```bash [Claude Code]
claude mcp add --transport http blackbox-local http://127.0.0.1:8090/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox-local": { "url": "http://127.0.0.1:8090/mcp" }
  }
}
```

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox-local": { "type": "http", "url": "http://127.0.0.1:8090/mcp" }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox-local": { "serverUrl": "http://127.0.0.1:8090/mcp" }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox-local --url http://127.0.0.1:8090/mcp
```

```json [Gemini CLI]
{
  "mcpServers": {
    "blackbox-local": { "httpUrl": "http://127.0.0.1:8090/mcp" }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox-local": { "serverUrl": "http://127.0.0.1:8090/mcp" }
  }
}
```

:::

[Where to put the JSON](#client-configuration-files)

When the connection is ready, [ask your agent to investigate a session](/en/blackbox/how-to/investigate-with-mcp).

## Connect an app to Managed Cloud {#connect-an-app-to-managed-cloud}

Use Managed Cloud for ongoing capture and investigation with your team. [Sign in to Explorer](https://explorer.softprobe.ai) and open your workspace.

### Choose how to connect your app {#direct-otlp-export-for-existing-opentelemetry-apps}

In **Manual**, copy the Default key from [Workspace Ingestion Keys in Explorer Settings](https://explorer.softprobe.ai/?settings=1) and configure your existing OpenTelemetry exporter. To use a coding agent, select its tab and connect it to hosted MCP. See [client sign-in instructions](/en/blackbox/coding-agent-skills) for all supported clients.

::: code-group

```bash [Manual]
# Paste the Default Workspace Ingestion Key when prompted.
read -rsp 'Workspace Ingestion Key: ' INGESTION_KEY
printf '\n'
export OTEL_SERVICE_NAME="travel-ota"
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

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox": { "type": "http", "url": "https://explorer.softprobe.ai/mcp" }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox": { "serverUrl": "https://explorer.softprobe.ai/mcp" }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox --url https://explorer.softprobe.ai/mcp
```

```json [Gemini CLI]
{
  "mcpServers": {
    "blackbox": { "httpUrl": "https://explorer.softprobe.ai/mcp" }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox": { "serverUrl": "https://explorer.softprobe.ai/mcp" }
  }
}
```

:::

[Where to put the JSON](#client-configuration-files)

For the agent path, complete browser sign-in from your client. Then send this prompt from your app repository.

```text
Set up Blackbox capture for this app. Use Blackbox MCP to call get_ingestion_key for the Default key in my workspace. Put the key in my app's local environment and configure export for the instrumentation this app uses.
```

For the manual path, use the [instrumentation guide for your stack](/en/blackbox/instrumentation/) if you still need to instrument the app. See [Configuration](/en/blackbox/configuration#send-telemetry) for exporter settings.

### Confirm the first capture

Run a request or agent turn you can recognize. Open **Sessions** in Explorer and look for that run. [Check which services and payloads arrived](/en/blackbox/how-to/confirm-first-session), then [ask your agent to investigate](/en/blackbox/how-to/investigate-with-mcp).

### Client configuration files {#client-configuration-files}

For JSON tabs, merge the server entry into your client's configuration file.

| Client | Configuration file |
| --- | --- |
| Cursor | `.cursor/mcp.json` |
| VS Code / Copilot | `.vscode/mcp.json` |
| Gemini CLI | `~/.gemini/settings.json` |
| Antigravity | `.agents/mcp_config.json` |
| Windsurf | `~/.codeium/windsurf/mcp_config.json` |

## Run Blackbox as a service you manage {#self-host}

For long-term capture on your infrastructure, follow [Self-host Blackbox](/en/blackbox/self-hosting). The walkthrough starts with a single workspace on loopback and a persistent PostgreSQL catalog and Parquet warehouse. Configure authentication separately for a team deployment.
