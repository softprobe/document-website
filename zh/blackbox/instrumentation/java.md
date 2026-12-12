---
title: Java 的 OpenTelemetry 埋点
---

# Java 的 OpenTelemetry 埋点

## 配置上报

添加 `opentelemetry-sdk-extension-autoconfigure` 和 `opentelemetry-exporter-otlp`。使用上面的上报配置，通过 `AutoConfiguredOpenTelemetrySdk.builder().setResultAsGlobal().build()` 初始化一次 SDK。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/java/configuration/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

添加 HTTP 埋点库，或使用 `tracer.spanBuilder("review-credit").startSpan()` 创建 span。在 try-with-resources 块中使用 `span.makeCurrent()`，处理结束时调用 `span.end()`。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```java
import io.opentelemetry.api.trace.Span;

// Inside the request handler.
Span span = Span.current();
span.setAttribute("session.id", sessionId);
// Optional. These are approved, serialized JSON strings.
span.setAttribute("http.request.body", requestJson);
span.setAttribute("http.response.body", responseJson);
```

## 自动埋点 {#automatic-instrumentation}

下载官方 Java agent 并用它启动应用。在应用中添加 OpenTelemetry API 依赖，即可为 agent 创建的 span 添加属性。SDK 由 agent 配置。 [官方配置指南](https://opentelemetry.io/docs/zero-code/java/agent/getting-started/)

```bash
java -javaagent:./opentelemetry-javaagent.jar -jar app.jar
```

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
