---
title: OpenTelemetry for Java
---

# OpenTelemetry for Java

## Set up export

Add `opentelemetry-sdk-extension-autoconfigure` and `opentelemetry-exporter-otlp`. Initialize the SDK once with `AutoConfiguredOpenTelemetrySdk.builder().setResultAsGlobal().build()`, using the export settings above. [Official SDK guide](https://opentelemetry.io/docs/languages/java/configuration/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

Add an HTTP instrumentation library or create a span with `tracer.spanBuilder("review-credit").startSpan()`. Use `span.makeCurrent()` in a try-with-resources block and call `span.end()` when the work finishes.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```java
import io.opentelemetry.api.trace.Span;

// Inside the request handler.
Span span = Span.current();
span.setAttribute("session.id", sessionId);
// Optional. These are approved, serialized JSON strings.
span.setAttribute("http.request.body", requestJson);
span.setAttribute("http.response.body", responseJson);
```

## Automatic instrumentation {#automatic-instrumentation}

Download the official Java agent and start your app with it. Add the OpenTelemetry API dependency to your app to tag the agent-created span. The agent configures the SDK. [Official setup instructions](https://opentelemetry.io/docs/zero-code/java/agent/getting-started/)

```bash
java -javaagent:./opentelemetry-javaagent.jar -jar app.jar
```

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
