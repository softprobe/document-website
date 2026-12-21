---
title: 端到端会话追踪
---

# 端到端会话追踪

使用 [Travel OTA v3.0.0](https://github.com/softprobe/demo-ota/releases/tag/v3.0.0) 搜索航班、订座、支付并出票。在同一个 Blackbox 会话中查看浏览器、REST 后端，以及 AI 版本中的模型调用和工具执行。

经典网页直接调用 REST 后端。AI 版本的 Agent 服务负责 `/agent/api/*`、对话状态、预订审核、模型调用和工具编排。Java 后端负责搜索、订座、订单查询、支付和出票。其他语言的后端可沿用同一组 REST 契约，Agent API 仍由 Agent 服务提供。[Travel OTA v3.0.0 接口契约](https://github.com/softprobe/demo-ota/blob/v3.0.0/contracts/agent-protocol.md)

## 运行演示 {#run-the-demo-in-one-docker-command}

准备 Docker 和 [Softprobe Explorer](https://blackbox.softprobe.ai/explorer) 工作区的采集密钥。在 Explorer 中打开 **Settings → Ingestion Keys** 获取密钥。仅使用演示中的虚构旅客和支付信息。

| 版本 | 预埋点标签 | 应用镜像标签 |
| --- | --- | --- |
| 经典网页 | `v3.0.0-rc.1-classic-blackbox` | `v3.0.0-rc.1-classic` |
| Vercel AI | `v3.0.0-rc.1-vercel-ai-blackbox` | `v3.0.0-rc.1-vercel-ai` |
| LangGraph | `v3.0.0-rc.1-langgraph-py-blackbox` | `v3.0.0-rc.1-langgraph-py` |
| Google ADK | `v3.0.0-rc.1-google-adk-py-blackbox` | `v3.0.0-rc.1-google-adk-py` |

这里使用已发布的 `v3.0.0-rc.1` 镜像。预埋点镜像包含下文列出的采集修复。使用应用镜像时，在应用外配置埋点。经典网页无需模型密钥。每次在端口 `8080` 上启动一个版本。 [已发布的容器标签](https://hub.docker.com/r/softprobe/demo-ota/tags?name=v3.0.0-rc.1)

```sh
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"

docker run --rm --privileged -p 127.0.0.1:8080:8080 \
  -e INGESTION_KEY \
  docker.io/softprobe/demo-ota:v3.0.0-rc.1-classic-blackbox
```

运行 AI 版本时，为 Agent 配置 Gemini API 密钥。使用表中的标签即可切换框架。

```sh
export GOOGLE_GENERATIVE_AI_API_KEY="YOUR_GEMINI_API_KEY"

docker run --rm --privileged -p 127.0.0.1:8080:8080 \
  -e INGESTION_KEY \
  -e GOOGLE_GENERATIVE_AI_API_KEY \
  docker.io/softprobe/demo-ota:v3.0.0-rc.1-vercel-ai-blackbox
```

Linux eBPF 或 tracefs 不可用时，镜像会使用内置的 OpenTelemetry Java Agent 采集 Java HTTP span 和状态码。要采集本演练允许的请求和响应消息体，请使用上面的 Linux OBI 启动方式。

### 将演示数据发送到本机 Blackbox {#send-the-demo-to-local-blackbox}

在 Linux 上[启动 Blackbox 原生安装包](/zh/blackbox/getting-started#run-on-your-machine)。打开本机 Explorer 的 **Settings → Ingestion Keys**，复制本地工作区的采集密钥。使用 host 网络运行同一个预埋点经典网页镜像，让后端和浏览器都能访问本机 OTLP/HTTP 端口。

```sh
export INGESTION_KEY="spk_REPLACE_WITH_LOCAL_WORKSPACE_KEY"

docker run --rm --privileged --network host \
  -e INGESTION_KEY \
  -e OTEL_EXPORTER_OTLP_TRACES_ENDPOINT=http://127.0.0.1:4318/v1/traces \
  docker.io/softprobe/demo-ota:v3.0.0-rc.1-classic-blackbox
```

如果修改了 OTLP/HTTP 端口，请使用 `blackbox up` 打印的 `OTLP HTTP` 地址。完成下面的行程，并在[本机 Explorer](http://127.0.0.1:8090) 打开会话。将会话 ID 填入 [DuckDB 只读查询](/zh/blackbox/query/duckdb)，从原有的本机仓库读取同一份采集数据。也可以在 [Polars](/zh/blackbox/query/polars) 中使用同一个目录和会话 ID。

### 为 v3.0.0 构建包含采集修复的镜像 {#build-the-capture-fixes-for-v3-0-0}

已发布的 v3.0.0 Blackbox 镜像尚未包含完整会话采集的修复。经典网页缺少浏览器订单查询的消息体，且使用仅遮盖机密字段的输入策略。Vercel AI 缺少 Agent 审核和支付 span，LangGraph 可能重复采集这两个请求。Google ADK 2.16.1 与镜像内的 OpenTelemetry 版本不兼容，导致 Agent 无法启动。已发布的 `v3.0.0-rc.1` 镜像包含这些修复。若需基于原有的纯 `v3.0.0` 镜像启用同样的埋点，可从指定源码版本构建叠加镜像。 [构建命令](/en/blackbox/end-to-end-session-tracing#build-the-capture-fixes-for-v3-0-0)

## 在 Session Graph 中查看订票过程 {#_3-run-a-journey-and-inspect-the-session-graph}

1. 打开[经典网页](http://127.0.0.1:8080/)或[订票 Agent](http://127.0.0.1:8080/agent)，搜索未来某天从 LHR 到 CDG 的单程经济舱航班。
2. 选择机票，输入示例旅客姓名 `Alex Demo`，确认预订并记录订单编号。
3. 使用演示的沙盒支付信息完成支付和出票。
4. 在 Explorer 中打开 **Sessions**，选择本次行程。用 **Graph** 和 **Span Detail** 对照各段请求和响应，确认支付及出票对应同一笔订单。

经典网页使用 `travel-ota-web` 服务名。AI 版本使用 `travel-web` 和 `travel-agent`，两个版本的传统后端均使用 `travel-ota`。在 REST span 中核对 `/api/flights/search`、`/api/flights/book`、实际调用的 `/api/flights/orders/query` 和 `/api/flights/payandissue`。如果采集到了下游消息体，请检查支付授权及关联的 `TICKET_ISSUED` 确认通知。AI 版本还应查看模型输入输出、工具参数和结果，以及模型提供的推理 span。消息体是否可见取决于埋点配置与协议。

复制会话 ID 和采集的 UTC 时间范围，即可[查询同一个会话](/zh/blackbox/query/)。完成后按 `Ctrl+C` 停止演示。

## 接入你的应用 {#use-your-own-app}

- 前端用[浏览器录制](/zh/blackbox/reference/web-record)采集 DOM 和浏览器 HTTP 请求。
- AI Agent 可使用 [Vercel AI](/zh/blackbox/vercel-ai-sdk)、[LangChain 与 LangGraph](/zh/blackbox/langchain) 或 [Softprobe Python SDK](/zh/blackbox/reference/softprobe-py)。
- 后端可以沿用 [OpenTelemetry SDK](/zh/blackbox/instrumentation/#use-opentelemetry)，或通过 [OpenTelemetry eBPF（OBI）](/zh/blackbox/instrumentation/obi)采集 Linux 服务。

[完整演示说明（英文）](/en/blackbox/end-to-end-session-tracing)包含自托管配置、支持的镜像和各层埋点细节。
