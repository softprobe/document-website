---
title: OpenTelemetry for Erlang / Elixir
---

# OpenTelemetry for Erlang / Elixir

## Set up export

Add `opentelemetry_api`, `opentelemetry`, and `opentelemetry_exporter` to your release. Set the SDK traces exporter to `otlp` and its transport to `http_protobuf`. On Elixir use `config :opentelemetry, traces_exporter: :otlp` and `config :opentelemetry_exporter, otlp_protocol: :http_protobuf`. On Erlang use those same application settings in `sys.config`. [Official SDK guide](https://opentelemetry.io/docs/languages/erlang/exporters/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

Wrap application work in `Tracer.with_span "review-credit" do ... end` if you need to create a span in Elixir. Keep the attribute calls inside that block.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```elixir
require OpenTelemetry.Tracer, as: Tracer

Tracer.set_attributes([
  {:"session.id", session_id},
  {:"http.request.body", request_json},
  {:"http.response.body", response_json}
])
```

In an Erlang module that includes `opentelemetry_api/include/otel_tracer.hrl`, use `?set_attributes([{'session.id', SessionId}])` with the same keys for optional payloads. Both forms apply to the current span in the request process.

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
