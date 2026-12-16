---
title: 自托管 Blackbox
---

# 自托管 Blackbox

在自己的基础设施上运行 Blackbox，将录制的会话保存在自己管理的存储中。每种部署都提供 Explorer、遥测接收、查询 API 和 MCP。

## 选择部署方式 {#choose-a-deployment}

| 运行环境 | 部署方式 |
| --- | --- |
| Kubernetes | [使用 Helm 安装](/zh/blackbox/install-helm)。使用 SQLite 运行单个 Pod，或使用 PostgreSQL 独立扩缩各个工作负载。 |
| 自己管理的服务器 | [使用 PostgreSQL 运行单个服务](#run-one-server-with-postgresql)。使用 Blackbox 可执行文件和持久化 Parquet 目录。 |
| 本地容器环境 | [在 Docker 中运行 Explorer](#run-explorer-with-docker-compose)。启动使用 SQLite Catalog 的 Blackbox 和内置 Explorer。 |

如果想用可执行文件在本机试用，请参见[在本机运行 Blackbox](/zh/blackbox/getting-started#run-on-your-machine)。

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

## 在 Docker 中运行 Explorer {#run-explorer-with-docker-compose}

在装有 Docker 且满足 [Blackbox 构建要求](https://github.com/softprobe/blackbox#readme)的 Linux 机器上构建 Blackbox 镜像。

### 1. 启动本地服务 {#_1-start-the-local-stack}

克隆 Blackbox，构建镜像，并使用持久化数据卷启动服务。

```bash
git clone https://github.com/softprobe/blackbox.git
cd blackbox
make image IMAGE=blackbox:local
docker run -d --name blackbox -p 127.0.0.1:8090:8090 \
  -v blackbox-data:/home/softprobe blackbox:local \
  /app/bin/blackbox up --host 0.0.0.0 --otlp-http-port 0 --otlp-grpc-port 0
```

打开 `http://127.0.0.1:8090`。在 `AUTH_MODE=local` 模式下，Explorer 直接打开工作区，无需登录。

### 2. 发送遥测到本地 Explorer {#_2-send-telemetry-to-your-local-explorer}

将 OpenTelemetry trace exporter 指向本地接收端点。

```bash
export OTEL_SERVICE_NAME="my-agent"
export SOFTPROBE_AGENT_NAME="my-agent"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:8090/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

运行应用或 Agent，然后在 Explorer 中查看采集的会话、span 和 trace。

### 3. 连接本地 MCP {#_3-connect-local-mcp}

将编码 Agent 连接到 `http://127.0.0.1:8090/mcp`。如果使用 OpenCode，请在项目目录中运行命令，将 MCP 服务器写入项目配置。

::: code-group

```bash [Claude Code]
claude mcp remove blackbox-local 2>/dev/null; claude mcp add --transport http blackbox-local http://127.0.0.1:8090/mcp
```

```bash [Codex]
codex mcp add blackbox-local --url http://127.0.0.1:8090/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox-local": {
      "url": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox-local": {
      "url": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox-local --url http://127.0.0.1:8090/mcp
```

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox-local": {
      "type": "http",
      "url": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

```json [Gemini CLI]
{
  "mcpServers": {
    "blackbox-local": {
      "httpUrl": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox-local": {
      "serverUrl": "http://127.0.0.1:8090/mcp"
    }
  }
}
```

:::

在 `AUTH_MODE=local` 模式下，Agent 无需登录即可使用 MCP。让它调用 `search_sessions` 来验证连接。

## 验证安装 {#confirm-your-installation}

发送一条应用 trace，在 Explorer 中打开，再通过 MCP 读取。重启后，确认这条 trace 仍可查看。参见[验证自托管工作区](/zh/blackbox/how-to/verify-self-hosting)。

## 使用托管云 {#use-managed-cloud}

如需托管存储和团队共享工作区，请[将应用接入托管云](/zh/blackbox/getting-started#connect-an-app-to-managed-cloud)。
