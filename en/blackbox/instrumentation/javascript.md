---
title: Instrument Node.js
---

# Node.js

Send traces from JavaScript and TypeScript servers to Blackbox over OTLP. Choose the route that fits your application.

| Your application | Start here |
| --- | --- |
| Already sends OpenTelemetry | [Add Blackbox to your existing Collector](/en/blackbox/how-to/send-otlp-with-collector) or [send OTLP directly](/en/blackbox/how-to/send-otlp-directly). |
| Needs standard server and library traces | Use the [OpenTelemetry SDK](#set-up-export) or [automatic instrumentation](#automatic-instrumentation). |
| Needs custom model, agent, or tool observations | Use the [`@softprobe/tracing` server SDK](/en/blackbox/reference/tracing). |
| Uses an AI framework | Follow the [Vercel AI](/en/blackbox/vercel-ai-sdk) or [LangChain and LangGraph](/en/blackbox/langchain) setup. |

For a web frontend, [set up browser recording](/en/blackbox/reference/web-record) to capture DOM replay and browser requests.

## Set up export

For Node.js, install `@opentelemetry/sdk-node` and `@opentelemetry/exporter-trace-otlp-proto`. At startup, call `new NodeSDK({ traceExporter: new OTLPTraceExporter() }).start()` with the protobuf HTTP exporter. Load the initialization before your app imports its server libraries. [Official SDK guide](https://opentelemetry.io/docs/languages/js/exporters/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

If you have no active span yet, wrap the handler with `trace.getTracer("travel-api").startActiveSpan(...)` and end the span when the handler finishes.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```javascript
import { trace } from "@opentelemetry/api";

const span = trace.getActiveSpan();
span?.setAttribute("session.id", sessionId);
// Optional. These are approved, serialized JSON strings.
span?.setAttribute("http.request.body", requestJson);
span?.setAttribute("http.response.body", responseJson);
```

### Trace a browser session with the OpenTelemetry web SDK {#browser-sdk}

Use the web SDK to export the browser's HTTP CLIENT spans over OTLP/HTTP. Give each span your application's opaque session ID and attach only approved request and response fields. Propagate W3C `traceparent` to your REST service so Explorer can show the server span under the corresponding browser request.

Send exports to a Collector or credential proxy that allows your frontend origin. Keep the Blackbox ingestion key in that service's exporter configuration. The browser only needs the collector URL.

The [classic demo-ota example](https://github.com/softprobe/blackbox/tree/feat/rc/e2e#verify-a-standard-opentelemetry-browser-session) uses `@opentelemetry/sdk-trace` 3.1.2 and the OTLP protobuf exporter 0.302.0. It follows search, booking, payment, ticket issuance and order lookup. Inspect the browser's approved request and response bodies and the linked Java service spans in Explorer. The example uses Chromium. OpenTelemetry classifies [browser instrumentation as experimental](https://opentelemetry.io/docs/languages/js/getting-started/browser/).

Use [browser recording](/en/blackbox/reference/web-record) when Explorer also needs semantic actions and DOM replay.

### Verify the standard SDK on Travel OTA

The [Travel OTA LangGraph example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/langgraph-js) starts the OpenTelemetry SDK from a JavaScript preload before the TypeScript agent. It uses Node.js 22.24.0, NodeSDK 0.57.2 and the OTLP/HTTP protobuf exporter 0.57.2. The same preload adds approved checkout bodies and W3C context for calls to the existing Java REST API. OpenInference records model and tool observations in the agent. Follow the example to search, book, authorize payment and issue a ticket, then check the committed session and browser replay.

## Automatic instrumentation {#automatic-instrumentation}

Install `@opentelemetry/api` and `@opentelemetry/auto-instrumentations-node`. Load the registration module before the app. The same snippet tags the current server span in an instrumented handler. [Official setup instructions](https://opentelemetry.io/docs/zero-code/js/)

Choose the launch command by how your server loads its modules. Use the ESM loader when the server uses ESM imports, even if a CommonJS entry point starts it. The demo-ota v3.0.0 Vercel AI service uses ESM. In its agent package directory, use `server.mjs` as the entry point in the ESM command below.

::: code-group

```bash [CommonJS]
node --require @opentelemetry/auto-instrumentations-node/register app.cjs
```

```bash [ESM]
npm install @opentelemetry/instrumentation
node --experimental-loader=@opentelemetry/instrumentation/hook.mjs \
  --require @opentelemetry/auto-instrumentations-node/register app.mjs
```

:::

The preload captures supported HTTP and library spans. Use the handler code above to attach the session ID your app owns and any approved HTTP bodies. For model inputs, outputs, and tool calls, follow the [Vercel AI integration guide](/en/blackbox/vercel-ai-sdk).

### Verify the CommonJS loader on demo-ota

For a CommonJS comparison, compile the agent's `server.mjs` and its local booking module to a `server.cjs` entry with esbuild 0.21.5. Keep the published browser and Java REST service. In the test agent process, use Node 22.24.0 and load `@opentelemetry/auto-instrumentations-node@0.84.1` with the CommonJS command above. Point it at the generated `server.cjs` and set `OTEL_NODE_ENABLED_INSTRUMENTATIONS=http,undici`.

The compiled agent stored five HTTP server spans directly under their browser requests. The stock launcher captured Node's outbound HTTP spans and the app forwarded the original browser parent to Java. Use the [Vercel AI guide](/en/blackbox/vercel-ai-sdk) for model and tool observations and configure approved HTTP body capture at both service boundaries for the full session. [Stored CommonJS trip](https://github.com/softprobe/dev/issues/504#issuecomment-7659330782)

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
