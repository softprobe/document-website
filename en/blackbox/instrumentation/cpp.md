---
title: OpenTelemetry for C++
---

# OpenTelemetry for C++

## Set up export

Build OpenTelemetry C++ with the OTLP/HTTP exporter enabled (`WITH_OTLP_HTTP=ON`). Create an exporter with `OtlpHttpExporterFactory::Create(OtlpHttpExporterOptions{})` and register it on your tracer provider. Default exporter options read the OTLP environment. Set `service.name` in the resource if you construct it in code. [Official SDK guide](https://opentelemetry.io/docs/languages/cpp/exporters/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

If you need to create a span, call `tracer->StartSpan("review-credit")` and make it current with `tracer->WithActiveSpan(span)` while handling the request.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```cpp
#include <opentelemetry/trace/provider.h>

// Inside the request scope with an active OpenTelemetry span.
auto tracer = opentelemetry::trace::Provider::GetTracerProvider()
                  ->GetTracer("travel-api");
auto span = tracer->GetCurrentSpan();
span->SetAttribute("session.id", session_id);
// Optional. These are approved, serialized JSON strings.
span->SetAttribute("http.request.body", request_json);
span->SetAttribute("http.response.body", response_json);
```

To observe a supported C++ service on Linux without source changes, see [OBI](/en/blackbox/instrumentation/obi).

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).

## Run the Travel OTA example

Build the C++ REST variant of demo-ota v3.0.0 with Debian's OpenTelemetry C++ SDK package `1.19.0-3` and OTLP/HTTP protobuf. Use `flavor=cpp` and synthetic booking data. [Runnable C++ example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/rest-sdk#build-and-verify-the-session)

The browser completes search, booking, payment, ticket issuance and order lookup. The C++ backend extracts the browser's W3C context and session baggage, then propagates them to downstream HTTP calls. The verifier checks the browser and REST spans in one stored session, including masked JSON bodies, payment authorization and the ticket issuance notification.
