---
title: Instrument your app
---

# Instrument your app

Choose how to produce spans, then send them to Blackbox over OTLP.

| Your starting point | Where to begin |
| --- | --- |
| You want framework-specific AI capture or browser replay | [Pick an AI or browser integration](#browser-and-ai-frameworks). |
| Your app already emits OTLP | [Send traces directly](/en/blackbox/how-to/send-otlp-directly) or [add Blackbox to your Collector](/en/blackbox/how-to/send-otlp-with-collector). |
| You want to instrument application code or attach a runtime agent | [Pick your language](#language-guides). The guides show where to add session IDs and optional payloads. |
| You want to observe a running Linux service | [Use OpenTelemetry eBPF Instrumentation (OBI)](/en/blackbox/instrumentation/obi). |

[Add a session ID and optional payloads](/en/blackbox/instrumentation/session-attributes) to group related traces into a user journey and inspect what crossed each boundary.

## AI and browser integrations {#browser-and-ai-frameworks}

- [Vercel AI](/en/blackbox/vercel-ai-sdk) captures model calls and tool activity in Node.js.
- [LangChain and LangGraph](/en/blackbox/langchain) capture runs, model calls, and tool calls in Python or JavaScript.
- [OpenCode](/en/blackbox/opencode) and [Pi](/en/blackbox/pi) capture coding-agent sessions.
- [Python SDK](/en/blackbox/reference/softprobe-py) covers OpenAI and custom Python apps. [GenAI payload attributes](/en/blackbox/instrumentation/session-attributes#record-model-and-tool-payloads) work with compatible instrumentation.
- [Browser recording](/en/blackbox/reference/web-record) captures DOM replay and browser requests.

## Language guides {#language-guides}

These guides cover the language SDKs listed by OpenTelemetry. Languages with a zero-code setup guide also show how to use it with Blackbox. [OpenTelemetry language status](https://opentelemetry.io/docs/languages/#status-and-releases)

| Language | Instrumentation |
| --- | --- |
| [Node.js](/en/blackbox/instrumentation/javascript) | OpenTelemetry SDK · [Automatic instrumentation](/en/blackbox/instrumentation/javascript#automatic-instrumentation) · [Softprobe tracing](/en/blackbox/reference/tracing) |
| [Python](/en/blackbox/instrumentation/python) | OpenTelemetry SDK · [Automatic instrumentation](/en/blackbox/instrumentation/python#automatic-instrumentation) · [Softprobe Python SDK](/en/blackbox/reference/softprobe-py) |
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
