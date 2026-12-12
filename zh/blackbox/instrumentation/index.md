---
title: 为应用接入埋点
---

# 为应用接入埋点

选择生成 span 的方式，再通过 OTLP 将它们发送给 Blackbox。

| 你的起点 | 从哪里开始 |
| --- | --- |
| 需要 AI 框架专用采集或浏览器回放 | [选择 AI 或浏览器集成](#browser-and-ai-frameworks)。 |
| 应用已经上报 OTLP | [直接上报 trace](/zh/blackbox/how-to/send-otlp-directly)，或[在现有 Collector 中添加 Blackbox](/zh/blackbox/how-to/send-otlp-with-collector)。 |
| 能修改应用代码或添加运行时 agent | [选择应用语言](#language-guides)。各指南演示如何添加会话 ID 和可选消息体。 |
| 要观测正在运行的 Linux 服务 | [使用 OpenTelemetry eBPF Instrumentation（OBI）](/zh/blackbox/instrumentation/obi)。 |

[添加会话 ID 和可选消息体](/zh/blackbox/instrumentation/session-attributes)，把相关 trace 归到同一次用户操作，并查看每一层实际传输了什么。

## AI 与浏览器集成 {#browser-and-ai-frameworks}

- [Vercel AI](/zh/blackbox/vercel-ai-sdk) 采集 Node.js 中的模型调用和工具操作。
- [LangChain 和 LangGraph](/zh/blackbox/langchain)采集 Python 或 JavaScript 中的运行过程、模型调用和工具调用。
- [OpenCode](/zh/blackbox/opencode) 和 [Pi](/en/blackbox/pi)采集编码 Agent 会话（Pi 指南为英文）。
- [Python SDK](/en/blackbox/reference/softprobe-py)（英文）支持 OpenAI 和自定义 Python 应用。兼容的埋点可以使用 [GenAI 消息体属性](/zh/blackbox/instrumentation/session-attributes#record-model-and-tool-payloads)。
- [浏览器录制](/zh/blackbox/reference/web-record)采集 DOM 回放和浏览器请求。

## 语言指南 {#language-guides}

这些指南覆盖 OpenTelemetry 官方语言 SDK。有零代码方案的语言也提供相应的 Blackbox 接入示例。[OpenTelemetry 各语言支持状态](https://opentelemetry.io/docs/languages/#status-and-releases)

| 语言 | 埋点方式 |
| --- | --- |
| [Node.js](/zh/blackbox/instrumentation/javascript) | OpenTelemetry SDK · [自动埋点](/zh/blackbox/instrumentation/javascript#automatic-instrumentation) · [Softprobe tracing](/zh/blackbox/reference/tracing) |
| [Python](/zh/blackbox/instrumentation/python) | OpenTelemetry SDK · [自动埋点](/zh/blackbox/instrumentation/python#automatic-instrumentation) · [Softprobe Python SDK](/en/blackbox/reference/softprobe-py)（英文） |
| [Java](/zh/blackbox/instrumentation/java) | SDK · [自动埋点](/zh/blackbox/instrumentation/java#automatic-instrumentation) |
| [.NET](/zh/blackbox/instrumentation/dotnet) | SDK · [自动埋点](/zh/blackbox/instrumentation/dotnet#automatic-instrumentation) |
| [Go](/zh/blackbox/instrumentation/go) | SDK · [自动埋点](/zh/blackbox/instrumentation/go#automatic-instrumentation) |
| [PHP](/zh/blackbox/instrumentation/php) | SDK · [自动埋点](/zh/blackbox/instrumentation/php#automatic-instrumentation) |
| [C++](/zh/blackbox/instrumentation/cpp) | SDK |
| [Erlang / Elixir](/zh/blackbox/instrumentation/erlang-elixir) | SDK |
| [Kotlin](/zh/blackbox/instrumentation/kotlin) | Multiplatform SDK 和 JVM 方案 |
| [Ruby](/zh/blackbox/instrumentation/ruby) | SDK 和埋点库 |
| [Rust](/zh/blackbox/instrumentation/rust) | SDK |
| [Swift](/zh/blackbox/instrumentation/swift) | SDK |

## 设置 OTLP 上报地址 {#set-the-otlp-destination}

[在本机启动 Blackbox](/zh/blackbox/getting-started#run-on-your-machine)。对使用 OTLP/HTTP 的应用设置以下选项，每个服务使用不同的服务名。如果 SDK 在代码中配置 exporter，请填入相同的地址和协议。

```bash
export OTEL_SERVICE_NAME=travel-api
export OTEL_TRACES_EXPORTER=otlp
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL=http/protobuf
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT=http://127.0.0.1:4318/v1/traces
```

自托管或托管云用户请使用[对应的地址和鉴权配置](/zh/blackbox/configuration#send-telemetry)。若应用已向 Collector 上报，保留原地址并[添加 Collector exporter](/zh/blackbox/how-to/send-otlp-with-collector)。如果应用在容器中运行，请使用该容器可以访问的 Blackbox 或 Collector 服务地址。

在本机用 gRPC 上报 trace 时，设置 `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL=grpc` 和 `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT=http://127.0.0.1:4317`。托管云使用 HTTP 地址。

在 Kubernetes 上，OpenTelemetry Operator 可以为 Pod 注入语言 agent。例如，在 `Instrumentation.spec.exporter.endpoint` 中指定 Collector 基础地址，并在 Java 工作负载的 Pod 模板中添加注解 `instrumentation.opentelemetry.io/inject-java: "true"`。[会话属性](/zh/blackbox/instrumentation/session-attributes)仍由应用设置，或从上游服务传递。[Operator 配置](https://opentelemetry.io/docs/platforms/kubernetes/operator/automatic/)
