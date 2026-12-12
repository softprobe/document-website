---
title: LangChain
---

# LangChain 安装

为 [LangChain](https://www.langchain.com/) 与 [LangGraph](https://langchain-ai.github.io/langgraph/) 安装 Softprobe Blackbox。接入新仓库时，建议优先使用 [快速开始](/zh/blackbox/getting-started) 中从 Explorer 复制的设置提示。

Softprobe 直接复用应用自身的会话与用户 ID（如 LangGraph `thread_id`、chat ID 与 `user_id`），不会另行生成替代 session UUID。Softprobe 采用增量接入方式，保留你现有的全部 callbacks。

## 推荐配置

### 1. 安装

**Python**

```bash
pip install 'softprobe[langchain]'
```

**TypeScript**

```bash
pnpm add @softprobe/langchain @softprobe/tracing @langchain/core
```

### 2. 凭证

```bash
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer-staging.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
export OTEL_SERVICE_NAME="langchain-agent"
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment.name=staging"
```

| 变量 | 必填 | 含义 |
|------|------|------|
| `INGESTION_KEY` | 是 | Explorer **Settings → Ingestion Keys** 签发的 Workspace Ingestion Key（`spk_...`），作为标准 OTLP `Authorization` bearer 值 |
| `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` | 否 | 完整 traces URL，按原样使用；省略时 SDK 使用 production endpoint。通用 `OTEL_EXPORTER_OTLP_ENDPOINT` 会追加 `/v1/traces` |
| `OTEL_EXPORTER_OTLP_TRACES_HEADERS` | 是 | 标准 OTLP headers；`Authorization` 使用 Ingestion Key |
| `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` | 否 | Python 使用 `http/protobuf`。Node.js 的 Softprobe exporter 使用 `http/json`，也接受 `http/protobuf` 作为兼容值。 |
| `OTEL_SERVICE_NAME` | 否 | 当前 Agent 服务的 OpenTelemetry `service.name`，用于在 **Graph** 与 **Span Detail** 中区分多层服务 |
| `SOFTPROBE_AGENT_NAME` | 否 | 可选，写入 span 的 `agent.name` 属性，让 Explorer 自动发现该 AI Agent |
| `OTEL_RESOURCE_ATTRIBUTES` | 否 | OpenTelemetry resource attributes，例如 `deployment.environment.name=staging` |
| `SOFTPROBE_BASE_URL` | 否 | 仅为显式 score API 请求选择 API base；不控制 trace 导出 |
| `SOFTPROBE_LANGCHAIN` | 否 | 设为 `0` 或 `false` 可关闭自动埋点 |
| `SOFTPROBE_SESSION_ID` | 否 | 仅当本次运行没有 thread、session 或 chat ID 时的回退值 |
| `SOFTPROBE_USER_ID` | 否 | 仅当本次运行没有 user ID 时的回退值 |

### 3. 在进程启动时启用一次

设置好凭证后，包加载时 Softprobe 会自动完成 LangChain 埋点。请在 Agent 运行前导入：

**Python**

```python
import softprobe.langchain  # 设置了 SOFTPROBE_* 凭证时自动埋点
```

**TypeScript**

```ts
import "@softprobe/langchain"; // 设置了 SOFTPROBE_* 凭证时自动埋点
```

也可以显式调用 `instrument()`：

```python
from softprobe.langchain import instrument
instrument()
```

```ts
import { instrument } from "@softprobe/langchain";
instrument();
```

继续传入现有的 `configurable.thread_id` 与 `user_id`。Softprobe 会从 LangChain metadata 读取这些字段，无需改动 `callbacks`：

```python
agent.invoke(inputs, config={"configurable": {"thread_id": chat_id, "user_id": user_id}})
```

如需关闭自动埋点，设置 `SOFTPROBE_LANGCHAIN=0` 或调用 `uninstrument()`。

已发布的 TypeScript LangGraph Travel OTA 版本使用 `@softprobe/langchain@0.2.12` 分别验证了导入即启用和显式调用 `instrument()` 两种启动方式。如需显式启用，在导入包之前设置 `SOFTPROBE_LANGCHAIN=0`，并在 Agent 启动时调用 `instrument()`。已存储的数据包含模型输入和输出、token 用量、工具参数和结果、支付与出票。[已验证的启动会话](https://github.com/softprobe/dev/issues/516#issuecomment-7660397183)

## 手动追加 CallbackHandler

若你按调用粒度管理 callbacks，请在导入 `CallbackHandler` 前关闭自动埋点。同时启用两种方式会重复采集模型调用和工具调用。

```bash
export SOFTPROBE_LANGCHAIN=0
```

将 `CallbackHandler` 追加到需要采集的调用的 callbacks 列表中。

```python
from softprobe.langchain import CallbackHandler

handler = CallbackHandler()
agent.invoke(
    inputs,
    config={
        "callbacks": [*existing_callbacks, handler],
        "configurable": {"thread_id": chat_id, "user_id": user_id},
    },
)
handler.flush()
```

## 兼容现有 OpenTelemetry LangChain 埋点

Blackbox 原生接收 OpenTelemetry GenAI（`gen_ai.*`）、Arize OpenInference（`openinference-instrumentation-langchain` 与 `@arizeai/openinference-instrumentation-langchain`）以及 Traceloop OpenLLMetry（`opentelemetry-instrumentation-langchain`）生成的 span。如果服务已启用上述任一 OpenTelemetry 埋点，无需额外注册第二个 callback handler，只需将标准 OTLP HTTP 追踪导出至 `https://explorer.softprobe.ai/api/thelake/v1/traces`，携带 `Authorization=Bearer spk_...` 并设置独立的 `OTEL_SERVICE_NAME`。请在 span 上传递 `gen_ai.conversation.id` 或 `session.id`，以便将多轮对话归入同一 Session。

### 在 TypeScript LangGraph 中使用 OpenInference {#run-typescript-langgraph-with-openinference}

构建 [Travel OTA TypeScript LangGraph 版本](https://github.com/softprobe/demo-ota/tree/949f80736030e6e3f65ea6699dff0dea1f789a37#typescript-langgraph)，运行浏览器、LangGraph AI Agent 和现有 Java REST 服务。验证使用 Node.js 22.24.0、LangGraph 1.8.0、LangChain Core 1.5.4 和 OpenInference 4.2.6。

在 Agent 环境中安装 `@arizeai/openinference-instrumentation-langchain@4.2.6`。启动时注册带有 OTLP HTTP/protobuf trace exporter 的 Node tracer provider，并配置 [Blackbox 地址和写入密钥](/zh/blackbox/configuration#send-telemetry)。对 Agent 导入的同一个 LangChain callback manager 模块启用埋点。

```ts
import * as CallbackManagerModule from "@langchain/core/callbacks/manager";
import { LangChainInstrumentation } from "@arizeai/openinference-instrumentation-langchain";

new LangChainInstrumentation({ tracerProvider: provider })
  .manuallyInstrument(CallbackManagerModule);
```

调用 Graph 时通过 `configurable.thread_id` 和 `metadata.session_id` 传入会话 ID。Travel OTA 的预加载脚本在发送查询请求时激活原生搜索工具 Span，在 Agent 中采集获准记录的审核和支付数据，并由 OBI 记录 Java 业务 Span。Anthropic 示例设置 `LANGCHAIN_CALLBACKS_BACKGROUND=false` 和 `ANTHROPIC_OPEN_TELEMETRY=false`，确保工具 Span 在请求发出前可用，并让 OpenInference 为每次模型调用生成一个 Span。[可运行的采集示例](https://github.com/softprobe/blackbox/tree/7100ddb6fe8cca474356cbb44738e18015c474a2/examples/ingestion/langgraph-js)

在已存储的 Session 中检查模型消息和 token 用量、工具输入和输出、搜索工具到 HTTP 客户端再到 Java 服务的父子关系、浏览器中的审核与支付，以及独立的出票事件。如果 Anthropic 返回可见的思考内容，预加载脚本会将推理 Span 关联到原生模型 Span。[已存储的会话和验证记录](https://github.com/softprobe/dev/issues/572#issuecomment-7659884444)

### 将 Python OpenInference 工具与 HTTP 调用关联 {#link-a-python-openinference-tool-to-its-http-calls}

demo-ota v3.0.0 Python LangGraph 流程使用 `openinference-instrumentation-langchain==0.1.87` 和 OpenTelemetry HTTP exporter `1.46.1` 验证了 `http/protobuf`。使用同一个 tracer provider，通过 `LangChainInstrumentor` 和 `HTTPXClientInstrumentor` 分别为 LangChain 和 HTTPX 添加埋点。如果已安装 Softprobe 自动埋点，将 `SOFTPROBE_LANGCHAIN` 设为 `0`。在 LangChain 调用的 `metadata["session_id"]` 中传入对话 ID。[Arize Python 埋点](https://pypi.org/project/openinference-instrumentation-langchain/0.1.87/)

工具向 REST 服务发送请求前，将现有的 OpenInference 工具 span 设置为当前 span。

```python
from contextlib import nullcontext

from openinference.instrumentation.langchain import get_current_span
from opentelemetry.trace import use_span

async def request_ota(client, url, payload):
    tool_span = get_current_span()
    context = use_span(tool_span, end_on_exit=False) if tool_span else nullcontext()
    with context:
        return await client.post(url, json=payload)
```

在同一会话中，确认 HTTPX 客户端 span 是原始工具 span 的子 span，Java REST span 是对应 HTTPX span 的子 span。需要结算流程的请求体和响应体时，请在 Agent 服务和 REST 服务上启用 HTTP 请求体和响应体采集。[已验证的 LangGraph 流程和 span ID](https://github.com/softprobe/dev/issues/516#issuecomment-7658538695) · [Java Collector 配置](https://github.com/softprobe/blackbox/tree/fb389e7a2e2a76abb5a8f192933c33b695dc639a/examples/ingestion/java-http2)

### 通过标准 OTLP 使用 Python OpenLLMetry {#run-python-openllmetry}

在 demo-ota v3.0.0 的 Python LangGraph Agent 环境中安装固定版本的 Traceloop 埋点。使用 [Blackbox OTLP 设置](/zh/blackbox/configuration#send-telemetry)，并在 Agent 导入 LangChain 前配置 OpenTelemetry tracer provider。

```bash
pip install opentelemetry-instrumentation-langchain==0.64.0 \
  opentelemetry-instrumentation-httpx==0.67b1 \
  opentelemetry-sdk==1.46.1 opentelemetry-exporter-otlp-proto-http==1.46.1
export SOFTPROBE_LANGCHAIN=0
export OTEL_SERVICE_NAME=travel-agent
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL=http/protobuf
```

在 Agent 启动时将埋点接入同一个 provider。通过 `configurable.thread_id` 将对话 ID 传给 LangGraph，并保留浏览器、Agent 和 REST span 的[会话关联](/zh/blackbox/instrumentation/session-attributes)。

```python
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor
from opentelemetry.instrumentation.langchain import LangchainInstrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

provider = TracerProvider()
provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter()))
trace.set_tracer_provider(provider)
LangchainInstrumentor(use_attributes=True).instrument(tracer_provider=provider)
HTTPXClientInstrumentor().instrument(tracer_provider=provider)
```

使用 Java 后端的流程记录了模型消息、token 用量、工具参数和结果，以及完整的搜索调用父子关系。同一 LangGraph Agent 开启经过批准的结算载荷采集，并接入 [C++ REST SDK 示例](https://github.com/softprobe/blackbox/tree/e51ee56/examples/ingestion/rest-sdk)后，通过了完整的会话存储检查。该流程还保存了独立的出票请求和结果。[Traceloop 独立埋点](https://traceloop.com/docs/openllmetry/tracing/without-sdk) · [已存储的演示会话证据](https://github.com/softprobe/dev/issues/516#issuecomment-7659258408)

## 验证

1. 运行一轮会调用工具的 Agent 对话。
2. 在 Explorer 打开 **Sessions** 查看记录，或在编码 Agent 中调用 Blackbox MCP `search_sessions`。

Session 通过标准 OTLP `Authorization` 请求头中的 Workspace Ingestion Key 归入工作区，按应用的 thread、session 或 chat ID 归组 Steps，并根据 `service.name` 与可选的 `agent.name` 自动归类服务与 Agent。

## 追踪内容

| 类型 | 作用 |
|------|------|
| **Agent 与 chain** | 编排与 LangGraph 工作流根节点 |
| **Generation** | 包含消息、模型名称、结束原因与 token 计数的模型调用 |
| **Tool** | 包含参数与结果的工具调用 |
| **Retriever** | 文档检索步骤（若存在） |

Generation span 会自动采集 `ChatOpenAI`（含流式输出）、`ChatAnthropic` 与 `ChatVertexAI` 的 `input_tokens`、`output_tokens` 与 `total_tokens`。Softprobe 同时支持从 `AIMessage.usage_metadata` 与 `LLMResult.llm_output` 提取 token 用量且不会重复计数；当推理模型因包含推理 token 而使 `total_tokens` 大于 `input_tokens + output_tokens` 时，会原样保留上报的 `total_tokens`。

## 排障

| 现象 | 检查项 |
|------|--------|
| 没有 Session | 确认凭证位于同一进程，在 Agent 运行前已导入 Softprobe 或调用 `instrument()`，且 `SOFTPROBE_LANGCHAIN` 不为 `0` |
| 鉴权错误 | 确认标准 OTLP `Authorization` header 中的 Workspace Ingestion Key 与 Explorer **Settings → Ingestion Keys** 一致 |
| 只有 generation | 运行一轮至少调用一次工具的对话 |
| Session 被拆分 | 跨轮次复用同一个应用 thread 或 chat ID |

已发布软件包包括 Python 版的 [`softprobe`](https://pypi.org/project/softprobe/) 与 TypeScript 版的 [`@softprobe/langchain`](https://www.npmjs.com/package/@softprobe/langchain)。

## JavaScript 与 TypeScript API {#javascript-api}

- `instrument(params?: CallbackHandlerParams): CallbackHandler` 注册 LangChain 配置钩子，采集当前异步上下文中的运行。
- `uninstrument(): void` 移除当前钩子的处理器。
- `isInstrumented(): boolean` 和 `getHandler(): CallbackHandler | null` 用于检查埋点状态及获取处理器。
- `autoInstrumentFromEnv(params?, env?): CallbackHandler | null` 从环境变量读取配置并启用埋点。
- `CallbackHandler` 继承 `@langchain/core/callbacks/base` 的 `BaseCallbackHandler`，可传入 `softprobeClient`、`sessionId`、`userId`、`tags`、`metadata`、`version` 和 `parentSpanContext`。用 `handler.flush()` 发出尚未发送的 span，用 `handler.lastTraceId` 获取最近一次 trace 的 ID。

[Node.js 环境变量](/zh/blackbox/reference/nodejs-environment)
