---
title: LangChain
---

# LangChain install

Install Softprobe Blackbox for [LangChain](https://www.langchain.com/) and [LangGraph](https://langchain-ai.github.io/langgraph/). Start with the setup prompt from Explorer in [Quick start](/en/blackbox/getting-started) when connecting a new repository.

Softprobe adopts your application's conversation and user IDs such as LangGraph `thread_id`, chat ID, and `user_id`, without inventing replacement session UUIDs. Softprobe is additive and keeps your existing callbacks intact.

## Recommended setup

### 1. Install

**Python**

```bash
pip install 'softprobe[langchain]'
```

**TypeScript**

```bash
pnpm add @softprobe/langchain @softprobe/tracing @langchain/core
```

### 2. Credentials

```bash
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer-staging.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
export OTEL_SERVICE_NAME="langchain-agent"
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment.name=staging"
```

| Variable | Required | Meaning |
|----------|----------|---------|
| `INGESTION_KEY` | Yes | Workspace Ingestion Key (`spk_...`) from Explorer **Settings → Ingestion Keys**, sent in the standard OTLP `Authorization` header |
| `SOFTPROBE_BASE_URL` | No | Optional API base for explicit score writes. It does not select the trace destination. |
| `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` | No | Full traces URL, used as written. If omitted, Softprobe uses its production endpoint. A generic `OTEL_EXPORTER_OTLP_ENDPOINT` base instead gets `/v1/traces` appended. |
| `OTEL_EXPORTER_OTLP_TRACES_HEADERS` | Yes | Standard OTLP headers; trace-specific headers override `OTEL_EXPORTER_OTLP_HEADERS`. |
| `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` | No | Python uses `http/protobuf`. The Node.js Softprobe exporter uses `http/json` and accepts `http/protobuf` as a compatibility value. |
| `OTEL_SERVICE_NAME` | No | OpenTelemetry `service.name` for this agent service so multi-tier traces stay distinct in **Graph** and **Span Detail** |
| `SOFTPROBE_AGENT_NAME` | No | Optional `agent.name` attribute stamped onto spans so Explorer discovers this AI agent automatically |
| `OTEL_RESOURCE_ATTRIBUTES` | No | Additional resource attributes, such as `deployment.environment.name=staging` |
| `SOFTPROBE_LANGCHAIN` | No | Set to `0` or `false` to disable auto-instrumentation |
| `SOFTPROBE_SESSION_ID` | No | Fallback only when the run has no thread, session, or chat ID |
| `SOFTPROBE_USER_ID` | No | Fallback only when the run has no user ID |

### 3. Enable once at process start

With credentials set, Softprobe instruments LangChain when the package loads. Import it before your agent runs:

**Python**

```python
import softprobe.langchain  # auto-instruments when OTLP authorization is set
```

**TypeScript**

```ts
import "@softprobe/langchain"; // auto-instruments when OTLP authorization is set
```

You can also call `instrument()` explicitly:

```python
from softprobe.langchain_instrument import instrument
instrument()
```

```ts
import { instrument } from "@softprobe/langchain";
instrument();
```

Keep passing your existing `configurable.thread_id` and `user_id` values. Softprobe reads them from LangChain metadata with no `callbacks` changes:

```python
agent.invoke(inputs, config={"configurable": {"thread_id": chat_id, "user_id": user_id}})
```

To disable auto-instrumentation, set `SOFTPROBE_LANGCHAIN=0` or call `uninstrument()`.

The published TypeScript LangGraph Travel OTA profile passed separate startup tests with `@softprobe/langchain@0.2.12` using the import and explicit `instrument()` paths. For the explicit startup path, set `SOFTPROBE_LANGCHAIN=0` before loading the package and call `instrument()` during agent startup. The committed checks matched model input and output, token counts, tool arguments and results, payment and issuance. [Verified startup sessions](https://github.com/softprobe/dev/issues/516#issuecomment-7660397183)

## Append a callback handler manually

If you manage callbacks per call, disable automatic instrumentation before importing `CallbackHandler`. Installing both handlers can capture the same model and tool calls twice.

```bash
export SOFTPROBE_LANGCHAIN=0
```

Append `CallbackHandler` to the callbacks for the invocations you want to trace.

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

## Existing OpenTelemetry LangChain instrumentations

Blackbox natively ingests OpenTelemetry GenAI (`gen_ai.*`), Arize OpenInference (`openinference-instrumentation-langchain` and `@arizeai/openinference-instrumentation-langchain`), and Traceloop OpenLLMetry (`opentelemetry-instrumentation-langchain`) spans. If your service already uses one of these OpenTelemetry instrumentations, export OTLP HTTP traces with the standard `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT`, `OTEL_EXPORTER_OTLP_TRACES_HEADERS`, and `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` settings instead of adding a second callback handler. Include `gen_ai.conversation.id` or `session.id` on spans so turns group into Sessions.

### Run TypeScript LangGraph with OpenInference {#run-typescript-langgraph-with-openinference}

Build the [Travel OTA TypeScript LangGraph profile](https://github.com/softprobe/demo-ota/tree/949f80736030e6e3f65ea6699dff0dea1f789a37#typescript-langgraph). Run the browser, the LangGraph AI agent and the existing Java REST service. The verified agent uses Node.js 22.24.0, LangGraph 1.8.0, LangChain Core 1.5.4 and OpenInference 4.2.6.

Install `@arizeai/openinference-instrumentation-langchain@4.2.6` alongside the agent. In its startup configuration, register a Node tracer provider with an OTLP HTTP/protobuf trace exporter and use the [Blackbox endpoint and ingestion key](/en/blackbox/configuration#send-telemetry). Instrument the same LangChain callback manager module the agent imports.

```ts
import * as CallbackManagerModule from "@langchain/core/callbacks/manager";
import { LangChainInstrumentation } from "@arizeai/openinference-instrumentation-langchain";

new LangChainInstrumentation({ tracerProvider: provider })
  .manuallyInstrument(CallbackManagerModule);
```

Pass the conversation ID in `configurable.thread_id` and `metadata.session_id` when invoking the graph. The Travel OTA preload makes the native search tool span current for its outgoing request. It captures approved review and payment payloads in the agent, while OBI records the Java business spans. The Anthropic run uses `LANGCHAIN_CALLBACKS_BACKGROUND=false` and `ANTHROPIC_OPEN_TELEMETRY=false` so the tool span is available before the request and OpenInference supplies one model span per call. [Runnable capture example](https://github.com/softprobe/blackbox/tree/7100ddb6fe8cca474356cbb44738e18015c474a2/examples/ingestion/langgraph-js)

In the stored session, check the model messages and token counts, tool arguments and results, the search tool-to-HTTP-to-Java parent chain, browser review and payment, and the separate ticket issuance event. The preload links reasoning spans to the native generation when an Anthropic response supplies visible thinking blocks. [Committed session and evidence](https://github.com/softprobe/dev/issues/572#issuecomment-7659884444)

### Link a Python OpenInference tool to its HTTP calls

The demo-ota v3.0.0 Python LangGraph trip was verified with `openinference-instrumentation-langchain==0.1.87` and the OpenTelemetry HTTP exporter `1.46.1` using `http/protobuf`. Instrument LangChain with `LangChainInstrumentor` and HTTPX with `HTTPXClientInstrumentor` using the same tracer provider. Set `SOFTPROBE_LANGCHAIN=0` if the Softprobe auto-instrumentation is installed. Carry your conversation ID in the LangChain call's `metadata["session_id"]`. [Arize Python instrumentation](https://pypi.org/project/openinference-instrumentation-langchain/0.1.87/)

In the tool’s REST client call, make the existing OpenInference observation current before sending the request.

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

Verify that the HTTPX client span is a child of the original tool span and that the Java REST span is a child of that HTTPX span in the same session. Enable HTTP payload capture on the agent and REST services when the checkout requires bodies. [Verified LangGraph trip and span IDs](https://github.com/softprobe/dev/issues/516#issuecomment-7658538695) · [Java Collector setup](https://github.com/softprobe/blackbox/tree/fb389e7a2e2a76abb5a8f192933c33b695dc639a/examples/ingestion/java-http2)

### Run Python OpenLLMetry with standard OTLP {#run-python-openllmetry}

In the demo-ota v3.0.0 Python LangGraph agent's environment, install the pinned Traceloop instrumentation. Use the [Blackbox OTLP settings](/en/blackbox/configuration#send-telemetry) and configure an OpenTelemetry tracer provider before the agent imports LangChain.

```bash
pip install opentelemetry-instrumentation-langchain==0.64.0 \
  opentelemetry-instrumentation-httpx==0.67b1 \
  opentelemetry-sdk==1.46.1 opentelemetry-exporter-otlp-proto-http==1.46.1
export SOFTPROBE_LANGCHAIN=0
export OTEL_SERVICE_NAME=travel-agent
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL=http/protobuf
```

During agent startup, attach the instrumentors to that provider. Give the LangGraph call its conversation ID in `configurable.thread_id` and keep [session correlation](/en/blackbox/instrumentation/session-attributes) on the browser, agent and REST spans.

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

The Java-backed trip stored model messages, token usage, tool arguments and results, and the full search parent chain. The same LangGraph agent passed the complete stored-session check with approved checkout body capture and the [C++ REST SDK example](https://github.com/softprobe/blackbox/tree/e51ee56/examples/ingestion/rest-sdk). That run also stored the separate ticket issuance request and result. [Traceloop standalone instrumentation](https://traceloop.com/docs/openllmetry/tracing/without-sdk) · [Stored demo session evidence](https://github.com/softprobe/dev/issues/516#issuecomment-7659258408)

## Verify

1. Run one agent turn that calls a tool.
2. Open **Sessions** in Explorer (or call `search_sessions` via Blackbox MCP).

Sessions route to the workspace authenticated by your Workspace Ingestion Key (`spk_...`), group Steps by your thread, session, or chat ID, and populate **Services** and **Agents** automatically from `service.name` and optional `agent.name`.

## What is traced

| Kind | Role |
|------|------|
| **Agent and chain** | Orchestration and LangGraph workflow roots |
| **Generation** | Model calls with messages, model name, finish reasons, and token counts |
| **Tool** | Tool invocations with arguments and result |
| **Retriever** | Document retrieval steps when present |

Generation spans capture `input_tokens`, `output_tokens`, and `total_tokens` automatically across `ChatOpenAI` (including streaming runs), `ChatAnthropic`, and `ChatVertexAI`. Softprobe extracts token usage from both `AIMessage.usage_metadata` and `LLMResult.llm_output` without double-counting, and preserves reported `total_tokens` when reasoning tokens raise the total above `input_tokens + output_tokens`.

## Troubleshooting

| Symptom | Check |
|---------|--------|
| No Sessions | Confirm credentials exist in the same process, import Softprobe or call `instrument()` before the agent runs, and verify `SOFTPROBE_LANGCHAIN` is not `0` |
| Auth errors | Confirm the OTLP `Authorization` header contains the Ingestion Key and the traces endpoint targets the intended Explorer environment |
| Only generations | Run a turn that invokes at least one tool |
| Split Sessions | Reuse the same thread or chat ID across turns |

Published packages are [`softprobe`](https://pypi.org/project/softprobe/) for Python and [`@softprobe/langchain`](https://www.npmjs.com/package/@softprobe/langchain) for TypeScript.

## API references

- [Python SDK (`softprobe.langchain` and `softprobe.langchain_instrument`)](/en/blackbox/reference/softprobe-py#langchain-and-langgraph-softprobe-langchain) for `CallbackHandler`, `instrument()`, and `uninstrument()`, and [`SoftprobeClient`](/en/blackbox/reference/softprobe-py#softprobeclient)

## JavaScript and TypeScript API {#javascript-api}

<span id="exports"></span>

- `instrument(params?: CallbackHandlerParams): CallbackHandler`: Registers a LangChain configure hook so all runs in the async context are traced.
- `uninstrument(): void`: Clears the active LangChain hook handler.
- `isInstrumented(): boolean` and `getHandler(): CallbackHandler | null`.
- `autoInstrumentFromEnv(params?, env?): CallbackHandler | null`.
- `CallbackHandler`: Extends `@langchain/core/callbacks/base` `BaseCallbackHandler`.
  - Constructor `CallbackHandlerParams`: `softprobeClient?`, `sessionId?`, `userId?`, `tags?`, `metadata?`, `version?`, `parentSpanContext?`.
  - `handler.flush(): Promise<void>` flushes pending spans.
  - `handler.lastTraceId` exposes the most recent trace ID.

[Node.js environment variables](/en/blackbox/reference/nodejs-environment)
