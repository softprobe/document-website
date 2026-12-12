---
title: 为应用接入埋点
---

# 为应用接入埋点

应用有两种接入方式。两种方式都通过 OTLP 将 OpenTelemetry 数据发送给 Blackbox。

1. **[使用 OpenTelemetry](#use-opentelemetry)。** 沿用现有 SDK 或 Collector，也可以从对应语言的官方 SDK 或自动埋点开始。
2. **[使用 Softprobe SDK 或集成](#browser-and-ai-frameworks)。** 在 OpenTelemetry 的基础上接入浏览器回放和 AI 框架专用采集，或记录自定义 Agent 与模型观测。

## 使用 OpenTelemetry {#use-opentelemetry}

- **已经在上报 trace？** 可以[直接上报 OTLP](/zh/blackbox/how-to/send-otlp-directly)，或[在现有 Collector 中添加 Blackbox](/zh/blackbox/how-to/send-otlp-with-collector)。
- **要接入 SDK 或运行时 Agent？** 从下方选择应用语言。各指南演示如何设置会话 ID 和可选消息体。
- **要采集已运行的 Linux 服务？** 使用 [OpenTelemetry eBPF Instrumentation（OBI）](/zh/blackbox/instrumentation/obi)。

### 官方语言 SDK {#language-guides}

这些指南覆盖 OpenTelemetry 官方语言 SDK。有零代码方案的语言也提供相应的 Blackbox 接入示例。[OpenTelemetry 各语言支持状态](https://opentelemetry.io/docs/languages/#status-and-releases)

| 语言 | 埋点方式 |
| --- | --- |
| [Node.js](/zh/blackbox/instrumentation/javascript) | OpenTelemetry SDK · [自动埋点](/zh/blackbox/instrumentation/javascript#automatic-instrumentation) |
| [Python](/zh/blackbox/instrumentation/python) | OpenTelemetry SDK · [自动埋点](/zh/blackbox/instrumentation/python#automatic-instrumentation) |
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

## 使用 Softprobe SDK 或集成 {#browser-and-ai-frameworks}

| 采集内容 | 集成 |
| --- | --- |
| AI 框架中的模型调用与工具调用 | [Vercel AI](/zh/blackbox/vercel-ai-sdk)、[LangChain 与 LangGraph](/zh/blackbox/langchain) |
| 编码 Agent 会话 | [OpenCode](/zh/blackbox/opencode)、[Pi（英文）](/en/blackbox/pi) |
| 自定义 Agent 步骤、模型生成与工具调用 | [Node.js SDK](/zh/blackbox/reference/tracing)、[Python SDK（英文）](/en/blackbox/reference/softprobe-py) |
| DOM 回放与浏览器请求 | [浏览器录制](/zh/blackbox/reference/web-record) |

## 串联会话

同一个应用可以组合使用两种方式。例如，前端接入 Softprobe 浏览器录制，后端使用 OpenTelemetry。透传 trace 上下文，并在同一用户旅程的各次请求中复用会话 ID，就能在 Explorer 里查看完整过程。[会话 ID 和可选消息体](/zh/blackbox/instrumentation/session-attributes)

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
