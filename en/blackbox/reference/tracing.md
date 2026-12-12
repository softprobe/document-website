---
title: "@softprobe/tracing"
---

# `@softprobe/tracing`

Use `@softprobe/tracing` in Node.js services and agents to record custom operations, model generations, tool calls, and scores. Install it in your server application.

```bash
npm install @softprobe/tracing
```

## `SoftprobeClient`

`SoftprobeClient` configures an OpenTelemetry `NodeTracerProvider`, exports OTLP HTTP/JSON spans with automatic retries, and sends scores to the Softprobe API.

### `SoftprobeClient.fromEnv(overrides?)`

Builds a client from standard OpenTelemetry and Softprobe environment variables, merged with optional `overrides` (`Partial<SoftprobeClientOptions>`). Throws `MissingSoftprobeCredentialsError` if no Ingestion Key is found in `overrides.ingestionKey`, `INGESTION_KEY`, `OTEL_EXPORTER_OTLP_TRACES_HEADERS`, or `OTEL_EXPORTER_OTLP_HEADERS`.

```ts
import { SoftprobeClient } from "@softprobe/tracing";

const client = SoftprobeClient.fromEnv({ serviceName: "my-agent" });
```

### `new SoftprobeClient(options)`

Creates a client from an explicit `SoftprobeClientOptions` object.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `ingestionKey` | `string` | Required | Workspace Ingestion Key (`spk_...`) |
| `baseUrl` | `string` | `https://explorer.softprobe.ai/api/thelake` | Score API base URL. Does not change the OTLP trace endpoint. |
| `otlp` | `OtlpExportOptions` | `{}` | `{ endpoint?, tracesEndpoint?, protocol?, headers? }` |
| `otlpEndpoint` | `string` | Production traces URL | Legacy alias for `otlp.tracesEndpoint` |
| `resourceAttributes` | `Record<string, ResourceAttributeValue>` | `{}` | Additional OpenTelemetry resource attributes |
| `serviceName` | `string` | `"softprobe-app"` | Sets OpenTelemetry `service.name` |
| `agentName` | `string` | `undefined` | Optional OpenTelemetry `agent.name` attribute for Explorer agent discovery |
| `serviceVersion` | `string` | `undefined` | Sets OpenTelemetry `service.version` |
| `environment` | `string` | `undefined` | Sets `deployment.environment.name` |
| `release` | `string` | `undefined` | Default release tag on observations |
| `sessionId` | `string` | `undefined` | Default `gen_ai.conversation.id` and `session.id` |
| `userId` | `string` | `undefined` | Default `user.id` |
| `tags` | `string[]` | `undefined` | Default tags on observations |
| `redactKeys` | `string[]` | `defaultRedactKeys()` | Keys replaced with `[REDACTED]` in captured payloads |
| `timeoutMs` | `number` | `10000` | HTTP timeout in milliseconds |
| `headers` | `Record<string, string>` | `{}` | Additional headers merged into OTLP and score requests |
| `useSimpleProcessor` | `boolean` | `false` | Use `SimpleSpanProcessor` instead of `BatchSpanProcessor` |
| `retryExport` | `boolean` | `true` | Wrap the OTLP exporter in `RetryingSpanExporter` |

`OtlpExportOptions`:

| Field | Type | Description |
|-------|------|-------------|
| `tracesEndpoint` | `string` | Full OTLP HTTP traces URL, used as written |
| `endpoint` | `string` | Generic OTLP base URL. The SDK appends `/v1/traces`. |
| `protocol` | `"http/json"` | The exporter accepts `http/protobuf` as a compatibility value and sends HTTP/JSON. |
| `headers` | `Record<string, string>` | Additional OTLP request headers (not sent to the score API) |

### Observation and generation methods

- `startObservation(options: StartObservationOptions): Observation`
- `startGeneration(options: StartGenerationOptions): Generation`
- `startAgent(options)` (sets `asType: "agent"`)
- `startTool(options: StartToolOptions)` (sets `asType: "tool"` and tool attributes such as `toolName`, `toolCallId`, `kind`, `status`, `index`, `mcpServer`, `mcpTool`)
- `startChain(options)`, `startRetriever(options)`, `startEvaluator(options)`, `startEmbedding(options)`, `startGuardrail(options)`, `startEvent(options)`
- `withObservation(options, fn)` and `withGeneration(options, fn)` run `fn` inside the active span context, record any thrown error, and end the span automatically.

`StartObservationOptions` supports `name`, `asType` (`"span" | "event" | "generation" | "agent" | "tool" | "chain" | "retriever" | "evaluator" | "embedding" | "guardrail"`), `attributes`, `input`, `output`, `sessionId`, `userId`, `release`, `tags`, `metadata`, `version`, `traceName`, `parent`, `parentSpanContext` (`{ traceId, spanId }`), `root` (detach from ambient OpenTelemetry context), and `startTime`.

`StartGenerationOptions` adds `model`, `modelParameters` (`{ temperature?, maxTokens? }`), `provider`, `operationName`, `usage` (`{ inputTokens?, outputTokens?, totalTokens? }`), `cost` (`{ input?, output?, total? }`), `completionStartTime`, `prompt`, `promptEvent`, `completionEvent`, and `inferenceDetails`.

### Context, scores, and lifecycle

- `withAttributes(attributes, fn)` propagates `sessionId`, `userId`, `tags`, `metadata`, `version`, `release`, and `traceName` across async calls via `AsyncLocalStorage`.
- `createScore(options: CreateScoreOptions): Promise<void>` sends a score (`scoreId`, `name`, `dataType`, `source`, `traceId?`, `spanId?`, `sessionId?`, `numericValue?`, `stringValue?`, `booleanValue?`, `comment?`, `configId?`, `authorId?`, `metadata?`) to `baseUrl`.
- `forceFlush(): Promise<void>` (alias `flush()`) flushes pending spans.
- `shutdown(): Promise<void>` flushes and closes the `NodeTracerProvider`.

## `Observation` and `Generation`

- Properties: `spanId`, `traceId`, `otelSpan`.
- `update(options)` updates `attributes`, `input`, `output`, `statusMessage`, or `endTime`. `Generation.update` also accepts `model`, `responseModel`, `modelParameters`, `provider`, `usage`, `cost`, `completionStartTime`, `responseId`, `finishReasons`, `prompt`, `promptEvent`, `completionEvent`, and `inferenceDetails`.
- `setAttributes(attributes)`, `addEvent(name, attributes?)`, `addContentEvent(name, content)`, `recordException(error)`, and `end(options?)`.

## `observeOpenAI(client, config)`

Wraps an OpenAI JS client instance (`client.chat.completions.create`) to emit `generation` spans automatically.

```ts
import OpenAI from "openai";
import { SoftprobeClient, observeOpenAI } from "@softprobe/tracing";

const sp = SoftprobeClient.fromEnv({ serviceName: "travel-agent" });
const openai = observeOpenAI(new OpenAI(), {
  softprobeClient: sp,
  sessionId: "travel-session-42",
});
```

For the Gemini-compatible endpoint, pass `GEMINI_OPENAI_BASE_URL` from `@softprobe/tracing` as the OpenAI client's `baseURL` and use the Gemini API key. Wrap the client the same way and pass the application's existing travel session ID.

On the TypeScript LangGraph Travel OTA profile, `observeOpenAI()` captured the existing model calls and `startObservation()` recorded the agent's custom approval step. OpenAI-compatible and Gemini-compatible test endpoints passed the full journey with the C++ REST service, including payment and ticket issuance. [Committed sessions and exact versions](https://github.com/softprobe/dev/issues/516#issuecomment-7660405639)

`ObserveOpenAIConfig`: `softprobeClient` (required), `generationName`, `sessionId`, `userId`, `tags`, `release`. Individual `create()` calls can also pass `name`, `sessionId`, `userId`, `metadata`, `tags`, and `release`.

## Utility exports

- `withAttributes(attributes, fn)` and `getPropagatedAttributes()`
- `defaultRedactKeys()` and `redactValue(value, redactKeys, placeholder?)`
- `normalizeToolDefinitions(tools)`, `normalizeToolCalls(toolCalls)`, `recordToolDefinitions(obs, tools)`, `recordToolCalls(obs, toolCalls)`, `toolResultEventPayload(...)`, `accumulateToolCallDeltas(...)`, `finalizeToolCallDeltas(...)`
- `resolveSoftprobeConfigFromEnv(env?)`, `resolveSoftprobeConfigFromObject(obj)`, `deriveOtlpEndpoint(base)`

[Node.js environment variables](/en/blackbox/reference/nodejs-environment)
