---
title: OpenTelemetry eBPF Instrumentation (OBI)
---

# OpenTelemetry eBPF Instrumentation (OBI)

Use OBI to trace a supported service on Linux from outside its process. Choose this path when you want backend HTTP spans and, where the runtime and protocol support it, selected HTTP bodies. [Supported platforms and installation](https://opentelemetry.io/docs/zero-code/obi/setup/)

## Capture a service on Linux

Install official OBI v1.0.0 or later with Config v2 support. This example targets the application listening on port 8080 on the same host as Blackbox. Change the port or use an executable or Kubernetes selector to match your service. Give the service a distinct OpenTelemetry name.

Save this as `obi.yaml`. The body rule is optional and captures only `POST /api/flights/search`. Keep the rule only for a route whose full request and response you intend to store.

```yaml
file_format: "1.0"
resource:
  attributes:
    - name: service.name
      value: travel-api
tracer_provider:
  processors:
    - batch:
        exporter:
          otlp_http:
            endpoint: http://127.0.0.1:4318/v1/traces
            encoding: protobuf
extensions:
  obi:
    version: "2.0"
    capture:
      policy:
        default_action: exclude
      rules:
        - action: include
          match:
            process:
              open_ports: "8080"
      engine:
        propagation:
          context_propagation: headers
      instrumentation:
        http:
          enabled:
            traces: true
          track_request_headers: true
          buffer_size: 8192
          payload_extraction:
            enabled: [enrichment]
            enrichment:
              policy:
                default_action:
                  headers: exclude
                  body: exclude
              rules:
                - action: include
                  type: headers
                  scope: request
                  match:
                    patterns: [baggage]
                - action: include
                  type: body
                  scope: all
                  match:
                    methods: [POST]
                    url_path_patterns: ["/api/flights/search"]
```

Validate the file, then start OBI on the application host with its required Linux permissions.

```bash
obi config validate ./obi.yaml
sudo obi -config ./obi.yaml
```

For a Collector, set the exporter’s full endpoint to the Collector’s OTLP/HTTP traces URL. With the [local Collector example](/en/blackbox/how-to/send-otlp-with-collector), use `http://127.0.0.1:14318/v1/traces`. For Managed Cloud or another Blackbox server, use that deployment’s [endpoint and authentication](/en/blackbox/configuration#configure-the-obi-exporter). [OBI Config v2 reference](https://opentelemetry.io/docs/zero-code/obi/configure/config-v2/)

## Connect the trace to a session {#connect-the-trace-to-a-session}

On the browser, agent, or upstream application span, set [`session.id`](/en/blackbox/instrumentation/session-attributes). Keep W3C `traceparent` on the call to the OBI-instrumented service so Blackbox can attach its backend spans to the same trace.

When the upstream application provides W3C Baggage, the example reports the request’s `baggage` header. Blackbox can read the `session.id` entry from that header. To exercise that path on a local test service, send the following request and look for `travel-session-42` in Explorer.

```bash
curl -X POST http://127.0.0.1:8080/api/flights/search \
  -H 'Content-Type: application/json' \
  -H 'baggage: session.id=travel-session-42' \
  -d '{"from":"LHR","to":"CDG"}'
```

Open the session and inspect the server span. With supported payload capture on that route, its request and response appear in span detail. If the bodies are missing, check the OBI runtime and protocol support, the route rule, and the capture buffer. You can also attach bodies from your application’s [language SDK](/en/blackbox/instrumentation/#language-guides). If you only see an HTTP trace, check whether it has the same trace ID as a session span or carries the baggage header. [OBI trace propagation](https://opentelemetry.io/docs/zero-code/obi/distributed-traces/)
