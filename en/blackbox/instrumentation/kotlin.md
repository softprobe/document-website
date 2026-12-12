---
title: OpenTelemetry for Kotlin
---

# OpenTelemetry for Kotlin

## Set up export

Use OpenTelemetry Kotlin SDK 0.10.0 in regular mode. Add `io.opentelemetry.kotlin:core`, `implementation` and `exporters-otlp` at that version to the module that initializes the SDK. The SDK API is experimental. [Official SDK setup](https://opentelemetry.io/docs/languages/kotlin/getting-started/)

Configure OTLP/HTTP protobuf and the Blackbox ingestion key. Set the exporter endpoint to the OTLP base URL so the exporter appends `/v1/traces`. [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination)

```kotlin
val otel = createOpenTelemetry {
    serviceName = "travel-ota"
    tracerProvider {
        export {
            batchSpanProcessor(otlpHttpSpanExporter {
                endpoint = otlpBaseUrl
                headers = { mapOf("Authorization" to "Bearer $ingestionKey") }
            })
        }
    }
}
```

The [Kotlin SDK Travel OTA example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/kotlin-sdk) runs this SDK on the published `v3.0.0-rc.5-classic-kotlin` JVM profile. It compares the stored session with the real browser trip, including approved and masked Kotlin REST bodies and the linked payment authorization and ticket issuance calls. Android, iOS and Kotlin/JS use their own runtime setup.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```kotlin
val span = tracer.startSpan("POST /api/flights/book", parentContext, SpanKind.SERVER)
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
