---
title: OpenTelemetry for Swift
---

# OpenTelemetry for Swift

## Set up export

Add the official Swift API, SDK, and `OpenTelemetryProtocolHttp` products. Configure `OtlpHttpTraceExporter(endpoint: traceURL)` with the full URL including `/v1/traces`, then register it with a batch span processor on your tracer provider. [Official SDK guide](https://opentelemetry.io/docs/languages/swift/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```swift
let span = tracer.spanBuilder(spanName: "review-credit").startSpan()
defer { span.end() }
span.setAttribute(key: "session.id", value: .string(sessionID))
// Optional. These are approved, serialized JSON strings.
span.setAttribute(key: "http.request.body", value: .string(requestJSON))
span.setAttribute(key: "http.response.body", value: .string(responseJSON))
```

For an iOS device, use a reachable Collector or app backend. Keep the Blackbox workspace key on that service. When running an app locally on your Mac, the Blackbox traces endpoint is `http://127.0.0.1:4318/v1/traces`.

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
