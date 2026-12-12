---
title: Vercel AI
---

# Vercel AI

Instrument Node.js applications built with the [Vercel AI SDK](https://sdk.vercel.ai/) using [`@softprobe/vercel-ai-sdk`](#api-reference).

Blackbox captures `agent`, `generation`, and `tool` spans from `generateText` and `streamText`, links them to incoming browser requests via W3C `traceparent`, and forwards `traceparent` on downstream `fetch`, `http`, and `https` calls.

## 1. Install

```bash
npm install @softprobe/vercel-ai-sdk @softprobe/tracing
```

## 2. Configure credentials

Set your Workspace Ingestion Key (`spk_...`) and OpenTelemetry service name in the server environment, or pass options directly to [`initVercelAiTelemetry`](#initvercelaitelemetry-options).

```bash
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/json"
export OTEL_SERVICE_NAME="my-vercel-ai-agent"
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment.name=production"
```

For staging, set `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` to `https://explorer-staging.softprobe.ai/api/thelake/v1/traces`.

## 3. Initialize at startup

Call `initVercelAiTelemetry()` once before your server starts handling requests or importing AI routes:

```ts
import { initVercelAiTelemetry } from "@softprobe/vercel-ai-sdk";

const telemetry = initVercelAiTelemetry({
  serviceName: "my-vercel-ai-agent",
});
```

On AI SDK 7, enable telemetry for `generateText` or `streamText` and include the session ID in the runtime context. A browser request can also carry `x-session-id` or `x-softprobe-session-id`.

```ts
import { generateText } from "ai";

const result = await generateText({
  model,
  prompt: "Find flights from LHR to CDG.",
  runtimeContext: { sessionId: chatSessionId },
  telemetry: {
    isEnabled: true,
    recordInputs: true,
    recordOutputs: true,
    includeRuntimeContext: { sessionId: true },
    metadata: {
      sessionId: chatSessionId,
      userId: currentUserId,
    },
  },
});
```

For AI SDK 6, use `experimental_telemetry` with `tracer: telemetry.tracer` and the same `metadata.sessionId`. The AI SDK 7 `telemetry` option uses the integration registered during startup.

In short-lived scripts or serverless handlers, flush before exiting:

```ts
await telemetry.forceFlush();
```

## Session and trace correlation

- **Browser to Node.js.** When `@softprobe/web-record` instruments the browser, it injects `traceparent` on API calls. `initVercelAiTelemetry()` extracts `traceparent` and session IDs from `/sessions/:id` paths, `x-session-id` / `x-softprobe-session-id` headers, or baggage, and forwards `traceparent` to downstream services.
- **Standalone calls.** When no incoming session ID or metadata `sessionId` is present, Blackbox starts a trace and leaves `gen_ai.conversation.id` and `session.id` unset instead of inventing a session ID from `trace_id`.

### Verify reasoning and tool ancestry in Travel OTA {#verify-reasoning-and-tool-ancestry}

With the Vercel candidate below, Explorer shows `vercel-ai.generation.reasoning` below the generation when the provider returns a visible reasoning part and output recording is enabled. The child carries the visible text in `sp.output`. The `travel_search` tool also parents the linked Java flight search. A provider that omits visible reasoning produces no reasoning child.

The published Travel OTA Vercel image uses AI SDK 7.1.5 and `@ai-sdk/otel` 1.0.196. Build the two matching Softprobe workspaces at the following candidate revision and mount their built output over the bundled SDKs. Use your scoped ingestion key and the demo agent’s Gemini key.

```sh
git clone https://github.com/softprobe/softprobe-js.git
cd softprobe-js
git checkout --detach a1dc27930a9eb77c157b7a6a382dfceed435e419
npm ci
npm run build -w @softprobe/tracing -w @softprobe/vercel-ai-sdk

docker run --rm --privileged -p 127.0.0.1:8080:8080 \
  -e INGESTION_KEY -e GOOGLE_GENERATIVE_AI_API_KEY \
  --mount "type=bind,src=$PWD/packages/tracing/dist,dst=/opt/agent/node_modules/@softprobe/tracing/dist,readonly" \
  --mount "type=bind,src=$PWD/packages/vercel-ai-sdk/dist,dst=/opt/agent/node_modules/@softprobe/vercel-ai-sdk/dist,readonly" \
  docker.io/softprobe/demo-ota:v3.0.0-rc.1-vercel-ai-blackbox
```

Run the [complete booking journey](/en/blackbox/end-to-end-session-tracing#run-the-demo-in-one-docker-command). In Explorer, verify that the browser, agent, search tool, model and Java REST spans share the correct trace and session. Inspect the approved model output, tool input and result, and payment authorization and issuance. [Stored session evidence](https://github.com/softprobe/dev/issues/580) · [Tool parent evidence](https://github.com/softprobe/dev/issues/587)

## API reference {#api-reference}

### `initVercelAiTelemetry(options?)` {#initvercelaitelemetry-options}

Creates a `SoftprobeVercelAiSdkIntegration`, installs incoming/outgoing HTTP context propagation, and registers the integration with the `ai` package (`registerTelemetry`).

```ts
import { initVercelAiTelemetry } from "@softprobe/vercel-ai-sdk";

const telemetry = initVercelAiTelemetry({
  ingestionKey: "spk_REPLACE_WITH_INGESTION_KEY",
  serviceName: "travel-agent",
});
```

#### `SoftprobeVercelAiSdkIntegrationOptions`

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `ingestionKey` | `string` | `INGESTION_KEY` or OTLP header | Workspace Ingestion Key (`spk_...`) |
| `serviceName` | `string` | `OTEL_SERVICE_NAME` or `"softprobe-app"` | OpenTelemetry `service.name` for the AI server |
| `agentName` | `string` | `SOFTPROBE_AGENT_NAME` | Optional OpenTelemetry `agent.name` attribute for Explorer agent discovery |
| `otlp` | `OtlpExportOptions` | Env OTLP vars or production URL | Trace exporter endpoint, protocol, and headers |
| `resourceAttributes` | `ResourceAttributes` | Env `OTEL_RESOURCE_ATTRIBUTES` | Additional OpenTelemetry resource attributes |
| `environment` | `string` | `SOFTPROBE_ENVIRONMENT` | Sets `deployment.environment.name` |
| `baseUrl` | `string` | `SOFTPROBE_BASE_URL` | Optional score API base URL |
| `tracer` | `Tracer` | Created from `SoftprobeClient` | Bring-your-own OpenTelemetry `Tracer` |
| `useSimpleProcessor` | `boolean` | `false` | Flush spans synchronously when each span ends |

#### Other exports

- `SoftprobeVercelAiSdkIntegration`: Class with `forceFlush()`, `shutdown()`, `executeTool()`, `executeLanguageModelCall()`, and AI SDK lifecycle hooks (`onStart`, `onStepStart`, `onLanguageModelCallStart`, `onLanguageModelCallEnd`, `onToolExecutionStart`, `onToolExecutionEnd`, `onEnd`, `onAbort`, `onError`).
- `SoftprobeVercelAiSpanProcessor`: OpenTelemetry `SpanProcessor` that normalizes Vercel AI spans (`ai.*`) into Softprobe `agent`, `generation`, `tool`, `embedding`, and `retriever` observations.
- `installIncomingHttpContextPropagation(options?)`: Patches Node `http`, `https`, and `fetch` to extract incoming `traceparent`, `baggage`, and session headers (`x-softprobe-session-id`, `x-session-id`, `x-conversation-id`, `x-thread-id`, `x-chat-id`) and forward `traceparent` on outgoing downstream calls (skipping OTLP collector URLs).
- `createSoftprobeObservationAttributes(params)`: Builds Softprobe observation attributes for custom AI SDK telemetry delegates.

[Node.js environment variables](/en/blackbox/reference/nodejs-environment)

## Related guides

- [`@softprobe/tracing` API reference](/en/blackbox/reference/tracing)
- [End-to-end session tracing with payloads](/en/blackbox/end-to-end-session-tracing) for a full-stack walkthrough with `@softprobe/web-record` and OBI
