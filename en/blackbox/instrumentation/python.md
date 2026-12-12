---
title: Instrument Python
---

# Python

Send traces from Python services and agents to Blackbox over OTLP.

| Your application | Start here |
| --- | --- |
| Already sends OpenTelemetry | [Add Blackbox to your existing Collector](/en/blackbox/how-to/send-otlp-with-collector) or [send OTLP directly](/en/blackbox/how-to/send-otlp-directly). |
| Needs standard server and library traces | Use the [OpenTelemetry SDK](#set-up-export) or [automatic instrumentation](#automatic-instrumentation). |
| Needs custom AI observations or the OpenAI wrapper | Use the [`softprobe` Python SDK](/en/blackbox/reference/softprobe-py). |
| Uses LangChain or LangGraph | Follow the [LangChain and LangGraph guide](/en/blackbox/langchain). |

## Set up export

Install `opentelemetry-sdk` and `opentelemetry-exporter-otlp-proto-http`. At startup, register one `TracerProvider` with `trace.set_tracer_provider` and add a `BatchSpanProcessor(OTLPSpanExporter())` from the SDK and the HTTP exporter. [Official SDK guide](https://opentelemetry.io/docs/languages/python/exporters/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

If you have no active span yet, wrap the handler in `with trace.get_tracer("travel-api").start_as_current_span("review-credit"):`.

The [Travel OTA Python LangGraph example](/en/blackbox/langchain#run-python-openllmetry) uses the standard HTTP/protobuf exporter and adds OpenLLMetry for model and tool spans. Follow that recipe for the full trip through search, booking, payment authorization and ticket issuance.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```python
from opentelemetry import trace

span = trace.get_current_span()
span.set_attribute("session.id", session_id)
# Optional. These are approved, serialized JSON strings.
span.set_attribute("http.request.body", request_json)
span.set_attribute("http.response.body", response_json)
```

## Automatic instrumentation {#automatic-instrumentation}

Install `opentelemetry-distro` and `opentelemetry-exporter-otlp-proto-http` in the app environment. Run the bootstrap command to install instrumentation for its libraries. When the agent installs the SDK, use the request snippet directly. [Official setup instructions](https://opentelemetry.io/docs/zero-code/python/)

```bash
opentelemetry-bootstrap -a install
opentelemetry-instrument python app.py
```

The launcher captures HTTP and library telemetry. In the demo-ota v3.0.0 Python agent services, the launcher emitted request and HTTPX metadata. The launcher-only demo runs lacked the server span links for approval and payment. Add approved HTTP bodies using the request code above, and use the [Travel OTA agent capture setup](/en/blackbox/end-to-end-session-tracing#build-the-capture-fixes-for-v3-0-0) for model messages and tool results.

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
