---
title: "@softprobe/vercel-ai-sdk"
---

# `@softprobe/vercel-ai-sdk`

Integrates Vercel AI SDK `generateText`, `streamText`, and tool calls with Softprobe and propagates W3C `traceparent` and session IDs across Node.js HTTP requests.

```bash
npm install @softprobe/vercel-ai-sdk @softprobe/tracing
```

## `initVercelAiTelemetry(options?)` {#initvercelaitelemetry-options}

Creates a `SoftprobeVercelAiSdkIntegration`, installs incoming/outgoing HTTP context propagation, and registers the integration with the `ai` package (`registerTelemetry`).

```ts
import { initVercelAiTelemetry } from "@softprobe/vercel-ai-sdk";

const telemetry = initVercelAiTelemetry({
  ingestionKey: "spk_REPLACE_WITH_INGESTION_KEY",
  serviceName: "travel-agent",
});
```

### `SoftprobeVercelAiSdkIntegrationOptions`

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

### Other exports

- `SoftprobeVercelAiSdkIntegration`: Class with `forceFlush()`, `shutdown()`, `executeTool()`, `executeLanguageModelCall()`, and AI SDK lifecycle hooks (`onStart`, `onStepStart`, `onLanguageModelCallStart`, `onLanguageModelCallEnd`, `onToolExecutionStart`, `onToolExecutionEnd`, `onEnd`, `onAbort`, `onError`).
- `SoftprobeVercelAiSpanProcessor`: OpenTelemetry `SpanProcessor` that normalizes Vercel AI spans (`ai.*`) into Softprobe `agent`, `generation`, `tool`, `embedding`, and `retriever` observations.
- `installIncomingHttpContextPropagation(options?)`: Patches Node `http`, `https`, and `fetch` to extract incoming `traceparent`, `baggage`, and session headers (`x-softprobe-session-id`, `x-session-id`, `x-conversation-id`, `x-thread-id`, `x-chat-id`) and forward `traceparent` on outgoing downstream calls (skipping OTLP collector URLs).
- `createSoftprobeObservationAttributes(params)`: Builds Softprobe observation attributes for custom AI SDK telemetry delegates.

[Node.js environment variables](/en/blackbox/reference/softprobe-js#environment-variables)
