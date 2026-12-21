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
| Catalog, storage, listener, or auth on a server you manage | Run `blackbox serve` with a YAML file selected by `CONFIG_FILE` and server environment variables. See [the server example](/en/blackbox/self-hosting#run-one-server-with-postgresql). |
| Catalog, storage, or replicas on Kubernetes | Set [Helm values](#helm-values). |

`serve` looks for `config.yaml` in the working directory when `CONFIG_FILE` is unset. If neither is present, it uses its built-in server defaults.

These flags give a second local instance its own data directory and ports.

```bash
blackbox up --data-dir "$HOME/.blackbox-checkout" \
  --port 18090 --otlp-http-port 14318 --otlp-grpc-port 0
```

`--data-dir` changes where that server stores its SQLite catalog and Parquet data. The CLI still loads profiles from `~/.blackbox/config.toml`. For this instance, query `blackbox --url http://127.0.0.1:18090 sessions search` and send OTLP/HTTP to `http://127.0.0.1:14318/v1/traces`. A port value of `0` disables the corresponding separate OTLP listener.

## Endpoints by environment {#managed-cloud-endpoints}

Select the endpoint for your workspace. An Ingestion Key belongs to a workspace in one environment.

| Environment | Explorer | MCP | OTLP/HTTP traces |
| --- | --- | --- | --- |
| Production after cutover | `https://blackbox.softprobe.ai/explorer` | `https://blackbox.softprobe.ai/mcp` | `https://blackbox.softprobe.ai/v1/traces` |
| Staging | `https://blackbox-staging.softprobe.ai/explorer` | `https://blackbox-staging.softprobe.ai/mcp` | `https://blackbox-staging.softprobe.ai/v1/traces` |
| Local defaults | `http://127.0.0.1:8090` | `http://127.0.0.1:8090/mcp` | `http://127.0.0.1:4318/v1/traces` |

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

```bash [Production after cutover]
# Set INGESTION_KEY from your workspace settings.
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://blackbox.softprobe.ai/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

:::

The local examples use one workspace. Start with an exporter environment that has no saved authorization header. For Managed Cloud, [copy the Default Workspace Ingestion Key or retrieve it through MCP](/en/blackbox/getting-started#connect-an-app-to-managed-cloud). The key grants telemetry ingest access.

If you set the base `OTEL_EXPORTER_OTLP_ENDPOINT` instead, omit `/v1/traces` because the exporter appends that path. Propagate the same session ID across the components you want to group in Explorer. See [Session](/en/blackbox/concepts#session).

Each environment uses one hostname. Use the same API origin for OTLP writes and queries. The Explorer page is under `/explorer`.

When a Softprobe SDK sends scores, set `SOFTPROBE_BASE_URL` to its API base, such as `https://blackbox.softprobe.ai` for Managed Cloud. Set the OTLP endpoint separately for traces.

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

## Helm values {#helm-values}

The following settings apply when you [install Blackbox with Helm](/en/blackbox/install-helm).

### Catalog and storage {#helm-storage}

| `catalog.type` | Topology | `catalog.workspaceScope` | Requirements |
| --- | --- | --- | --- |
| `sqlite` | `all` with one replica | `isolated` | A persistent volume for the catalog, including when you use object storage for Parquet. |
| `postgres` | `all` or `split` | `isolated` or `shared` | A reachable PostgreSQL database and `catalog.existingSecret` with a `dsn` key. |

| `storage.type` | What to configure |
| --- | --- |
| `filesystem` | Let the chart provision a PVC or set `persistence.existingClaim` to an existing PVC. Multiple pods need a shared volume with `persistence.accessMode: ReadWriteMany`. |
| `s3` | Set `storage.bucket`, `storage.region`, and `storage.existingSecret`. The Secret holds `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and optionally `AWS_SESSION_TOKEN`. Set `storage.endpoint` for a custom S3 endpoint. |
| `gcs` | Set `storage.bucket` and `storage.existingSecret`. The Secret holds `GCS_HMAC_ACCESS_KEY_ID` and `GCS_HMAC_SECRET`. |
| `minio` | Set `storage.bucket`, `storage.endpoint`, and `storage.existingSecret` with the S3 credentials. |
| `azure` | Set `storage.bucket` to the Blob container and `storage.endpoint` to an S3 gateway backed by that container. Set `storage.existingSecret` to the Secret with the gateway's S3 credentials. |

Object storage requires an existing bucket or Blob container. `storage.prefix` sets the prefix for Parquet files in that storage.

### Workloads {#helm-workloads}

`topology: all` uses `roles.all`. `topology: split` uses `roles.query`, `roles.ingest`, `roles.maintenance`, and `roles.session-summary`. Each workload has `replicas` and `resources` settings. The split query workload runs the `query`, `admin`, `mcp`, and `ui` runtime roles together.

The chart omits a split workload and its Service when `replicas` is `0`. Each installation requires at least one replica.

### Services and endpoints {#helm-services}

The chart creates internal `ClusterIP` Services on HTTP port `8090`. The names below use the release name `blackbox`. [Kubernetes Services](https://kubernetes.io/docs/concepts/services-networking/service/#type-clusterip)

| Topology | Service | Traffic |
| --- | --- | --- |
| `all` | `blackbox` | Explorer, MCP, queries, workspace administration, and ingestion |
| `split` | `blackbox-query` | Explorer, MCP, queries, and workspace administration |
| `split` | `blackbox-ingest` | OTLP/HTTP and score ingestion |

Each Service exposes `GET /health` and `GET /ready`. The split maintenance and session-summary workloads expose these probes on their pods.

| To | Request | Split Service |
| --- | --- | --- |
| Open Explorer | `GET /explorer` on Managed Cloud, `GET /` when self-hosted | Query |
| Connect MCP | `POST /mcp` | Query |
| Search recorded telemetry | `POST /v1/sessions/search`, `POST /v1/traces/search`, or `POST /v1/spans/search` | Query |
| Fetch a record | `GET /v1/sessions/{session_id}`, `GET /v1/traces/{trace_id}`, or `GET /v1/spans/{span_id}` | Query |
| Read a browser screen recording | `GET /v1/sessions/{session_id}/recording` | Query |
| Run SQL in an isolated workspace | `POST /v1/query/sql` | Query |
| Send OTLP/HTTP | `POST /v1/traces`, `POST /v1/logs`, or `POST /v1/metrics` | Ingest |
| Submit a score | `POST /v1/scores` | Ingest |

Explorer uses `GET /api/workspaces` and `GET /api/auth/config` on the query Service. Authenticated MCP uses `/oauth/` and `/.well-known/` on that same Service. [HTTP API examples](/en/blackbox/query/http-api)
