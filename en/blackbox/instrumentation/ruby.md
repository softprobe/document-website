---
title: OpenTelemetry for Ruby
---

# OpenTelemetry for Ruby

## Set up export

Install the `opentelemetry-sdk` and `opentelemetry-exporter-otlp` gems. Require `opentelemetry/sdk` and `opentelemetry/exporter/otlp`, then run `OpenTelemetry::SDK.configure` at startup. To instrument Rack and other supported libraries, install and require `opentelemetry-instrumentation-all` and call `config.use_all` in that same configure block. [Official SDK guide](https://opentelemetry.io/docs/languages/ruby/getting-started/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```ruby
span = OpenTelemetry::Trace.current_span
span.set_attribute("session.id", session_id)
# Optional. These are approved, serialized JSON strings.
span.set_attribute("http.request.body", request_json)
span.set_attribute("http.response.body", response_json)
```

The SDK can also create an application span with `tracer.in_span("review-credit") { |span| ... }`. To keep the server request and child work together, run it under the active request context.

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
