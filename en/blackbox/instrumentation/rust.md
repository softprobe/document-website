---
title: OpenTelemetry for Rust
---

# OpenTelemetry for Rust

## Set up export

Enable traces and HTTP/protobuf in `opentelemetry-otlp`. Build an exporter with `opentelemetry_otlp::SpanExporter::builder().with_http().build()?` and register it on an `SdkTracerProvider`. Set the resource’s service name and shut down the provider on exit to flush batched spans. [Official SDK guide](https://opentelemetry.io/docs/languages/rust/exporters/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```rust
use opentelemetry::{trace::Span, KeyValue};

// Use an active or newly started span.
span.set_attribute(KeyValue::new("session.id", session_id.to_owned()));
// Optional. These are approved, serialized JSON strings.
span.set_attribute(KeyValue::new("http.request.body", request_json.to_owned()));
span.set_attribute(KeyValue::new("http.response.body", response_json.to_owned()));
```

The upstream Rust trace SDK is in beta. For supported Linux services you can also use [OBI](/en/blackbox/instrumentation/obi).

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).

## Run the Travel OTA example

Build the Rust REST variant of demo-ota v3.0.0 with OpenTelemetry Rust `0.33.1` using the [runnable example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/rest-sdk#rust). The browser completes search, booking, payment, issuance and order lookup.

The Rust backend reads the incoming W3C trace context and the browser's `sp.session.id` baggage. The example verifies the browser and REST spans in one stored session, including approved JSON bodies, masked payment fields, the payment authorization and the ticket notification. Use synthetic booking data.
