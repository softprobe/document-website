---
title: Instrument your app
---

# Instrument your app

There are two ways to instrument your app. Both send OpenTelemetry data to Blackbox over OTLP.

1. **[Use OpenTelemetry](#use-opentelemetry).** Keep the SDK or Collector you already use, or start with the official SDK or automatic instrumentation for your language.
2. **[Use a Softprobe SDK or integration](#browser-and-ai-frameworks).** Build on OpenTelemetry with browser replay, framework-specific AI capture, or custom agent and model observations.

## Use OpenTelemetry {#use-opentelemetry}

- **Already sending traces?** [Send OTLP directly](/en/blackbox/how-to/send-otlp-directly) or [add Blackbox to your existing Collector](/en/blackbox/how-to/send-otlp-with-collector).
- **Starting with an SDK or runtime agent?** Pick your language below. Each guide shows where to set the session ID and optional payloads.
- **Instrumenting a running Linux service?** Use [OpenTelemetry eBPF Instrumentation (OBI)](/en/blackbox/instrumentation/obi).

### Official language SDKs {#language-guides}

These guides cover the language SDKs listed by OpenTelemetry. Languages with a zero-code setup guide also show how to use it with Blackbox. [OpenTelemetry language status](https://opentelemetry.io/docs/languages/#status-and-releases)

| Language | Instrumentation |
| --- | --- |
| [Node.js](/en/blackbox/instrumentation/javascript) | OpenTelemetry SDK · [Automatic instrumentation](/en/blackbox/instrumentation/javascript#automatic-instrumentation) |
| [Python](/en/blackbox/instrumentation/python) | OpenTelemetry SDK · [Automatic instrumentation](/en/blackbox/instrumentation/python#automatic-instrumentation) |
| [Java](/en/blackbox/instrumentation/java) | SDK · [Automatic instrumentation](/en/blackbox/instrumentation/java#automatic-instrumentation) |
| [.NET](/en/blackbox/instrumentation/dotnet) | SDK · [Automatic instrumentation](/en/blackbox/instrumentation/dotnet#automatic-instrumentation) |
| [Go](/en/blackbox/instrumentation/go) | SDK · [Automatic instrumentation](/en/blackbox/instrumentation/go#automatic-instrumentation) |
| [PHP](/en/blackbox/instrumentation/php) | SDK · [Automatic instrumentation](/en/blackbox/instrumentation/php#automatic-instrumentation) |
| [C++](/en/blackbox/instrumentation/cpp) | SDK |
| [Erlang / Elixir](/en/blackbox/instrumentation/erlang-elixir) | SDK |
| [Kotlin](/en/blackbox/instrumentation/kotlin) | Multiplatform SDK and JVM options |
| [Ruby](/en/blackbox/instrumentation/ruby) | SDK and instrumentation libraries |
| [Rust](/en/blackbox/instrumentation/rust) | SDK |
| [Swift](/en/blackbox/instrumentation/swift) | SDK |

## Use a Softprobe SDK or integration {#browser-and-ai-frameworks}

| What you want to capture | Integration |
| --- | --- |
| Model calls and tools in your AI framework | [Vercel AI](/en/blackbox/vercel-ai-sdk), [LangChain and LangGraph](/en/blackbox/langchain) |
| Coding-agent sessions | [OpenCode](/en/blackbox/opencode), [Pi](/en/blackbox/pi) |
| Custom agent steps, model generations, and tool calls | [Node.js SDK](/en/blackbox/reference/tracing), [Python SDK](/en/blackbox/reference/softprobe-py) |
| DOM replay and browser requests | [Browser recording](/en/blackbox/reference/web-record) |

## Connect the session

Use the two paths together across your stack. For example, use Softprobe browser recording on the frontend and OpenTelemetry in your backend. Propagate trace context and use the same session ID across requests to see the complete journey in Explorer. [Session IDs and optional payloads](/en/blackbox/instrumentation/session-attributes)

## Set the OTLP destination {#set-the-otlp-destination}

Start [Blackbox locally](/en/blackbox/getting-started#run-on-your-machine). Apply these settings to an app exporting traces over OTLP/HTTP. Use a distinct service name for each service. For an SDK that sets its endpoint in code, use the same URL and protocol there.

```bash
export OTEL_SERVICE_NAME=travel-api
export OTEL_TRACES_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL=http/protobuf
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT=http://127.0.0.1:4318/v1/traces
```

For your own server or Managed Cloud, use the [endpoint and authentication for your deployment](/en/blackbox/configuration#send-telemetry). If your app already sends traces to a Collector, leave its destination in place and [add a Collector exporter](/en/blackbox/how-to/send-otlp-with-collector). For a containerized app, use the Blackbox or Collector service address reachable from that container.

For a local gRPC traces exporter, use `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL=grpc` and `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT=http://127.0.0.1:4317`. Use the HTTP endpoint for Managed Cloud.

On Kubernetes, the OpenTelemetry Operator can inject language agents into your pods. For example, set your Collector’s base URL in `Instrumentation.spec.exporter.endpoint` and add `instrumentation.opentelemetry.io/inject-java: "true"` to the Java workload’s pod template annotations. Keep the [session attribute](/en/blackbox/instrumentation/session-attributes) in the application or propagate it from an upstream service. [Operator configuration](https://opentelemetry.io/docs/platforms/kubernetes/operator/automatic/)
