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

## Automatic instrumentation {#automatic-instrumentation}

Choose [OBI](/en/blackbox/instrumentation/obi) to attach to a running Linux binary. If you own the build, install the experimental compile-time tool `otelc` and build from your Go module. Run the instrumented binary with the export settings above. If its instrumentation creates an inbound span in the request context, the snippet above can tag it. [Official setup instructions](https://opentelemetry.io/docs/zero-code/go/choosing-auto-instrumentation/)

```bash
otelc go build -o travel-api .
./travel-api
```

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
