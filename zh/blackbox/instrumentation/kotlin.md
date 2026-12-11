---
title: Kotlin 的 OpenTelemetry 埋点
---

# Kotlin 的 OpenTelemetry 埋点

## 配置上报

Kotlin Multiplatform 项目可使用仍在开发中的 OpenTelemetry Kotlin SDK。在 SDK DSL 的 `tracerProvider { export { ... } }` 内添加 `batchSpanProcessor(otlpHttpSpanExporter { })`，让 exporter 读取已配置的地址。Kotlin JVM 也可使用 [Java SDK 和 agent](/zh/blackbox/instrumentation/java)。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/kotlin/configuration/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```kotlin
val span = tracer.startSpan("review-credit")
try {
    span.setStringAttribute("session.id", sessionId)
    // Optional. These are approved, serialized JSON strings.
    span.setStringAttribute("http.request.body", requestJson)
    span.setStringAttribute("http.response.body", responseJson)
} finally {
    span.end()
}
```

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
