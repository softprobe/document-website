---
title: 快速开始
---

# 快速开始

你可以使用单可执行文件 `blackbox` 在**本地零鉴权**启动（SQLite DuckLake + 本地 Parquet + 内嵌 Explorer UI + MCP），或在 [Softprobe Explorer](https://explorer.softprobe.ai) 中获取工作区的 **Workspace Ingestion Key** 上报到托管云端。

## 最快本地方式：单文件 `blackbox`（无需鉴权）

安装独立的 `blackbox` 可执行文件并启动本地守护进程（默认将 SQLite Catalog 与 Parquet 存储于 `~/.blackbox`）：

```bash
curl -fsSL https://install.softprobe.ai/install.sh | bash -s -- --product blackbox
# macOS / Linux 也可通过 Homebrew 安装：
# brew install softprobe/tap/blackbox

blackbox up
```

`blackbox up` 会在 `http://127.0.0.1:8090` 启动 Explorer UI、API 与 `/mcp`，并在 `:4318`（OTLP/HTTP）与 `:4317`（OTLP/gRPC）接收遥测，无需登录或配置密钥。

捕获任意进程或服务、检索链路并将其导出为可本地回放的 `.blackbox/cases/*.yaml`：

```bash
# 运行目标进程并自动注入 OTLP 环境变量（或挂载 sp-agent-java / OBI）
blackbox run --service checkout-api -- node server.js

# 查询本地捕获的 Session、Trace 与日志（支持 --json 输出）
blackbox sessions search
blackbox traces search --service checkout-api
blackbox logs search --query '{service_name="checkout-api"}'

# 将捕获的 trace 转为 .blackbox/cases/checkout-smoke.yaml 并在本地回放校验
blackbox pull <trace_id> --name checkout-smoke
blackbox replay .blackbox/cases/checkout-smoke.yaml --target http://127.0.0.1:8080
```

如需将 CLI 或 `blackbox mcp` 指向托管云端，可运行 `blackbox login --url https://softprobe.ai --token <token>` 保存配置，并通过 `blackbox use cloud` / `blackbox use local` 一键切换环境。

## 最快云端方式：在编码 Agent 中一句话完成配置

1. 在 Claude Code、Cursor、Codex、OpenCode 或 Antigravity 中安装 `softprobe-blackbox` 插件（参见 [用编码 Agent 排查](/zh/blackbox/coding-agent-skills)）。
2. 运行 `/blackbox:setup`，或直接输入 `"Set up Blackbox for this repo"`（用于 AI Agent 与全栈应用）或 `"Set up Blackbox API tracing for this backend"`（用于后端服务）。
3. 如弹出浏览器授权窗口，点击完成登录。编码 Agent 会确认工作区、将 Workspace Ingestion Key（`INGESTION_KEY`）写入 `.env.local`、接入对应 SDK 或 `obi.yaml`（设置 `service.name` 与可选 `agent.name`），并返回可点击的 Explorer 会话链接。

完整角色与任务提示映射见 [用编码 Agent 快速开始](/zh/ui-testing/agent-quickstart)。如需在控制台手动配置，请按下方步骤操作。

## 流程

```mermaid
flowchart LR
  explorer["Explorer · 获取 Workspace Ingestion Key"]
  mcp["添加 Blackbox MCP + OAuth"]
  prompt["复制设置提示"]
  paste["粘贴到编码 Agent"]
  verify["检查连接"]
  explorer --> mcp --> prompt --> paste --> verify
```

## 1. 获取 Workspace Ingestion Key

每个工作区都会自动配备仅限遥测写入的 **Workspace Ingestion Key**（`spk_...`），无需预先手动注册 Agent。在 Softprobe Explorer 中打开 **Settings → Ingestion Keys**（或 **Setup**）即可复制或创建密钥，也可让编码 Agent 调用 `get_ingestion_key` 或 `bootstrap_project`。

Workspace Ingestion Key 仅可向 `https://explorer.softprobe.ai/api/thelake/v1/traces` 上报 OTLP 遥测数据，无法读取 Session 或管理密钥。服务（`service.name`）与 AI Agent（`agent.name`）会在收到遥测 Span 后自动出现在 Explorer 中。

## 2. 添加 Blackbox MCP 并登录

按照 Explorer 中显示的命令，在 Claude Code、Codex、Cursor、OpenCode 或 Antigravity（`agy`）中将 `https://explorer.softprobe.ai/mcp` 添加为 `blackbox`，随后完成 Explorer OAuth 登录。编码 Agent 通过该 OAuth 连接调用 `list_workspaces`、`search_sessions` 与 `get_session_spans`。

客户端安装命令详见 [用编码 Agent 排查](/zh/blackbox/coding-agent-skills)。

## 3. 配置遥测采集

在 Explorer **Setup** 页面复制设置提示，或通过 `bootstrap_project` MCP 工具按项目名、集成框架和环境生成 Blackbox 设置提示，再将其粘贴到应用仓库中的编码 Agent。该提示包含 Workspace Ingestion Key、`@softprobe/web-record` 浏览器配置、官方 OpenTelemetry OBI v1.0.0（`obi.yaml`）后端配置，以及各层具有独立 OpenTelemetry `service.name` 与可选 `agent.name` 的 AI 框架埋点：

| 应用集成 | 设置提示配置的内容 |
|----------|--------------------|
| **Traditional web app** | 浏览器入口中的 `@softprobe/web-record`（设置浏览器 `serviceName`）与后端官方 OpenTelemetry OBI v1.0.0（每个后端设置 `OTEL_SERVICE_NAME`） |
| **LangChain** | 浏览器与 OBI 采集，外加 Python `softprobe[langchain]` 或 TypeScript `@softprobe/langchain` |
| **Vercel AI** | 浏览器与 OBI 采集，外加 `@softprobe/vercel-ai-sdk` 与 `@softprobe/tracing`（设置 AI 服务 `serviceName`） |
| **OpenCode** | 浏览器与 OBI 采集，外加 `@softprobe/opencode-plugin` |
| **OpenTelemetry GenAI、OpenInference 或 OpenLLMetry** | 标准 OTLP HTTP 追踪直接上报至 Blackbox，配置 `OTEL_SERVICE_NAME`，无需自定义 Softprobe 属性 |

### 现有 OpenTelemetry 应用直接导出 OTLP

如果服务已使用 OpenTelemetry GenAI（`gen_ai.*`）、Arize OpenInference（`openinference.*`）或 Traceloop OpenLLMetry（`traceloop.*`）生成 span，可将标准 OTLP HTTP Exporter 直接指向 Blackbox，无需添加自定义 span 属性：

```sh
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"
export OTEL_SERVICE_NAME="my-agent"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer-staging.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment.name=staging"
```

请在 Agent 或请求 span 上设置 `gen_ai.conversation.id` 或 `session.id` 以按会话归组轮次，并为浏览器应用、AI Agent 与后端服务分别设置不同的 `serviceName` 或 `OTEL_SERVICE_NAME`，以便 **Graph** 与 **Span Detail** 清晰区分各个服务。

#### 官方 OBI Config v2

OBI Config v2 不会自动把 OTLP 环境变量复制到 exporter 配置。在 `obi.yaml` 中引用完整 traces URL；`otlp_http` exporter 与 `encoding: protobuf` 用于 HTTP/protobuf。trace-specific endpoint 按原样使用；如果使用通用 `OTEL_EXPORTER_OTLP_ENDPOINT`，请在 YAML 中追加 `/v1/traces`。将 Ingestion Key 保存在 OBI 进程环境变量中，并在 YAML 中插值：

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

在每个被埋点的应用或容器上设置 `OTEL_RESOURCE_ATTRIBUTES=deployment.environment.name=staging`，使 OBI 为该工作负载的 span 附加环境属性。Config v2 顶层 `resource.attributes` 仅支持 `service.name`、`service.namespace`、`host.name` 与 `host.id`，不能全局设置 `deployment.environment.name`。

完整说明见 [OpenCode 安装](/zh/blackbox/opencode) 与 [LangChain 安装](/zh/blackbox/langchain)。

## 4. 验证采集

在应用中运行一次合成旅程，然后让编码 Agent 通过 Blackbox MCP 验证采集到的 Session，或在 Explorer 点击 **Check connection**。Explorer 会检查服务 span 是否出现在 **Graph** 中，并在 AI 应用中检查 `agent`、`generation` 与 `tool` 步骤是否出现在 **Trajectory** 中。

## 下一步

- [OpenCode 安装](/zh/blackbox/opencode)
- [LangChain 安装](/zh/blackbox/langchain)
- [概念](/zh/blackbox/concepts)
