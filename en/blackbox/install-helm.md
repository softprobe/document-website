---
title: Install Blackbox with Helm
---

# Install Blackbox with Helm

Use Helm to run Blackbox on your Kubernetes cluster. Choose the installation that meets your scaling and storage needs.

- [Install a single pod](#install-one-pod) to run Explorer, MCP, and ingestion together. The example uses SQLite and a persistent volume.
- [Install split workloads](#install-split-workloads) to scale queries, ingestion, maintenance, and session summaries independently. This option requires PostgreSQL.

## Prepare the chart and image {#prepare-the-chart-and-image}

You need Helm, `kubectl` connected to your cluster, and a source checkout containing `deploy/helm/blackbox`. Use a Blackbox container image built from the same release source. [Blackbox source](https://github.com/softprobe/blackbox)

For a local kind cluster, build a Linux image for the cluster's node architecture and load it into kind. Run the build on a matching Linux host from the root of the checkout.

```sh
make image IMAGE=softprobe/blackbox:local
kind load docker-image softprobe/blackbox:local
```

For a cluster that pulls images from a registry, push the image to a registry that the cluster can access. Set `image.repository` and `image.tag` to the image you pushed.

## Install a single pod {#install-one-pod}

The default configuration uses SQLite for the DuckLake catalog and writes Parquet to a persistent volume. It needs a default StorageClass or an existing writable PVC configured through `persistence.existingClaim`.

From the root of the Blackbox checkout, install the chart and forward its HTTP Service to your machine.

```sh
helm upgrade --install blackbox deploy/helm/blackbox \
  --namespace blackbox --create-namespace --wait \
  --set-string image.tag=local

kubectl -n blackbox port-forward svc/blackbox 8090:http
```

[Confirm the installation](#confirm-the-installation) after Helm reports the release is deployed.

## Install split workloads {#install-split-workloads}

Use a PostgreSQL database that the Blackbox pods can reach. Give the database user permission to create and migrate the application schemas. Create the namespace and a Secret with a `dsn` key containing a libpq connection string.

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

Set `storage.endpoint` to the MinIO Service URL. Give each installation its own database and warehouse prefix. Save the values as `blackbox-values.yaml`. To use a different storage provider, follow [Helm catalog and storage settings](/en/blackbox/configuration#helm-storage).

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

To scale a workload, update its `roles.<role>.replicas` value and rerun the Helm command. [Helm workload settings](/en/blackbox/configuration#helm-workloads)

## Confirm the installation {#confirm-the-installation}

Open Explorer at `http://127.0.0.1:8090/` and connect your MCP client to `http://127.0.0.1:8090/mcp`. Use the trace ingestion URL for your installation.

| Installation | OTLP/HTTP trace ingestion URL |
| --- | --- |
| Single pod, through the forwarded Service | `http://127.0.0.1:8090/v1/traces` |
| Split workloads, from inside the cluster | `http://blackbox-ingest.blackbox.svc:8090/v1/traces` |

Send a trace from your app and confirm that Explorer and MCP can read it. [Check a self-hosted workspace](/en/blackbox/how-to/verify-self-hosting)

## Share the deployment with your team {#share-with-your-team}

The examples use `auth.mode: local`. Keep the Services on a trusted network because any client that reaches them can access the workspace.

For team access, use PostgreSQL and set `auth.mode: supabase`. Set `auth.existingSecret` to a Secret with your Supabase configuration. Include `EXPLORER_PUBLIC_URL` in the Secret and set it to the external HTTPS URL of Explorer.

Configure an Ingress or Gateway to expose the Services over HTTPS. For split workloads, route Explorer, MCP, and queries to `blackbox-query`. Route telemetry to `blackbox-ingest`. [Helm Services and endpoints](/en/blackbox/configuration#helm-services)
