---
title: Swift 的 OpenTelemetry 埋点
---

# Swift 的 OpenTelemetry 埋点

## 配置上报

添加官方 Swift API、SDK 和 `OpenTelemetryProtocolHttp` 产品。用包含 `/v1/traces` 的完整地址配置 `OtlpHttpTraceExporter(endpoint: traceURL)`，并通过批处理 span processor 在 tracer provider 上注册。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/swift/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```swift
let span = tracer.spanBuilder(spanName: "review-credit").startSpan()
defer { span.end() }
span.setAttribute(key: "session.id", value: .string(sessionID))
// Optional. These are approved, serialized JSON strings.
span.setAttribute(key: "http.request.body", value: .string(requestJSON))
span.setAttribute(key: "http.response.body", value: .string(responseJSON))
```

在 iOS 设备上使用可访问的 Collector 或应用后端，Blackbox 工作区密钥保存在该服务上。在 Mac 上运行本机应用时，Blackbox traces 地址为 `http://127.0.0.1:4318/v1/traces`。

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
