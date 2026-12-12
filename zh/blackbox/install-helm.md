---
title: 使用 Helm 安装 Blackbox
---

# 使用 Helm 安装 Blackbox

Blackbox Helm chart 可在 Kubernetes 上运行 Explorer、MCP 和遥测接收服务。可先使用 SQLite 启动单个 Pod，也可使用 PostgreSQL 独立扩缩查询、接收、维护和会话摘要工作负载。

## 准备 chart 和镜像 {#prepare-the-chart-and-image}

准备 Helm、已连接到目标集群的 `kubectl`，以及包含 `deploy/helm/blackbox` 的源码。容器镜像应使用同一版本的源码构建。[Blackbox 源码](https://github.com/softprobe/blackbox)

如果使用本地 kind 集群，请构建与节点架构匹配的 Linux 镜像，再将其加载到集群中。请在架构匹配的 Linux 主机上，从源码根目录运行以下命令。

```sh
make image IMAGE=softprobe/blackbox:local
kind load docker-image softprobe/blackbox:local
```

如果使用其他集群，请将镜像上传到集群可以拉取的仓库，并在安装时设置对应的 `image.repository` 和 `image.tag`。

## 安装单个 Pod {#install-one-pod}

默认配置使用 SQLite 存放 DuckLake Catalog，并将 Parquet 写入持久卷。集群需要提供默认 StorageClass，也可以通过 `persistence.existingClaim` 指定已有的可写 PVC。

在 Blackbox 源码根目录安装 chart，并将 HTTP Service 转发到本机。

```sh
helm upgrade --install blackbox deploy/helm/blackbox \
  --namespace blackbox --create-namespace --wait \
  --set-string image.tag=local

kubectl -n blackbox port-forward svc/blackbox 8090:http
```

在浏览器打开 `http://127.0.0.1:8090/` 访问 Explorer，将 MCP 客户端连接至 `http://127.0.0.1:8090/mcp`，并将 OTLP/HTTP trace exporter 指向 `http://127.0.0.1:8090/v1/traces`。参见[直接发送 OTLP](/zh/blackbox/how-to/send-otlp-directly)和[使用 MCP 查询会话](/zh/blackbox/query/mcp)。

## 安装拆分工作负载 {#install-split-workloads}

拆分部署使用 Blackbox Pod 能访问的 PostgreSQL 数据库。数据库用户需要具备创建和迁移应用 schema 的权限。先创建命名空间和 Secret，在 Secret 的 `dsn` 键中保存 libpq 连接字符串。

```sh
kubectl create namespace blackbox
kubectl -n blackbox create secret generic blackbox-catalog \
  --from-file=dsn=/path/to/postgres-dsn
```

以下示例使用已有的 MinIO 存储桶。从保存 MinIO 访问密钥的文件创建 Secret。

```sh
kubectl -n blackbox create secret generic blackbox-object-store \
  --from-file=AWS_ACCESS_KEY_ID=/path/to/minio-access-key \
  --from-file=AWS_SECRET_ACCESS_KEY=/path/to/minio-secret-key
```

将 `storage.endpoint` 设置为 MinIO Service 的地址，把下列配置保存为 `blackbox-values.yaml`。为每套部署分配独立的数据库和存储前缀。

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

通过转发后的查询 Service 访问 Explorer 和 MCP。集群内的 trace exporter 可将数据发送到 `http://blackbox-ingest.blackbox.svc:8090/v1/traces`。需要调整副本数时，修改对应的 `roles.<role>.replicas`，然后重新执行 Helm 命令。

拆分部署的查询工作负载同时运行 Blackbox 的 `query`、`admin`、`mcp` 和 `ui` 角色。将副本数设为 `0` 可省略对应的工作负载及其 Service（如有）。整个部署至少保留一个副本。

## 选择 Catalog 和存储 {#catalog-and-storage}

SQLite 支持单 Pod、`topology: all` 和隔离工作区。使用对象存储时，SQLite Catalog 仍保存在 PVC 中。PostgreSQL 支持隔离或共享工作区，以及单体或拆分部署。

| `storage.type` | 所需配置 |
| --- | --- |
| `filesystem` | 通过 `persistence.existingClaim` 使用现有 PVC，或由 chart 创建。多 Pod 部署需要共享卷，并设置 `persistence.accessMode: ReadWriteMany`。 |
| `s3` | 设置 `storage.bucket`、`storage.region` 和 `storage.existingSecret`。Secret 包含 `AWS_ACCESS_KEY_ID`、`AWS_SECRET_ACCESS_KEY` 和可选的 `AWS_SESSION_TOKEN`。如需指定自定义 S3 端点，请设置 `storage.endpoint`。 |
| `gcs` | 设置 `storage.bucket` 和 `storage.existingSecret`。Secret 包含 `GCS_HMAC_ACCESS_KEY_ID` 和 `GCS_HMAC_SECRET`。 |
| `minio` | 设置 `storage.bucket`、`storage.endpoint` 和指向 S3 凭证 Secret 的 `storage.existingSecret`。 |
| `azure` | 将 `storage.bucket` 设为 Blob 容器名，将 `storage.endpoint` 设为以该容器为后端的 S3 网关地址，并通过 `storage.existingSecret` 指定网关的 S3 凭证 Secret。 |

安装前请创建对象存储桶或 Blob 容器。使用 `storage.prefix` 将 Parquet 文件写入独立前缀。

## Service 和 API 端点 {#services-and-endpoints}

Chart 创建使用 HTTP `8090` 端口的集群内部 `ClusterIP` Service。集群外的客户端可通过端口转发访问，也可自行配置 Ingress 或 Gateway。遥测使用 OTLP/HTTP。[Kubernetes Service](https://kubernetes.io/docs/concepts/services-networking/service/#type-clusterip)

| 部署方式 | Release 名为 `blackbox` 时的 Service | 端点 |
| --- | --- | --- |
| `all` | `blackbox` | 在同一个 Service 上提供 Explorer、MCP、查询、工作区管理和遥测接收 |
| `split` | `blackbox-query` | Explorer、MCP、查询和工作区管理 |
| `split` | `blackbox-ingest` | OTLP/HTTP 和评分接收 |

各 Service 提供 `GET /health` 和 `GET /ready`。维护和会话摘要工作负载在 Pod 上提供这两个探针端点，无需 Kubernetes Service。

| 操作 | 请求 |
| --- | --- |
| 打开 Explorer | 在单体或查询 Service 请求 `GET /` |
| 连接 MCP | 在单体或查询 Service 请求 `POST /mcp` |
| 搜索已记录的遥测 | 在单体或查询 Service 请求 `POST /v1/sessions/search`、`POST /v1/traces/search` 或 `POST /v1/spans/search` |
| 获取一条记录 | 在单体或查询 Service 请求 `GET /v1/sessions/{session_id}`、`GET /v1/traces/{trace_id}` 或 `GET /v1/spans/{span_id}` |
| 在隔离工作区中运行 SQL | 在单体或查询 Service 请求 `POST /v1/query/sql` |
| 发送 OTLP/HTTP | 在单体或接收 Service 请求 `POST /v1/traces`、`POST /v1/logs` 或 `POST /v1/metrics` |
| 提交评分 | 在单体或接收 Service 请求 `POST /v1/scores` |

查询工作负载同时提供 Explorer 的工作区管理和认证 API，例如 `GET /api/workspaces` 和 `GET /api/auth/config`。为 MCP 启用鉴权时，请将 `/oauth/` 和 `/.well-known/` 下的 OAuth 端点路由到同一个 Service。[HTTP API 请求示例](/zh/blackbox/query/http-api)

### 向团队开放访问

默认的 `auth.mode: local` 允许能访问 Service 的客户端直接访问工作区。请在受信网络内使用此模式。团队部署需要鉴权时，请使用 PostgreSQL，将 `auth.mode` 设置为 `supabase`，并通过 `auth.existingSecret` 引用包含服务端 Supabase 配置的 Secret。在该 Secret 中，将 `EXPLORER_PUBLIC_URL` 设置为 Explorer 的外部 HTTPS 地址。在拆分模式下，将 Explorer 和 MCP 流量路由到查询 Service，将遥测路由到接收 Service。参见[自托管 Blackbox](/zh/blackbox/self-hosting)。
