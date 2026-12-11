---
title: Blackbox CLI and configuration
---

# Blackbox CLI and configuration

Start Blackbox with one executable. Inspect captured sessions in Explorer or connect your coding agent to Blackbox over MCP. Terminal commands are available for scripts and direct queries.

- **On your machine**, run `blackbox up`. It starts Explorer, MCP, the query API, and OTLP ingestion on loopback with SQLite and local Parquet files.
- **On a server you manage**, run `blackbox serve --roles all` with your storage, listener, and authentication settings. See [Self-host Blackbox](/en/blackbox/self-hosting#run-one-server-with-postgresql).

Running `blackbox` without a subcommand starts `serve`. For the no-configuration local setup, run `blackbox up` explicitly. If the executable is outside your `PATH`, use `./bin/blackbox` from the unpacked directory.

## Connect a coding agent

- **Local Blackbox.** Connect your agent directly to `http://127.0.0.1:8090/mcp`. The loopback workspace started by `blackbox up` requires no sign-in.
- **Managed Cloud.** Connect to `https://explorer.softprobe.ai/mcp` and sign in from your agent. For example, `codex mcp login blackbox` opens the Explorer OAuth flow after you add Blackbox to Codex. The agent stores and refreshes its own OAuth credentials. See [Investigate with a coding agent](/en/blackbox/coding-agent-skills).

For a client that requires stdio, launch `blackbox mcp`. It forwards tool calls to the selected server's `/mcp` endpoint and sends the CLI profile's bearer token when one is configured.

## Terminal commands

| Task | Example |
| --- | --- |
| Start an instrumented app with OTLP settings | `blackbox run --agent otel --service checkout -- node server.js` |
| Find a session, inspect it, or fetch its browser recording | `blackbox sessions search`, `blackbox sessions get SESSION_ID`, `blackbox sessions recording SESSION_ID` |
| Find traces or inspect one trace | `blackbox traces search --service checkout`, `blackbox traces get TRACE_ID` |
| Query logs using LogQL | `blackbox logs search --query '{service_name="checkout"}'` |

Replace `SESSION_ID` and `TRACE_ID` with IDs from your search results. Use `--json` for machine-readable query and profile output. Run `blackbox COMMAND --help` for flags.

`blackbox run` passes OTLP settings to the child process. `--agent otel` suits apps that already use an OpenTelemetry SDK. The default `auto` mode also tries to attach the Java agent for Java commands. Use `--agent obi` for an explicit OBI attachment on Linux. Downloaded agents are cached under `~/.blackbox/agents`. Use `--otlp-endpoint` to override the export URL when your ingest endpoint differs from the default.

## Which settings go where

| You want to change | Where to set it |
| --- | --- |
| Local data or ports | Pass flags to `blackbox up`. Defaults are `~/.blackbox`, `127.0.0.1:8090` for Explorer, API, and MCP, `127.0.0.1:4318` for OTLP/HTTP, and `127.0.0.1:4317` for OTLP/gRPC. |
| The server that terminal queries or the stdio bridge connect to | Save a profile in `~/.blackbox/config.toml` with `blackbox login`. Select it with `blackbox use` or override it for one command with `--profile` or `--url`. |
| Where your app sends telemetry | Configure its OpenTelemetry exporter, or launch it with `blackbox run`. For default local OTLP/HTTP, use the base URL `http://127.0.0.1:4318` or the full traces endpoint `http://127.0.0.1:4318/v1/traces`. |
| Hosted catalog, Parquet warehouse, listener, or auth | Run `blackbox serve` with a YAML file selected by `CONFIG_FILE` and server environment variables. See [the server example](/en/blackbox/self-hosting#run-one-server-with-postgresql). |

`serve` looks for `config.yaml` in the working directory when `CONFIG_FILE` is unset. If neither is present, it uses its built-in server defaults.

These flags give a second local instance its own data directory and ports.

```bash
blackbox up --data-dir "$HOME/.blackbox-checkout" \
  --port 18090 --otlp-http-port 14318 --otlp-grpc-port 0
```

`--data-dir` changes where that server stores its SQLite catalog and Parquet data. The CLI still loads profiles from `~/.blackbox/config.toml`. For this instance, query `blackbox --url http://127.0.0.1:18090 sessions search` and send OTLP/HTTP to `http://127.0.0.1:14318/v1/traces`. A port value of `0` disables the corresponding separate OTLP listener.

## Save a connection profile {#save-a-connection-profile}

The built-in `local` profile connects to `http://127.0.0.1:8090`. For terminal queries against a hosted Blackbox API, `blackbox login` saves a user access token you already have in `~/.blackbox/config.toml`. This profile and the agent's direct MCP OAuth connection have separate credentials. To save a named profile, set `BLACKBOX_ACCESS_TOKEN` to an access token for that server and run the following commands.

```bash
SOFTPROBE_TOKEN="$BLACKBOX_ACCESS_TOKEN" \
  blackbox login --name team --url https://blackbox.example.com

blackbox --profile team sessions search --json
blackbox use local
```

`login` saves the server base URL and selects the new profile. `--url` and `--token` override the selected profile for one command. Protect the config file as you would any file containing an access token.

A workspace ingestion key (`spk_…`) gives an app permission to send telemetry. Use a user access token to query a hosted workspace or connect `blackbox mcp`. For a hosted app launched with `blackbox run`, set its OTLP authorization header to its ingestion key. When `OTEL_EXPORTER_OTLP_HEADERS` is unset, `blackbox run` forwards the selected profile's token in that header.
