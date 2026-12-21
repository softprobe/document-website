---
title: Blackbox CLI
---

# Blackbox CLI

Start Blackbox with one executable. Inspect captured sessions in Explorer or connect your coding agent to Blackbox over MCP. Terminal commands are available for scripts and direct queries.

- **On your machine**, run `blackbox up`. It starts Explorer, MCP, the query API, and OTLP ingestion on loopback with SQLite and local Parquet files.
- **On a server you manage**, run `blackbox serve --roles all` with your storage, listener, and authentication settings. See [Self-host Blackbox](/en/blackbox/self-hosting#run-one-server-with-postgresql).

Running `blackbox` without a subcommand starts `serve`. For the no-configuration local setup, run `blackbox up` explicitly. If the executable is outside your `PATH`, use `./bin/blackbox` from the unpacked directory.

## Connect a coding agent

- **Local Blackbox.** Connect your agent directly to `http://127.0.0.1:8090/mcp`. The loopback workspace started by `blackbox up` requires no sign-in.
- **Managed Cloud.** Connect to `https://blackbox.softprobe.ai/mcp` and sign in from your agent. For example, `codex mcp login blackbox` opens the Explorer OAuth flow after you add Blackbox to Codex. The agent stores and refreshes its own OAuth credentials. See [Investigate with a coding agent](/en/blackbox/coding-agent-skills).

For a client that requires stdio, launch `blackbox mcp`. It forwards tool calls to the selected server's `/mcp` endpoint and sends the CLI profile's bearer token when one is configured.

## Terminal commands

| Task | Example |
| --- | --- |
| Capture a complete example session | [Run Travel OTA v3.0.0](/en/blackbox/end-to-end-session-tracing) |
| Find a session, inspect it, or fetch its browser recording | `blackbox sessions search`, `blackbox sessions get SESSION_ID`, `blackbox sessions recording SESSION_ID` |
| Find traces or inspect one trace | `blackbox traces search --service travel-ota`, `blackbox traces get TRACE_ID` |
| Query logs using LogQL | `blackbox logs search --query '{service_name="travel-ota"}'` |

Replace `SESSION_ID` and `TRACE_ID` with IDs from your search results. Use `--json` for machine-readable query and profile output. Run `blackbox COMMAND --help` for flags.

`blackbox run` passes OTLP settings to the child process. `--agent otel` suits apps that already use an OpenTelemetry SDK. The default `auto` mode also tries to attach the Java agent for Java commands. Downloaded agents are cached under `~/.blackbox/agents`. Use `--otlp-endpoint` to override the export URL when your ingest endpoint differs from the default.

## Attach OBI explicitly on Linux

Launch the Travel OTA Go REST binary directly on the Linux application host. Run the command with the [permissions required by OBI](https://opentelemetry.io/docs/zero-code/obi/setup/).

```sh
blackbox run --agent obi --service travel-ota \
  --otlp-endpoint http://127.0.0.1:4318 -- /usr/local/bin/travel-ota
```

Blackbox reuses a cached or installed OBI binary when available. On an empty cache, it downloads the official OBI v1.0.0 release for Linux amd64 or arm64 and verifies the archive checksum. Use `--offline` to use an existing binary without downloading. Set `SP_OBI_BIN` to an absolute path to select a specific installed binary.

The launcher sends HTTP spans with their trace IDs. To capture approved request and response bodies or report session baggage directly, use the [OBI configuration guide](/en/blackbox/instrumentation/obi).

See [Configuration](/en/blackbox/configuration) for exporters and connection profiles.
