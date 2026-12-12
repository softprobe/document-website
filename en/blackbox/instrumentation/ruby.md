---
title: OpenTelemetry for Ruby
---

# OpenTelemetry for Ruby

## Set up export

Install the `opentelemetry-sdk` and `opentelemetry-exporter-otlp` gems. Require `opentelemetry/sdk` and `opentelemetry/exporter/otlp`, then run `OpenTelemetry::SDK.configure` at startup. To instrument Rack and other supported libraries, install and require `opentelemetry-instrumentation-all` and call `config.use_all` in that same configure block. [Official SDK guide](https://opentelemetry.io/docs/languages/ruby/getting-started/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

## Try the Ruby Travel OTA session

Start with the published `v3.0.0-rc.3-classic-ruby` profile, which uses Ruby 3.4.13 and Rack 3.2.9. Build the external capture bundle and run the committed-session verifier. The bundle pins OpenTelemetry Ruby SDK 1.14.0, OTLP exporter 0.37.1, Rack instrumentation 0.32.0 and Net::HTTP instrumentation 0.30.0. [Published Ruby profile](https://hub.docker.com/r/softprobe/demo-ota/tags?name=v3.0.0-rc.3-classic-ruby) · [Runnable capture recipe](https://github.com/softprobe/blackbox/tree/ff2fe8a657cd32d914700245bdfb39892604d7f5/examples/ingestion/ruby)

The verified session links the classic browser to Rack and the separate payment and ticket notification calls. Search, booking, pay-and-issue and order lookup retain approved HTTP bodies and browser replay. The Rack capture masks document numbers, card numbers and CVVs. The browser sends telemetry to a same-origin gateway that adds the workspace ingestion key on the server.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```ruby
span = OpenTelemetry::Trace.current_span
span.set_attribute("session.id", session_id)
# Optional. These are approved, serialized JSON strings.
span.set_attribute("http.request.body", request_json)
span.set_attribute("http.response.body", response_json)
```

The SDK can also create an application span with `tracer.in_span("validate-booking") { |span| ... }`. To keep the server request and child work together, run it under the active request context.

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
