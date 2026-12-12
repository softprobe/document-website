---
title: Python 埋点
---

# Python

通过 OTLP 将 Python 服务和 Agent 的 trace 发送给 Blackbox。

| 应用场景 | 接入方式 |
| --- | --- |
| 已经在发送 OpenTelemetry 数据 | [在现有 Collector 中添加 Blackbox](/zh/blackbox/how-to/send-otlp-with-collector)，或[直接发送 OTLP](/zh/blackbox/how-to/send-otlp-directly)。 |
| 需要标准的服务端和库调用 trace | 使用 [OpenTelemetry SDK](#set-up-export) 或[自动埋点](#automatic-instrumentation)。 |
| 需要自定义 AI 观测或 OpenAI 包装器 | 使用 [`softprobe` Python SDK](/zh/blackbox/reference/softprobe-py)。 |
| 使用 LangChain 或 LangGraph | 参考 [LangChain 与 LangGraph 指南](/zh/blackbox/langchain)。 |

## 配置上报 {#set-up-export}

安装 `opentelemetry-sdk` 和 `opentelemetry-exporter-otlp-proto-http`。应用启动时，用 `trace.set_tracer_provider` 注册一个 `TracerProvider`，并使用 SDK 和 HTTP exporter 添加 `BatchSpanProcessor(OTLPSpanExporter())`。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/python/exporters/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

如果当前没有 span，请用 `with trace.get_tracer("travel-api").start_as_current_span("review-credit"):` 包裹请求处理函数。

[Travel OTA Python LangGraph 示例](/zh/blackbox/langchain#run-python-openllmetry) 使用标准 HTTP/Protobuf 导出器，并通过 OpenLLMetry 记录模型和工具 Span。按该示例完成搜索、预订、支付授权和出票。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```python
from opentelemetry import trace

span = trace.get_current_span()
span.set_attribute("session.id", session_id)
# Optional. These are approved, serialized JSON strings.
span.set_attribute("http.request.body", request_json)
span.set_attribute("http.response.body", response_json)
```

## 自动埋点 {#automatic-instrumentation}

在应用运行环境中安装 `opentelemetry-distro` 和 `opentelemetry-exporter-otlp-proto-http`。运行 bootstrap 安装与各库对应的自动埋点。由启动器安装 SDK 后，可直接在请求处理函数中使用上面的代码。 [官方配置指南](https://opentelemetry.io/docs/zero-code/python/)

```bash
opentelemetry-bootstrap -a install
opentelemetry-instrument python app.py
```

启动器会采集 HTTP 和库调用遥测。在 demo-ota v3.0.0 的 Python Agent 服务中，启动器采集到了请求和 HTTPX 元数据。仅使用启动器的演示运行缺少审核和支付的服务端 span 关联。使用上面的处理函数代码附加已获准采集的 HTTP 消息体，使用 [Travel OTA Agent 采集配置](/zh/blackbox/end-to-end-session-tracing#build-the-capture-fixes-for-v3-0-0)采集模型消息和工具结果。

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
