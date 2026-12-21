---
title: Blackbox 配置
---

# Blackbox 配置

## 配置放在哪里

| 想修改的设置 | 配置方式 |
| --- | --- |
| 本地数据目录或端口 | 使用 `blackbox up` 的参数。默认数据目录为 `~/.blackbox`，Explorer、API 与 MCP 监听 `127.0.0.1:8090`，OTLP/HTTP 监听 `127.0.0.1:4318`，OTLP/gRPC 监听 `127.0.0.1:4317`。 |
| 终端查询或 stdio 桥接连接的服务 | 使用 `blackbox login` 把连接配置保存到 `~/.blackbox/config.toml`。用 `blackbox use` 切换配置，也可用 `--profile` 或 `--url` 指定单次命令。 |
| 应用上报遥测的地址 | 配置应用的 OpenTelemetry exporter，或通过 `blackbox run` 启动应用。默认本地 OTLP/HTTP 基础地址是 `http://127.0.0.1:4318`，完整追踪地址是 `http://127.0.0.1:4318/v1/traces`。 |
| 自管服务器上的 Catalog、存储、监听地址或鉴权 | 使用 `blackbox serve`，通过 `CONFIG_FILE` 指定 YAML 文件，并设置服务端环境变量。参见[服务端示例](/zh/blackbox/self-hosting#run-one-server-with-postgresql)。 |
| Kubernetes 上的 Catalog、存储或副本数 | 设置 [Helm 配置项](#helm-values)。 |

未设置 `CONFIG_FILE` 时，`serve` 会在当前工作目录查找 `config.yaml`。找不到该文件时，使用内置的服务端默认配置。

以下参数为第二个本地实例指定独立的数据目录和端口。

```bash
blackbox up --data-dir "$HOME/.blackbox-checkout" \
  --port 18090 --otlp-http-port 14318 --otlp-grpc-port 0
```

`--data-dir` 修改当前服务存放 SQLite Catalog 和 Parquet 数据的位置，CLI 仍从 `~/.blackbox/config.toml` 读取连接配置。可以用 `blackbox --url http://127.0.0.1:18090 sessions search` 查询这个实例，并向 `http://127.0.0.1:14318/v1/traces` 上报 OTLP/HTTP。将独立的 OTLP 端口设为 `0` 可关闭对应监听。

## 各环境的端点 {#managed-cloud-endpoints}

请选择工作区所在环境的端点。采集密钥仅适用于其所属环境中的工作区。

| 环境 | Explorer | MCP | OTLP/HTTP 追踪端点 |
| --- | --- | --- | --- |
| 生产环境（切换后） | `https://blackbox.softprobe.ai/explorer` | `https://blackbox.softprobe.ai/mcp` | `https://blackbox.softprobe.ai/v1/traces` |
| Staging | `https://blackbox-staging.softprobe.ai/explorer` | `https://blackbox-staging.softprobe.ai/mcp` | `https://blackbox-staging.softprobe.ai/v1/traces` |
| 本机默认 | `http://127.0.0.1:8090` | `http://127.0.0.1:8090/mcp` | `http://127.0.0.1:4318/v1/traces` |

## 上报遥测 {#send-telemetry}

已使用 OpenTelemetry 上报 trace 的应用可以直接使用以下设置。为每个服务设置不同的 `OTEL_SERVICE_NAME`。Trace 地址需要包含完整路径。

::: code-group

```bash [本机]
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:4318/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

```bash [自托管]
# 对应自托管指南中的单工作区回环地址示例。
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:8090/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

```bash [生产环境（切换后）]
# 在工作区设置中获取 INGESTION_KEY。
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://blackbox.softprobe.ai/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

:::

本机示例使用单个工作区。启动 exporter 时，请使用未保存鉴权请求头的环境。接入托管云时，可[在 Explorer 复制默认采集密钥，或通过 MCP 获取](/zh/blackbox/getting-started#connect-an-app-to-managed-cloud)。此密钥用于写入遥测。

使用基础地址 `OTEL_EXPORTER_OTLP_ENDPOINT` 时，请省略 `/v1/traces`，exporter 会追加这段路径。在希望关联到同一会话的各部分之间传递相同的会话 ID。参见[会话](/zh/blackbox/concepts#session)。

每个环境使用一个域名。通过同一个 API 基础地址上报和查询数据，Explorer 页面位于 `/explorer`。

使用 Softprobe SDK 上报评分时，将 `SOFTPROBE_BASE_URL` 设为 API 基础地址，例如托管云的 `https://blackbox.softprobe.ai`。Trace 上报地址通过 OTLP 设置单独配置。

### 配置 OBI exporter {#configure-the-obi-exporter}

参见 [OBI 埋点指南](/zh/blackbox/instrumentation/obi)，配置进程选择、trace 上下文传递和可选消息体采集。

OBI Config v2 需要在 `obi.yaml` 中显式引用完整的上报地址。接入托管云时，添加下方的 `Authorization` 请求头。使用 `AUTH_MODE=local` 的本机工作区时，省略 `headers` 列表。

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

## 保存连接配置 {#save-a-connection-profile}

内置的 `local` 配置连接 `http://127.0.0.1:8090`。如需在终端查询托管的 Blackbox API，`blackbox login` 可以将已有的用户访问令牌存入 `~/.blackbox/config.toml`。CLI 连接配置与 Agent 直连 MCP 的 OAuth 凭证分别保存。将 `BLACKBOX_ACCESS_TOKEN` 设置为该服务的用户访问令牌，再运行以下命令。

```bash
SOFTPROBE_TOKEN="$BLACKBOX_ACCESS_TOKEN" \
  blackbox login --name team --url https://blackbox.example.com

blackbox --profile team sessions search --json
blackbox use local
```

`login` 保存服务的基础 URL 并选中新配置。`--url` 和 `--token` 可以覆盖单次命令的连接设置。请像保护其他含访问令牌的文件一样保护此配置文件。

使用 `blackbox run` 启动向托管服务上报的应用时，请在 `OTEL_EXPORTER_OTLP_HEADERS` 中设置采集密钥。未设置该变量时，`blackbox run` 会把当前连接配置中的令牌传给 exporter。

## Helm 配置项 {#helm-values}

以下配置适用于[使用 Helm 安装 Blackbox](/zh/blackbox/install-helm)的部署。

### Catalog 和存储 {#helm-storage}

| `catalog.type` | 部署方式 | `catalog.workspaceScope` | 要求 |
| --- | --- | --- | --- |
| `sqlite` | `all`，单副本 | `isolated` | Catalog 需要持久卷。Parquet 写入对象存储时也需要该持久卷。 |
| `postgres` | `all` 或 `split` | `isolated` 或 `shared` | 可访问的 PostgreSQL 数据库，以及通过 `catalog.existingSecret` 指定的、包含 `dsn` 键的 Secret。 |

| `storage.type` | 所需配置 |
| --- | --- |
| `filesystem` | 由 chart 创建 PVC，或通过 `persistence.existingClaim` 指定已有 PVC。多 Pod 部署需要共享卷，并设置 `persistence.accessMode: ReadWriteMany`。 |
| `s3` | 设置 `storage.bucket`、`storage.region` 和 `storage.existingSecret`。Secret 包含 `AWS_ACCESS_KEY_ID`、`AWS_SECRET_ACCESS_KEY` 和可选的 `AWS_SESSION_TOKEN`。如需指定自定义 S3 端点，请设置 `storage.endpoint`。 |
| `gcs` | 设置 `storage.bucket` 和 `storage.existingSecret`。Secret 包含 `GCS_HMAC_ACCESS_KEY_ID` 和 `GCS_HMAC_SECRET`。 |
| `minio` | 设置 `storage.bucket`、`storage.endpoint` 和指向 S3 凭证 Secret 的 `storage.existingSecret`。 |
| `azure` | 将 `storage.bucket` 设为 Blob 容器名，将 `storage.endpoint` 设为以该容器为后端的 S3 网关地址，并通过 `storage.existingSecret` 指定网关的 S3 凭证 Secret。 |

对象存储需要已有的存储桶或 Blob 容器。`storage.prefix` 指定 Parquet 文件在对象存储中的前缀。

### 工作负载 {#helm-workloads}

`topology: all` 使用 `roles.all`。`topology: split` 使用 `roles.query`、`roles.ingest`、`roles.maintenance` 和 `roles.session-summary`。每个工作负载都可设置 `replicas` 和 `resources`。拆分部署中的查询工作负载同时运行 `query`、`admin`、`mcp` 和 `ui` 角色。

拆分工作负载设为 `replicas: 0` 时，chart 会省略对应的 Deployment 和 Service。每个部署至少需要一个副本。

### Service 和 API 端点 {#helm-services}

Chart 创建使用 HTTP `8090` 端口的集群内部 `ClusterIP` Service。下表以 release 名 `blackbox` 为例。[Kubernetes Service](https://kubernetes.io/docs/concepts/services-networking/service/#type-clusterip)

| 部署方式 | Service | 用途 |
| --- | --- | --- |
| `all` | `blackbox` | Explorer、MCP、查询、工作区管理和遥测接收 |
| `split` | `blackbox-query` | Explorer、MCP、查询和工作区管理 |
| `split` | `blackbox-ingest` | OTLP/HTTP 和评分接收 |

各 Service 提供 `GET /health` 和 `GET /ready`。在拆分部署中，维护与会话摘要工作负载在 Pod 上提供这两个探针端点。

| 操作 | 请求 | 拆分部署的 Service |
| --- | --- | --- |
| 打开 Explorer | 托管云 `GET /explorer`，自托管 `GET /` | 查询 |
| 连接 MCP | `POST /mcp` | 查询 |
| 搜索已记录的遥测 | `POST /v1/sessions/search`、`POST /v1/traces/search` 或 `POST /v1/spans/search` | 查询 |
| 获取一条记录 | `GET /v1/sessions/{session_id}`、`GET /v1/traces/{trace_id}` 或 `GET /v1/spans/{span_id}` | 查询 |
| 读取浏览器画面录制 | `GET /v1/sessions/{session_id}/recording` | 查询 |
| 在隔离工作区中运行 SQL | `POST /v1/query/sql` | 查询 |
| 发送 OTLP/HTTP | `POST /v1/traces`、`POST /v1/logs` 或 `POST /v1/metrics` | 接收 |
| 提交评分 | `POST /v1/scores` | 接收 |

Explorer 通过查询 Service 访问 `GET /api/workspaces` 和 `GET /api/auth/config`。启用鉴权的 MCP 使用同一 Service 上的 `/oauth/` 和 `/.well-known/` 端点。[HTTP API 请求示例](/zh/blackbox/query/http-api)
