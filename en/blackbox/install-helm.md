---
title: Install Blackbox with Helm
---

# Install Blackbox with Helm

Use the Blackbox Helm chart to run Explorer, MCP, and telemetry ingestion on Kubernetes. Start with one pod and SQLite, or use PostgreSQL to scale the query, ingest, maintenance, and session-summary workloads independently.

## Prepare the chart and image {#prepare-the-chart-and-image}

You need Helm, `kubectl` connected to your cluster, and a source checkout containing `deploy/helm/blackbox`. Use a Blackbox container image built from the same release source. [Blackbox source](https://github.com/softprobe/blackbox)

For a local kind cluster, build a Linux image for the cluster's node architecture and load it into kind. Run the build on a matching Linux host from the root of the checkout.

```sh
make image IMAGE=softprobe/blackbox:local
kind load docker-image softprobe/blackbox:local
```

For another cluster, make the image available in a registry the cluster can pull from. Set `image.repository` and `image.tag` to that image when you install.

## Install a single pod {#install-one-pod}

The default configuration uses SQLite for the DuckLake catalog and writes Parquet to a persistent volume. It needs a default StorageClass or an existing writable PVC configured through `persistence.existingClaim`.

From the root of the Blackbox checkout, install the chart and forward its HTTP Service to your machine.

```sh
helm upgrade --install blackbox deploy/helm/blackbox \
  --namespace blackbox --create-namespace --wait \
  --set-string image.tag=local

kubectl -n blackbox port-forward svc/blackbox 8090:http
```

Open Explorer at `http://127.0.0.1:8090/`, connect an MCP client to `http://127.0.0.1:8090/mcp`, and point your OTLP/HTTP trace exporter at `http://127.0.0.1:8090/v1/traces`. See [Send OTLP directly](/en/blackbox/how-to/send-otlp-directly) and [Query sessions with MCP](/en/blackbox/query/mcp).

## Install split workloads {#install-split-workloads}

For a split installation, use a PostgreSQL database that the Blackbox pods can reach. The database user needs permission to create and migrate the application schemas. Precreate the namespace and a Secret with a `dsn` key containing a libpq connection string.

```sh
kubectl create namespace blackbox
kubectl -n blackbox create secret generic blackbox-catalog \
  --from-file=dsn=/path/to/postgres-dsn
```

The example below uses a preexisting MinIO bucket. Create a Secret from files containing the MinIO access key and secret key.

```sh
kubectl -n blackbox create secret generic blackbox-object-store \
  --from-file=AWS_ACCESS_KEY_ID=/path/to/minio-access-key \
  --from-file=AWS_SECRET_ACCESS_KEY=/path/to/minio-secret-key
```

Set `storage.endpoint` to the MinIO Service URL and save the values as `blackbox-values.yaml`. Give each installation its own database and warehouse prefix.

```yaml
image:
  tag: local
topology: split
catalog:
  type: postgres
  existingSecret: blackbox-catalog
  workspaceScope: isolated
storage:
  type: minio
  bucket: telemetry
  prefix: blackbox
  endpoint: https://minio.example.internal
  existingSecret: blackbox-object-store
roles:
  query:
    replicas: 2
  ingest:
    replicas: 2
  maintenance:
    replicas: 1
  session-summary:
    replicas: 1
```

```sh
helm upgrade --install blackbox deploy/helm/blackbox \
  --namespace blackbox --wait \
  -f blackbox-values.yaml

kubectl -n blackbox port-forward svc/blackbox-query 8090:http
```

Explorer and MCP use the forwarded query Service. Export traces from inside the cluster to `http://blackbox-ingest.blackbox.svc:8090/v1/traces`. To scale a workload, update its `roles.<role>.replicas` value and rerun the Helm command.

The split query workload runs Blackbox's `query`, `admin`, `mcp`, and `ui` runtime roles together. Set a split workload's replicas to `0` to omit it and its Service, if it has one. Keep at least one replica in the installation.

## Choose catalog and storage {#catalog-and-storage}

SQLite supports one pod with `topology: all` and an isolated workspace. Its catalog stays on a PVC even when you use object storage. PostgreSQL supports isolated or shared workspace storage and either topology.

| `storage.type` | What to configure |
| --- | --- |
| `filesystem` | Set `persistence.existingClaim` to use an existing PVC, or let the chart provision one. Multi-pod installs need a shared volume with `persistence.accessMode: ReadWriteMany`. |
| `s3` | Set `storage.bucket`, `storage.region`, and `storage.existingSecret`. The Secret holds `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and optionally `AWS_SESSION_TOKEN`. Set `storage.endpoint` for a custom S3 endpoint. |
| `gcs` | Set `storage.bucket` and `storage.existingSecret`. The Secret holds `GCS_HMAC_ACCESS_KEY_ID` and `GCS_HMAC_SECRET`. |
| `minio` | Set `storage.bucket`, `storage.endpoint`, and `storage.existingSecret` with the S3 credentials. |
| `azure` | Set `storage.bucket` to the Blob container and `storage.endpoint` to an S3 gateway backed by that container. Set `storage.existingSecret` to the Secret with the gateway's S3 credentials. |

Precreate your object bucket or Blob container. Set `storage.prefix` to place the Parquet files under a dedicated prefix.

## Services and endpoints {#services-and-endpoints}

The chart creates internal `ClusterIP` Services on HTTP port `8090`. Use port-forwarding or configure your own Ingress or Gateway for access from outside the cluster. Send telemetry over OTLP/HTTP. [Kubernetes Services](https://kubernetes.io/docs/concepts/services-networking/service/#type-clusterip)

| Topology | Service for a release named `blackbox` | Endpoints |
| --- | --- | --- |
| `all` | `blackbox` | Explorer, MCP, queries, workspace administration, and ingestion on one Service |
| `split` | `blackbox-query` | Explorer, MCP, queries, and workspace administration |
| `split` | `blackbox-ingest` | OTLP/HTTP and score ingestion |

The Services serve `GET /health` and `GET /ready`. Maintenance and session-summary expose these probes on their pods and have no Kubernetes Services.

| To | Use |
| --- | --- |
| Open Explorer | `GET /` on the all-in-one or query Service |
| Connect MCP | `POST /mcp` on the all-in-one or query Service |
| Search recorded telemetry | `POST /v1/sessions/search`, `POST /v1/traces/search`, or `POST /v1/spans/search` on the all-in-one or query Service |
| Fetch a record | `GET /v1/sessions/{session_id}`, `GET /v1/traces/{trace_id}`, or `GET /v1/spans/{span_id}` on the all-in-one or query Service |
| Run SQL in an isolated workspace | `POST /v1/query/sql` on the all-in-one or query Service |
| Send OTLP/HTTP | `POST /v1/traces`, `POST /v1/logs`, or `POST /v1/metrics` on the all-in-one or ingest Service |
| Submit a score | `POST /v1/scores` on the all-in-one or ingest Service |

The query workload also serves Explorer's workspace APIs, such as `GET /api/workspaces` and `GET /api/auth/config`. For authenticated MCP, route the OAuth endpoints under `/oauth/` and `/.well-known/` to the same Service. [HTTP API examples](/en/blackbox/query/http-api)

### Share access with a team

The chart defaults to `auth.mode: local`, which grants workspace access to clients that can reach the Services. Keep this mode on a trusted network. For an authenticated team installation, use PostgreSQL, set `auth.mode: supabase`, and reference a Secret with the server's Supabase configuration in `auth.existingSecret`. Include `EXPLORER_PUBLIC_URL` in that Secret and set it to the external HTTPS URL of Explorer. In split mode, route Explorer and MCP to the query Service and telemetry exporters to the ingest Service. [Self-host Blackbox](/en/blackbox/self-hosting)
