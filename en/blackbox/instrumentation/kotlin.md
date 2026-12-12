---
title: OpenTelemetry for Kotlin
---

# OpenTelemetry for Kotlin

## Set up export

For a Kotlin Multiplatform project, use the OpenTelemetry Kotlin SDK, which is in development. In the SDK DSL, add `batchSpanProcessor(otlpHttpSpanExporter { })` inside `tracerProvider { export { ... } }` so the exporter reads the configured endpoint. [Official SDK guide](https://opentelemetry.io/docs/languages/kotlin/configuration/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```kotlin
val span = tracer.startSpan("review-credit")
try {
    span.setStringAttribute("session.id", sessionId)
    // Optional. These are approved, serialized JSON strings.
    span.setStringAttribute("http.request.body", requestJson)
    span.setStringAttribute("http.response.body", responseJson)
} finally {
    span.end()
}
```

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).

## Automatic instrumentation on the JVM

The [Java agent](/en/blackbox/instrumentation/java#automatic-instrumentation) also works with Kotlin on the JVM. The [Kotlin Travel OTA example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/java-auto#run-the-kotlinjvm-travel-ota-service) attaches OpenTelemetry Java agent 2.34.0 to the plain Spring Boot image `docker.io/softprobe/demo-ota:v3.0.0-rc.5-classic-kotlin`. The example starts from a browser session and verifies stored search, booking, order lookup, payment authorization, and ticket issuance. The browser recorder captures the approved request and response payloads. For approved HTTP/2 bodies on JVM spans, use the linked Softprobe Java agent and Collector example.
