---
title: OpenTelemetry for JavaScript / TypeScript
---

# OpenTelemetry for JavaScript / TypeScript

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

For browser traces, use the [OpenTelemetry web SDK](https://opentelemetry.io/docs/languages/js/getting-started/browser/) and set the attribute on the span you create. Point its HTTP exporter at a browser-reachable endpoint that allows your origin. Keep workspace credentials behind your own proxy, or use the [Blackbox browser recording integration](/en/blackbox/instrumentation/#browser-and-ai-frameworks) when you need DOM replay.

## Automatic instrumentation {#automatic-instrumentation}

Install `@opentelemetry/api` and `@opentelemetry/auto-instrumentations-node`. Load the registration module before the app. The same snippet tags the current server span in an instrumented handler. [Official setup instructions](https://opentelemetry.io/docs/zero-code/js/)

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

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
