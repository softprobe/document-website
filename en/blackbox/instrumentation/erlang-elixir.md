---
title: OpenTelemetry for Erlang / Elixir
---

# OpenTelemetry for Erlang / Elixir

## Set up export

Add `opentelemetry_api`, `opentelemetry`, and `opentelemetry_exporter` to your release. Set the SDK traces exporter to `otlp` and its transport to `http_protobuf`. On Elixir use `config :opentelemetry, traces_exporter: :otlp` and `config :opentelemetry_exporter, otlp_protocol: :http_protobuf`. On Erlang use those same application settings in `sys.config`. [Official SDK guide](https://opentelemetry.io/docs/languages/erlang/exporters/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

Wrap application work in `Tracer.with_span "POST /api/flights/book" do ... end` if you need to create a span in Elixir. Keep the attribute calls inside that block.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```elixir
require OpenTelemetry.Tracer, as: Tracer

Tracer.set_attributes(%{
  "session.id" => session_id,
  "http.request.body.content" => request_json,
  "http.response.body.content" => response_json
})
```

In an Erlang module that includes `opentelemetry_api/include/otel_tracer.hrl`, use `?set_attributes(#{<<"session.id">> => SessionId})` with the same keys for optional payloads. Both forms apply to the current span in the request process.

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).

## Verify the Travel OTA session

The Travel OTA classic Elixir profile uses Elixir 1.19.7 and Erlang/OTP 28 for the REST service. The external capture bundle pins OpenTelemetry API 1.5.0, SDK 1.7.0 and OTLP exporter 1.11.0. Build it with `BEAM_API=elixir` to use the Elixir tracer, or `BEAM_API=erlang` to use the Erlang span and attribute macros. Both builds use the same classic UI and REST app. [Build and verify both recipes](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/beam)

Set `OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf`. Set `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` to the trace endpoint including `/v1/traces`. With the pinned BEAM exporter, set `OTEL_EXPORTER_OTLP_HEADERS="Authorization=Bearer $INGESTION_KEY"` on the server, with a literal space after `Bearer`. Use a same-origin gateway for browser OTLP and have the gateway add the ingestion credential.

Complete search, booking, payment and order lookup. The verifier checks the original browser-to-REST trace links, approved request and response bodies, masked card and passport values, browser replay, and separate payment authorization and ticket issuance. The server wraps only the approved business routes and local sandbox calls.
