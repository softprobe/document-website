---
title: Blackbox configuration
---

# Blackbox configuration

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

## Send telemetry {#send-telemetry}

Use these settings for an application that already exports OpenTelemetry traces. Set a distinct `OTEL_SERVICE_NAME` for each service. A traces endpoint includes the full path.

::: code-group

```bash [Local]
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:4318/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

```bash [Self-hosted]
# For the single-workspace loopback example in Self-host Blackbox.
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:8090/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

```bash [Managed Cloud]
# Set INGESTION_KEY from your workspace settings.
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

:::

The local examples use one workspace. Start with an exporter environment that has no saved authorization header. For Managed Cloud, [copy the Default Workspace Ingestion Key or retrieve it through MCP](/en/blackbox/getting-started#connect-an-app-to-managed-cloud). The key grants telemetry ingest access.

If you set the base `OTEL_EXPORTER_OTLP_ENDPOINT` instead, omit `/v1/traces` because the exporter appends that path. Propagate the same session ID across the components you want to group in Explorer. See [Session](/en/blackbox/concepts#session).

When a Softprobe SDK sends scores, set `SOFTPROBE_BASE_URL` to its API base, such as `https://explorer.softprobe.ai/api/thelake` for Managed Cloud. Set the OTLP endpoint separately for traces.

### Configure the OBI exporter

[Set up OBI for your service](/en/blackbox/instrumentation/obi) to configure process selection, trace propagation, and optional body capture.

In OBI Config v2, reference the full endpoint explicitly in `obi.yaml`. For Managed Cloud, add the `Authorization` header shown below. For a local workspace in `AUTH_MODE=local`, omit the `headers` list.

```yaml
tracer_provider:
  processors:
    - batch:
        exporter:
          otlp_http:
            endpoint: ${OTEL_EXPORTER_OTLP_TRACES_ENDPOINT}
            encoding: protobuf
            headers:
              - name: Authorization
                value: "Bearer ${INGESTION_KEY}"
```

## Save a connection profile {#save-a-connection-profile}

The built-in `local` profile connects to `http://127.0.0.1:8090`. For terminal queries against a hosted Blackbox API, `blackbox login` saves a user access token you already have in `~/.blackbox/config.toml`. This profile and the agent's direct MCP OAuth connection have separate credentials. To save a named profile, set `BLACKBOX_ACCESS_TOKEN` to an access token for that server and run the following commands.

```bash
SOFTPROBE_TOKEN="$BLACKBOX_ACCESS_TOKEN" \
  blackbox login --name team --url https://blackbox.example.com

blackbox --profile team sessions search --json
blackbox use local
```

`login` saves the server base URL and selects the new profile. `--url` and `--token` override the selected profile for one command. Protect the config file as you would any file containing an access token.

For a hosted app launched with `blackbox run`, set `OTEL_EXPORTER_OTLP_HEADERS` to its ingestion key. If that variable is unset, `blackbox run` forwards the selected profile's token to the exporter.
