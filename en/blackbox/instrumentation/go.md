---
title: OpenTelemetry for Go
---

# OpenTelemetry for Go

## Set up export

Use `otlptracehttp.New(ctx)` from `go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp`. Install the exporter on your `sdktrace.TracerProvider` with `sdktrace.WithBatcher`. An HTTP middleware such as `otelhttp.NewHandler` gives the request a server span. [Official SDK guide](https://opentelemetry.io/docs/languages/go/exporters/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```go
import (
    "go.opentelemetry.io/otel/attribute"
    "go.opentelemetry.io/otel/trace"
)

// Inside a handler that already has a span in its context.
span := trace.SpanFromContext(r.Context())
span.SetAttributes(attribute.String("session.id", sessionID))
// Optional. These are approved, serialized JSON strings.
span.SetAttributes(
    attribute.String("http.request.body", requestJSON),
    attribute.String("http.response.body", responseJSON),
)
```

## Run the Travel OTA SDK example

The [Go REST example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/rest-sdk#go) uses Go `1.26.12`, OpenTelemetry `1.48.0`, and `otelhttp` `0.73.0`. It reads approved JSON at the HTTP boundary before the business handler maps it into Go structs. This preserves the request field names and sensitive fields that must be masked before export.

The shared verifier checks the browser and REST span ancestry for search, booking, payment, issuance, and order lookup. It compares the stored HTTP payloads with the synthetic booking and requires browser replay.

## Automatic instrumentation {#automatic-instrumentation}

Use [OBI](/en/blackbox/instrumentation/obi) to attach to a running Linux binary. If you control the build, use OpenTelemetry's compile-time tool `otelc`. The tool is stable as of v1.0.0. [OpenTelemetry compile-time setup](https://opentelemetry.io/docs/zero-code/go/compile-time/)

This example uses the classic Travel OTA v3.0.0 browser with its [Go REST backend replacement](https://github.com/softprobe/demo-ota/tree/85a04ba46ce0343c64af4e1813ad49deb78cb0a6/services/travel-ota-go). It was verified with Go 1.26.12 and `otelc` v1.1.0. With the Go binary directory on your PATH, install the tool and build in a writable copy of the `services/travel-ota-go` module. `otelc` can update the Go version and dependencies in that copy.

```bash
go install go.opentelemetry.io/otelc/tool/cmd/otelc@v1.1.0
CGO_ENABLED=0 otelc go build -o travel-ota .
```

Run the instrumented binary as the Go REST process alongside the classic browser and payment and notification sandbox. Apply the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination), using the endpoint reachable from that process. Set `OTEL_SERVICE_NAME=travel-ota` and `OTEL_PROPAGATORS=tracecontext,baggage`. For the trace-only example, set `OTEL_METRICS_EXPORTER=none` and `OTEL_LOGS_EXPORTER=none`.

With [browser recording](/en/blackbox/reference/web-record) enabled, search for a flight, book, pay, issue, and look up the order. In [Explorer](/en/blackbox/how-to/confirm-first-session), check that the Go server spans carry the same session ID and link to the browser requests. In the payment trace, check the authorization and issuance calls from Go. The classic browser records the scoped request and response bodies and masks payment secrets. Go's automatic `net/http` instrumentation records routes and statuses. For approved bodies on the Go spans, use the optional attributes above.
