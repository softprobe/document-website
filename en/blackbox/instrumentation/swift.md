---
title: OpenTelemetry for Swift
---

# OpenTelemetry for Swift

## Set up export

Add the `OpenTelemetryApi` and `OpenTelemetrySdk` products from `opentelemetry-swift-core`. Add the `OpenTelemetryProtocolExporterHTTP` product from `opentelemetry-swift` and import the `OpenTelemetryProtocolExporterHttp` module. Configure `OtlpHttpTraceExporter(endpoint: traceURL)` with the full URL including `/v1/traces`, then register it with a batch span processor on your tracer provider. [Official SDK guide](https://opentelemetry.io/docs/languages/swift/)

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

## Verify the native Swift travel client

Use the [Swift capture example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/swift) with the [demo-ota native Swift API client](https://github.com/softprobe/demo-ota/tree/9977503a1657afa7c36ed20db48829eb73fd49ec/apps/mobile/native-ios) and the matching published classic Java service `docker.io/softprobe/demo-ota:v3.0.0-rc.4-classic@sha256:e9a5886eb20f1ad5a3bbfc30ce32941e39a0303d1462725b24f485db99bd633d`. The example uses Swift 6.4.2 and OpenTelemetry Swift 2.6.0. A local Collector accepts the Swift client's OTLP/HTTP export and adds the workspace credential on its forwarding request.

The fixture runs search, booking, payment and order lookup through the real Swift client. Read the committed Swift and Java spans in Explorer and check approved payloads, masking, authorization and issuance. The fixture covers client transport and trace capture on Linux. SwiftUI and Apple-only URLSession automatic capture require a separate Apple-runtime run with the live demo backend. OpenTelemetry currently classifies the Swift HTTP exporter as experimental. [Swift SDK status](https://github.com/open-telemetry/opentelemetry-swift/tree/2.6.0#current-status)

[Versioned demo and committed-session evidence](https://github.com/softprobe/dev/issues/608)
