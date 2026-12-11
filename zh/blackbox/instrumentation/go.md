---
title: Go 的 OpenTelemetry 埋点
---

# Go 的 OpenTelemetry 埋点

## 配置上报

使用 `go.opentelemetry.io/otel/exporters/otlp/otlptrace/otlptracehttp` 中的 `otlptracehttp.New(ctx)`。调用 `sdktrace.WithBatcher` 把 exporter 安装到 `sdktrace.TracerProvider`。使用 `otelhttp.NewHandler` 等 HTTP 中间件为请求创建服务端 span。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/go/exporters/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```go
import (
    "go.opentelemetry.io/otel/attribute"
    "go.opentelemetry.io/otel/trace"
)

// Inside a handler that already has a span in its context.
span := trace.SpanFromContext(r.Context())
span.SetAttributes(attribute.String("session.id", sessionID))
// Optional. These are approved, serialized JSON strings.
span.SetAttributes(
    attribute.String("http.request.body", requestJSON),
    attribute.String("http.response.body", responseJSON),
)
```

## 自动埋点 {#automatic-instrumentation}

可选择 [OBI](/zh/blackbox/instrumentation/obi) 附加到正在运行的 Linux 二进制文件。如果能控制构建，安装实验性的编译期工具 `otelc`，在 Go 模块中构建，并使用上面的上报配置运行产物。如果自动埋点在请求上下文中创建了入站 span，就可以使用上面的代码添加属性。 [官方配置指南](https://opentelemetry.io/docs/zero-code/go/choosing-auto-instrumentation/)

```bash
otelc go build -o travel-api .
./travel-api
```

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
