---
title: 使用 Helm 安装 Blackbox
---

# 使用 Helm 安装 Blackbox

使用 Helm 在 Kubernetes 集群中运行 Blackbox。根据扩缩容和存储需求选择安装方式。

- [安装单个 Pod](#install-one-pod)，在同一个 Pod 上运行 Explorer、MCP 和遥测接收。此示例使用 SQLite 和持久卷。
- [安装拆分工作负载](#install-split-workloads)，独立扩缩查询、遥测接收、维护和会话摘要工作负载。此方式需要 PostgreSQL。

## 准备 chart 和镜像 {#prepare-the-chart-and-image}

准备 Helm、已连接到目标集群的 `kubectl`，以及包含 `deploy/helm/blackbox` 的源码。容器镜像应使用同一版本的源码构建。[Blackbox 源码](https://github.com/softprobe/blackbox)

如果使用本地 kind 集群，请构建与节点架构匹配的 Linux 镜像，再将其加载到集群中。请在架构匹配的 Linux 主机上，从源码根目录运行以下命令。

```sh
make image IMAGE=softprobe/blackbox:local
kind load docker-image softprobe/blackbox:local
```

如果集群从镜像仓库拉取镜像，请将镜像上传到集群可访问的仓库，并在 Helm 安装时设置对应的 `image.repository` 和 `image.tag`。

## 安装单个 Pod {#install-one-pod}

默认配置使用 SQLite 存放 DuckLake Catalog，并将 Parquet 写入持久卷。集群需要提供默认 StorageClass，也可以通过 `persistence.existingClaim` 指定已有的可写 PVC。

在 Blackbox 源码根目录安装 chart，并将 HTTP Service 转发到本机。

```sh
helm upgrade --install blackbox deploy/helm/blackbox \
  --namespace blackbox --create-namespace --wait \
  --set-string image.tag=local

kubectl -n blackbox port-forward svc/blackbox 8090:http
```

Helm 报告 release 部署成功后，[验证安装](#confirm-the-installation)。

## 安装拆分工作负载 {#install-split-workloads}

使用 Blackbox Pod 能访问的 PostgreSQL 数据库。授予数据库用户创建和迁移应用 schema 的权限。创建命名空间和 Secret，在 Secret 的 `dsn` 键中保存 libpq 连接字符串。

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

将 `storage.endpoint` 设置为 MinIO Service 的地址。为每套部署分配独立的数据库和存储前缀。把下列配置保存为 `blackbox-values.yaml`。如需使用其他存储服务，参见 [Helm 的 Catalog 和存储配置](/zh/blackbox/configuration#helm-storage)。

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

需要调整副本数时，修改对应的 `roles.<role>.replicas`，再运行 Helm 安装命令。参见 [Helm 工作负载配置](/zh/blackbox/configuration#helm-workloads)。

## 验证安装 {#confirm-the-installation}

在 `http://127.0.0.1:8090/` 打开 Explorer，并将 MCP 客户端连接到 `http://127.0.0.1:8090/mcp`。根据安装方式选择 trace 接收地址。

| 安装方式 | OTLP/HTTP trace 接收地址 |
| --- | --- |
| 单个 Pod，通过转发后的 Service | `http://127.0.0.1:8090/v1/traces` |
| 拆分工作负载，从集群内访问 | `http://blackbox-ingest.blackbox.svc:8090/v1/traces` |

从应用发送一条 trace，确认 Explorer 和 MCP 都能读取。参见[验证自托管工作区](/zh/blackbox/how-to/verify-self-hosting)。

## 向团队开放访问 {#share-with-your-team}

示例使用 `auth.mode: local`。请将 Service 保留在受信网络内，因为能访问 Service 的客户端可以直接访问工作区。

面向团队部署时，使用 PostgreSQL 并设置 `auth.mode: supabase`。将 `auth.existingSecret` 指向包含 Supabase 配置的 Secret。在该 Secret 中，将 `EXPLORER_PUBLIC_URL` 设置为 Explorer 的外部 HTTPS 地址。

配置 Ingress 或 Gateway，通过 HTTPS 提供访问。对于拆分工作负载，将 Explorer、MCP 和查询流量路由到 `blackbox-query`，将遥测流量路由到 `blackbox-ingest`。参见 [Helm Service 和 API 端点](/zh/blackbox/configuration#helm-services)。
