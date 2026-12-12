---
title: Java 的 OpenTelemetry 埋点
---

# Java 的 OpenTelemetry 埋点

## 配置上报

添加 `opentelemetry-sdk-extension-autoconfigure` 和 `opentelemetry-exporter-otlp`。使用上面的上报配置，通过 `AutoConfiguredOpenTelemetrySdk.builder().setResultAsGlobal().build()` 初始化一次 SDK。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/java/configuration/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

添加 HTTP 埋点库，或使用 `tracer.spanBuilder("POST /api/flights/book").startSpan()` 创建 span。在 try-with-resources 块中使用 `span.makeCurrent()`，处理结束时调用 `span.end()`。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```java
import io.opentelemetry.api.trace.Span;

// Inside the request handler.
Span span = Span.current();
span.setAttribute("session.id", sessionId);
// Optional. These are approved, serialized JSON strings.
span.setAttribute("http.request.body.content", requestJson);
span.setAttribute("http.response.body.content", responseJson);
```

## 验证 Travel OTA Java SDK 会话

经典 Travel OTA 的 Java 21 版本使用 OpenTelemetry Java SDK 1.69.0 和 OTLP HTTP/protobuf 导出器。示例在外部 Spring 初始化器中配置 SDK，并使用原有网页和 Java REST 服务。按照 [Blackbox OTLP 配置](/zh/blackbox/instrumentation/#set-the-otlp-destination)设置上报。同源验证网关在服务端添加浏览器的写入凭据。[构建并验证 Java SDK 示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/java-sdk)

在示例中完成搜索、预订、支付和订单查询。验证脚本读取已保存的 span，检查浏览器和 Java 的原始父子关系、获准采集的请求与响应体、脱敏、浏览器回放，以及独立的支付授权和出票调用。

## 自动埋点 {#automatic-instrumentation}

下载官方 Java agent 并用它启动应用。在应用中添加 OpenTelemetry API 依赖，即可为 agent 创建的 span 添加属性。SDK 由 agent 配置。 [官方配置指南](https://opentelemetry.io/docs/zero-code/java/agent/getting-started/)

```bash
java -javaagent:./opentelemetry-javaagent.jar -jar app.jar
```

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
