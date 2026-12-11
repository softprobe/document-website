---
title: 快速开始
---

# 快速开始

在 Explorer 中打开一条失败的 trace，找到出错的下游调用。接入自己的应用后，还可在同一个会话中回看浏览器操作，查看模型生成内容和工具调用。

| 你想做什么 | 从哪里开始 |
| --- | --- |
| 在本机调试 | [在本机运行 Blackbox](#run-on-your-machine)，查看一次示例结账故障。 |
| 持续采集已部署应用的会话 | [将应用接入托管云](#connect-an-app-to-managed-cloud)，或使用持久化存储[自托管 Blackbox](/zh/blackbox/self-hosting)。 |

## 在本机运行 {#run-on-your-machine}

1. 登录 GitHub，从 [Blackbox CI](https://github.com/softprobe/blackbox/actions/workflows/ci.yml) 的一次成功的 `main` 运行中下载 `blackbox-linux-amd64` 产物。[Blackbox Releases](https://github.com/softprobe/blackbox/releases) 提供带版本号的构建。
2. 解压 `blackbox-linux-amd64.tar.gz`，在解压目录运行以下命令。保留 `bin/` 和 `lib/` 的目录结构。首次启动会通过 HTTPS 下载 DuckDB 扩展。

   ```bash
   ./bin/blackbox up
   ```

3. 打开[本机的 Explorer](http://127.0.0.1:8090)。Blackbox 启动一个本机工作区，使用 SQLite 和本地 Parquet 文件，可直接查看 Explorer 和发送遥测。
4. [发送示例结账请求](/zh/blackbox/workflows#try-a-failed-checkout)。打开 trace，查看 `payments` 返回的 `503` 如何导致结账请求返回 `502`。

接入自己的应用时，请[选择 OpenTelemetry 上报地址](/zh/blackbox/configuration#send-telemetry)，并[确认首个会话](/zh/blackbox/workflows#confirm-your-first-session)。如需用编码 Agent 排查，可直接连接 `http://127.0.0.1:8090/mcp`。

## 将应用接入托管云 {#connect-an-app-to-managed-cloud}

通过托管云持续采集会话，并与团队一起排查问题。[登录 Explorer](https://explorer.softprobe.ai)并打开工作区。

### 选择应用接入方式 {#direct-otlp-export-for-existing-opentelemetry-apps}

手动接入时，打开 [Explorer 设置中的工作区采集密钥](https://explorer.softprobe.ai/?settings=1)，复制标记为 **Default** 的密钥，然后配置现有的 OpenTelemetry exporter。使用编码 Agent 时，选择对应标签页并连接托管 MCP。其他客户端见[登录指南](/zh/blackbox/coding-agent-skills)。

::: code-group

```bash [手动]
# 在提示时粘贴默认工作区采集密钥。
read -rsp 'Workspace Ingestion Key: ' INGESTION_KEY
printf '\n'
export OTEL_SERVICE_NAME="checkout"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
```

```bash [Codex]
codex mcp add blackbox --url https://explorer.softprobe.ai/mcp
codex mcp login blackbox
```

```bash [Claude Code]
claude mcp add --transport http blackbox https://explorer.softprobe.ai/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox": { "url": "https://explorer.softprobe.ai/mcp" }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox": { "url": "https://explorer.softprobe.ai/mcp" }
  }
}
```

:::

使用 Agent 时，从客户端完成浏览器登录。然后打开应用仓库并发送以下提示。

> 为这个应用设置 Blackbox 采集。通过 Blackbox MCP 调用 get_ingestion_key，获取当前工作区的默认密钥。把密钥存入应用的本地环境，并为应用使用的埋点配置上报。

手动接入时，如果还未为应用埋点，请查看[各技术栈的接入说明](/zh/blackbox/)。Exporter 选项见[配置](/zh/blackbox/configuration#send-telemetry)。

### 确认首条数据

发起一次容易辨认的请求或 Agent 轮次。在 Explorer 中打开 **Sessions** 并找到该次运行。先[确认已收到的服务和消息体](/zh/blackbox/workflows#confirm-your-first-session)，再[请 Agent 排查](/zh/blackbox/workflows#investigate-with-mcp)。

## 在自己的基础设施上运行服务 {#self-host}

如需在自己的基础设施上长期采集会话，参见[自托管 Blackbox](/zh/blackbox/self-hosting)。示例从回环地址上的单个工作区开始，使用持久化 PostgreSQL Catalog 和 Parquet 存储。部署给团队使用时，再配置鉴权。
