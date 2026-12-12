---
title: Send traces directly from your app
---

# Send traces directly from your app

Keep your existing OpenTelemetry-compatible SDK or auto-instrumentation and point its OTLP traces exporter at Blackbox.

1. [Start a local Blackbox instance](/en/blackbox/getting-started#run-on-your-machine). For an OTLP/HTTP exporter that reads standard environment variables, set the following in your app's runtime and restart the app. Replace `travel-api` with the service's name.

   ```bash
   export OTEL_SERVICE_NAME="travel-api"
   export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
   export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:4318/v1/traces"
   ```

2. If your instrumentation configures its exporter in code or YAML, set the same protocol and endpoint there. Use the [endpoint and authentication for your deployment](/en/blackbox/configuration#send-telemetry) for self-hosting or Managed Cloud.
3. Use a distinct `service.name` for each service, preserve W3C `traceparent` between services, and set `session.id` on spans where the app knows the session. Run an app action and [check the correlated session in Explorer](/en/blackbox/how-to/confirm-first-session).

To copy traces to Blackbox alongside your existing backend, [add Blackbox to your Collector pipeline](/en/blackbox/how-to/send-otlp-with-collector).

For SDK and automatic instrumentation examples, [choose your language](/en/blackbox/instrumentation/#language-guides). For the expected attribute format, see [Session IDs and payloads](/en/blackbox/instrumentation/session-attributes).
