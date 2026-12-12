---
title: 自托管 Blackbox
---

# 自托管 Blackbox

在本机开发时，使用 [`blackbox up`](/zh/blackbox/getting-started#run-on-your-machine)。需要自定义存储并将 Blackbox 作为服务运行时，使用 `blackbox serve`。两种方式均由单个进程提供 Explorer、遥测接收、查询 API 和 MCP。

在 Kubernetes 上，[使用 Helm 安装 Blackbox](/zh/blackbox/install-helm)，可以运行单个 Pod，也可以独立扩缩遥测接收和查询工作负载。

## 使用 PostgreSQL 运行单个服务 {#run-one-server-with-postgresql}

此示例在回环地址运行单工作区 Blackbox。PostgreSQL 存放 DuckLake Catalog，Parquet 文件保存在持久化目录中。准备[快速开始](/zh/blackbox/getting-started#run-on-your-machine)中的可执行文件，以及 Blackbox 进程能够访问的 PostgreSQL 数据库。

将以下内容保存为 `blackbox.yaml`，并替换数据库凭证与存储目录。

```yaml
ducklake:
  metadata_path: "host=127.0.0.1 port=5432 dbname=blackbox user=blackbox password=REPLACE_ME"
  data_path: "/var/lib/blackbox/warehouse/"
  workspace_scope_mode: isolated
query:
  cache_dir: null
```

确保 Blackbox 进程对存储目录有写权限。如果配置文件中包含数据库密码，请限制文件的读取权限。在 Blackbox 解压目录中启动服务。

```bash
CONFIG_FILE=/absolute/path/to/blackbox.yaml \
  AUTH_MODE=local \
  SOFTPROBE_LISTEN_ADDR=off \
  SOFTPROBE_BLACKBOX_UI_LISTEN_ADDR=127.0.0.1:8090 \
  ./bin/blackbox serve --roles all
```

此示例只启用 Blackbox 的 HTTP 监听端口。在浏览器打开 `http://127.0.0.1:8090` 访问 Explorer，通过 `http://127.0.0.1:8090/mcp` 连接 MCP，并将 OTLP/HTTP trace exporter 指向 `http://127.0.0.1:8090/v1/traces`。

`AUTH_MODE=local` 下，应用可直接上报遥测，用户无需登录即可访问 Explorer 和 MCP。如需通过网络向团队提供服务，请配置 Supabase 项目与 `AUTH_MODE=supabase`，并使用 HTTPS。通过终端连接已启用鉴权的实例，参见[保存连接配置](/zh/blackbox/configuration#save-a-connection-profile)。

SQLite 支持隔离的工作区存储。PostgreSQL 支持隔离或共享的工作区存储。隔离模式为各工作区分配独立的 Parquet 存储位置。
