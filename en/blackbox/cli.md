---
title: Blackbox CLI and configuration
---

# Blackbox CLI and configuration

The `blackbox` executable starts the server, launches instrumented apps, queries captured telemetry, and runs replay cases. One server process provides OTLP ingestion, Explorer, the query API, and MCP.

| I want to | Use | Where it runs |
| --- | --- | --- |
| Capture sessions on my machine | `blackbox up` | Starts a server on loopback. It uses SQLite and local files. |
| Run Blackbox on a server I manage | `blackbox serve --roles all` | Starts the same services with operator-supplied storage, listener, and authentication settings. See [Self-host Blackbox](/en/blackbox/self-hosting#run-one-server-with-postgresql). |
| Inspect or replay a session | `blackbox sessions`, `traces`, `logs`, `pull`, or `replay` | Use the executable from a workstation or CI. Queries and `pull` connect to an existing server. Replay runs in the CLI by default. |
| Connect a coding agent | `blackbox mcp` or the server's `/mcp` URL | `blackbox mcp` bridges a stdio client to the selected server. An HTTP client connects directly to `/mcp`. |

Running `blackbox` without a subcommand starts `serve`. For the no-configuration local setup, run `blackbox up` explicitly. If the executable is outside your `PATH`, use `./bin/blackbox` from the unpacked directory.

## Command map

| Task | Example |
| --- | --- |
| Start a server on your machine | `blackbox up` |
| Start an instrumented app with OTLP settings | `blackbox run --agent otel --service checkout -- node server.js` |
| Find a session, inspect it, or fetch its browser recording | `blackbox sessions search`, `blackbox sessions get SESSION_ID`, `blackbox sessions recording SESSION_ID` |
| Find traces or inspect one trace | `blackbox traces search --service checkout`, `blackbox traces get TRACE_ID` |
| Query logs using LogQL | `blackbox logs search --query '{service_name="checkout"}'` |
| Save a trace as a replay case | `blackbox pull TRACE_ID --name checkout-smoke` |
| Replay the case against a test instance | `blackbox replay .blackbox/cases/checkout-smoke.yaml --target http://127.0.0.1:8080` |
| Start a stdio MCP connection | `blackbox --profile local mcp` |

Replace `SESSION_ID` and `TRACE_ID` with IDs from your search results. Use `--json` for machine-readable query, profile, pull, and replay output. Run `blackbox COMMAND --help` for flags.

`blackbox run` passes OTLP settings to the child process. `--agent otel` suits apps that already use an OpenTelemetry SDK. The default `auto` mode also tries to attach the Java agent for Java commands. Use `--agent obi` for an explicit OBI attachment on Linux. Downloaded agents are cached under `~/.blackbox/agents`. Use `--otlp-endpoint` to override the export URL when your ingest endpoint differs from the default.

`pull` reads from the selected Blackbox server and writes a portable YAML case under `.blackbox/cases` in your working directory. Use `--dir` to choose another directory. `replay` sends the saved requests to `--target` and compares the results with the case. Use `--via-server` to run replay on the selected Blackbox server.

## Which settings go where

| You want to change | Where to set it |
| --- | --- |
| Local data or ports | Pass flags to `blackbox up`. Defaults are `~/.blackbox`, `127.0.0.1:8090` for Explorer, API, and MCP, `127.0.0.1:4318` for OTLP/HTTP, and `127.0.0.1:4317` for OTLP/gRPC. |
| The server that queries and MCP connect to | Save a profile in `~/.blackbox/config.toml` with `blackbox login`. Select it with `blackbox use` or override it for one command with `--profile` or `--url`. |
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

The built-in `local` profile connects to `http://127.0.0.1:8090`. To save a named profile for a hosted Blackbox API, set `BLACKBOX_ACCESS_TOKEN` to a user access token for that server and run the following commands.

```bash
SOFTPROBE_TOKEN="$BLACKBOX_ACCESS_TOKEN" \
  blackbox login --name team --url https://blackbox.example.com

blackbox --profile team sessions search --json
blackbox use local
```

`login` saves the URL and token in `~/.blackbox/config.toml` and selects the new profile. Use the server base URL. `--url` and `--token` override the selected profile for one command. Protect the config file as you would any file containing an access token.

A workspace ingestion key (`spk_…`) gives an app permission to send telemetry. Use a user access token to query a hosted workspace or connect `blackbox mcp`. For a hosted app launched with `blackbox run`, set its OTLP authorization header to its ingestion key. When `OTEL_EXPORTER_OTLP_HEADERS` is unset, `blackbox run` forwards the selected profile's token in that header.
