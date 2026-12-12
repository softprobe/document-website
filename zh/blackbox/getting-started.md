---
title: 快速开始
---

# 快速开始

从浏览器操作或 Agent 轮次一路追到后端，打开 HTTP 消息体，查清实际发生了什么。

| 你想做什么 | 从哪里开始 |
| --- | --- |
| 了解如何排查故障 | [查看一次已录制的订票会话](/zh/blackbox/how-to/investigate-a-failure)。 |
| 在本机调试自己的应用 | [在本机运行 Blackbox](#run-on-your-machine)，接入应用的遥测。 |
| 持续采集已部署应用的会话 | [将应用接入托管云](#connect-an-app-to-managed-cloud)，或使用持久化存储[自托管 Blackbox](/zh/blackbox/self-hosting)。 |

## 在本机运行 {#run-on-your-machine}

1. 从 [Blackbox v0.1.0-rc.1](https://github.com/softprobe/blackbox/releases/tag/v0.1.0-rc.1) 下载适用于你的操作系统和架构的压缩包与校验和。Linux 压缩包需要 glibc 2.39 或更高版本，并已在 Ubuntu 24.04 验证。macOS 压缩包已在 macOS 15 验证。
2. 在 Linux 上用 `sha256sum -c` 或在 macOS 上用 `shasum -a 256 -c` 核对下载的校验和。解压压缩包，在解压目录运行以下命令。保留 `bin/` 和 `lib/` 的目录结构。包含 `lib/duckdb-core/` 的压缩包可离线启动、接收本机 OTLP 数据并查询已存储的数据。较早的 CI 压缩包首次启动时会下载扩展。

   ```bash
   ./bin/blackbox up
   ```

3. 打开[本机的 Explorer](http://127.0.0.1:8090)。Blackbox 启动一个本机工作区，使用 SQLite 和本地 Parquet 文件，可直接查看 Explorer 和发送遥测。
4. 使用现有埋点[直接通过 OTLP 上报](/zh/blackbox/how-to/send-otlp-directly)，或[通过 OpenTelemetry Collector 转发](/zh/blackbox/how-to/send-otlp-with-collector)。发起一次请求，然后[确认首个会话](/zh/blackbox/how-to/confirm-first-session)。

Blackbox 接收任何兼容的 SDK、自动埋点工具或 Collector 上报的 OTLP trace。它用 `session.id` 把同一次用户操作过程归入一个会话，用 trace ID 在 Session Graph 中连接跨服务调用。[了解会话关联方式](/zh/blackbox/concepts#session)

如果应用尚未埋点，请[选择对应的技术栈指南](/zh/blackbox/instrumentation/)。Explorer 启动时工作区为空。接入应用期间，可以先[查看已录制的会话](/zh/blackbox/how-to/investigate-a-failure)。

### 将编码 Agent 连接到本机 MCP {#connect-local-mcp}

在本机运行 Blackbox 后，在客户端中添加其 Streamable HTTP 服务。默认本机实例可直接查询，无需登录。

::: code-group

```bash [Codex]
codex mcp add blackbox-local --url http://127.0.0.1:8090/mcp
```

```bash [Claude Code]
claude mcp add --transport http blackbox-local http://127.0.0.1:8090/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox-local": { "url": "http://127.0.0.1:8090/mcp" }
  }
}
```

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox-local": { "type": "http", "url": "http://127.0.0.1:8090/mcp" }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox-local": { "serverUrl": "http://127.0.0.1:8090/mcp" }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox-local --url http://127.0.0.1:8090/mcp
```

```json [Gemini CLI]
{
  "mcpServers": {
    "blackbox-local": { "httpUrl": "http://127.0.0.1:8090/mcp" }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox-local": { "serverUrl": "http://127.0.0.1:8090/mcp" }
  }
}
```

:::

[查看 JSON 配置文件路径](#client-configuration-files)

连接成功后，即可[请 Agent 排查会话](/zh/blackbox/how-to/investigate-with-mcp)。

## 将应用接入托管云 {#connect-an-app-to-managed-cloud}

通过托管云持续采集会话，并与团队一起排查问题。[登录 Explorer](https://explorer.softprobe.ai)并打开工作区。

### 选择应用接入方式 {#direct-otlp-export-for-existing-opentelemetry-apps}

手动接入时，打开 [Explorer 设置中的工作区采集密钥](https://explorer.softprobe.ai/?settings=1)，复制标记为 **Default** 的密钥，然后配置现有的 OpenTelemetry exporter。使用编码 Agent 时，选择对应标签页并连接托管 MCP。其他客户端见[登录指南](/zh/blackbox/coding-agent-skills)。

::: code-group

```bash [手动]
# 在提示时粘贴默认工作区采集密钥。
read -rsp 'Workspace Ingestion Key: ' INGESTION_KEY
printf '\n'
export OTEL_SERVICE_NAME="travel-ota"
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

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox": { "type": "http", "url": "https://explorer.softprobe.ai/mcp" }
  }
}
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox": { "serverUrl": "https://explorer.softprobe.ai/mcp" }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox --url https://explorer.softprobe.ai/mcp
```

```json [Gemini CLI]
{
  "mcpServers": {
    "blackbox": { "httpUrl": "https://explorer.softprobe.ai/mcp" }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox": { "serverUrl": "https://explorer.softprobe.ai/mcp" }
  }
}
```

:::

[查看 JSON 配置文件路径](#client-configuration-files)

使用 Agent 时，从客户端完成浏览器登录。然后打开应用仓库并发送以下提示。

```text
为这个应用设置 Blackbox 采集。通过 Blackbox MCP 调用 get_ingestion_key，获取当前工作区的默认密钥。把密钥存入应用的本地环境，并为应用使用的埋点配置上报。
```

手动接入时，如果还未为应用埋点，请查看[各技术栈的埋点指南](/zh/blackbox/instrumentation/)。Exporter 选项见[配置](/zh/blackbox/configuration#send-telemetry)。

### 确认首条数据

发起一次容易辨认的请求或 Agent 轮次。在 Explorer 中打开 **Sessions** 并找到该次运行。先[确认已收到的服务和消息体](/zh/blackbox/how-to/confirm-first-session)，再[请 Agent 排查](/zh/blackbox/how-to/investigate-with-mcp)。

### 客户端配置文件 {#client-configuration-files}

如果对应标签页提供的是 JSON，请将服务配置合并到客户端的配置文件中。

| 客户端 | 配置文件 |
| --- | --- |
| Cursor | `.cursor/mcp.json` |
| VS Code / Copilot | `.vscode/mcp.json` |
| Gemini CLI | `~/.gemini/settings.json` |
| Antigravity | `.agents/mcp_config.json` |
| Windsurf | `~/.codeium/windsurf/mcp_config.json` |

## 在自己的基础设施上运行服务 {#self-host}

如需在自己的基础设施上长期采集会话，参见[自托管 Blackbox](/zh/blackbox/self-hosting)。示例从回环地址上的单个工作区开始，使用持久化 PostgreSQL Catalog 和 Parquet 存储。部署给团队使用时，再配置鉴权。
