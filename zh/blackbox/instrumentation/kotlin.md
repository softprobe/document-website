---
title: Kotlin 的 OpenTelemetry 埋点
---

# Kotlin 的 OpenTelemetry 埋点

## 配置上报

使用 OpenTelemetry Kotlin SDK 0.10.0 的常规模式。在初始化 SDK 的模块中添加此版本的 `io.opentelemetry.kotlin:core`、`implementation` 和 `exporters-otlp`。SDK API 仍处于实验阶段。[官方 SDK 配置](https://opentelemetry.io/docs/languages/kotlin/getting-started/)

配置 OTLP/HTTP protobuf 和 Blackbox 采集密钥。Exporter 使用 OTLP 基础地址，并自动添加 `/v1/traces`。[Blackbox OTLP 设置](/zh/blackbox/instrumentation/#set-the-otlp-destination)

```kotlin
val otel = createOpenTelemetry {
    serviceName = "travel-ota"
    tracerProvider {
        export {
            batchSpanProcessor(otlpHttpSpanExporter {
                endpoint = otlpBaseUrl
                headers = { mapOf("Authorization" to "Bearer $ingestionKey") }
            })
        }
    }
}
```

[Kotlin SDK Travel OTA 示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/kotlin-sdk)在已发布的 `v3.0.0-rc.5-classic-kotlin` JVM 服务中运行此 SDK。它将已存储的会话与实际浏览器流程对比，检查获准采集并脱敏的 Kotlin REST 消息体，以及关联的支付授权和出票调用。Android、iOS 和 Kotlin/JS 各有自己的运行时配置。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```kotlin
val span = tracer.startSpan("POST /api/flights/book", parentContext, SpanKind.SERVER)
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

## JVM 自动埋点

Kotlin JVM 可以使用 [Java agent](/zh/blackbox/instrumentation/java#automatic-instrumentation)。[Kotlin Travel OTA 示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/java-auto#run-the-kotlinjvm-travel-ota-service)在未预装埋点的 Spring Boot 镜像 `docker.io/softprobe/demo-ota:v3.0.0-rc.5-classic-kotlin` 中加载 OpenTelemetry Java agent 2.34.0。示例从浏览器会话开始，验证已存储的搜索、预订、订单查询、支付授权和出票记录。浏览器录制采集获准保留的请求和响应体。若要在 JVM span 上采集获准保留的 HTTP/2 消息体，请使用示例中链接的 Softprobe Java agent 与 Collector。
