---
title: Send traces through an OpenTelemetry Collector
---

# Send traces through an OpenTelemetry Collector

Add Blackbox as an exporter in your existing OpenTelemetry Collector. Your applications keep sending to the Collector, which forwards traces to Blackbox alongside the destinations you already use.

1. Add the `otlp_http/blackbox` exporter and append it to the `exporters` list in your existing traces pipeline. Keep that pipeline's receivers, processors, and other exporters. This complete example also works with [a local Blackbox instance](/en/blackbox/getting-started#run-on-your-machine) and a Collector on the same host.

   ```yaml
   receivers:
     otlp:
       protocols:
         http:
           endpoint: 127.0.0.1:14318
   exporters:
     otlp_http/blackbox:
       endpoint: http://127.0.0.1:4318
   service:
     pipelines:
       traces:
         receivers: [otlp]
         exporters: [otlp_http/blackbox]
   ```

2. Restart the Collector with the updated configuration. For a new local Collector, save the example as `collector.yaml`, run `otelcol --config collector.yaml`, and set your app's OTLP/HTTP traces endpoint to `http://127.0.0.1:14318/v1/traces`. For Collectors earlier than v0.144.0, use the exporter name `otlphttp/blackbox` in both places.
3. Send a request and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session). Check that any Collector processors preserve `session.id` and the payload attributes you want to investigate.

For Managed Cloud, change the exporter's base endpoint and pass your [Workspace Ingestion Key](/en/blackbox/getting-started#connect-an-app-to-managed-cloud) through the Collector's environment.

```yaml
exporters:
  otlp_http/blackbox:
    endpoint: https://explorer.softprobe.ai/api/thelake
    headers:
      Authorization: "Bearer ${env:BLACKBOX_INGESTION_KEY}"
```

The exporter appends `/v1/traces` to the base endpoint. To forward logs too, add the same exporter to your Collector's logs pipeline. [Collector configuration](https://opentelemetry.io/docs/collector/configuration/)
