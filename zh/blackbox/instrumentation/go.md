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

## 运行 Travel OTA SDK 示例

[Go REST 示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/rest-sdk#go)使用 Go `1.26.12`、OpenTelemetry `1.48.0` 和 `otelhttp` `0.73.0`。示例在业务处理程序将请求映射为 Go 结构体之前，从 HTTP 边界读取允许采集的 JSON。这样可以保留原始字段名，并对需要脱敏的字段在导出前进行遮蔽。

共享验证器检查搜索、预订、付款、出票和订单查询的浏览器与 REST span 的父子关系。验证器会将已存储的 HTTP 消息体与实际合成预订进行核对，并验证浏览器回放。

## 自动埋点 {#automatic-instrumentation}

可使用 [OBI](/zh/blackbox/instrumentation/obi) 附加到正在运行的 Linux 二进制文件。如果能控制构建，可使用 OpenTelemetry 的编译期工具 `otelc`。该工具从 v1.0.0 起已稳定。[OpenTelemetry 编译期埋点指南](https://opentelemetry.io/docs/zero-code/go/compile-time/)

本示例使用 Travel OTA v3.0.0 的经典浏览器界面和[替换用 Go REST 后端](https://github.com/softprobe/demo-ota/tree/85a04ba46ce0343c64af4e1813ad49deb78cb0a6/services/travel-ota-go)，已在 Go 1.26.12 和 `otelc` v1.1.0 上验证。将 Go 的二进制文件目录加入 PATH，安装工具，然后在 `services/travel-ota-go` 模块的可写副本中构建。`otelc` 可能会更新副本中的 Go 版本和依赖。

```bash
go install go.opentelemetry.io/otelc/tool/cmd/otelc@v1.1.0
CGO_ENABLED=0 otelc go build -o travel-ota .
```

用构建产物运行 Go REST 服务，保留经典浏览器界面以及支付和通知沙箱。按 [Blackbox OTLP 设置](/zh/blackbox/instrumentation/#set-the-otlp-destination)配置 Go 服务能访问的上报地址。设置 `OTEL_SERVICE_NAME=travel-ota` 和 `OTEL_PROPAGATORS=tracecontext,baggage`。本示例只上报链路，因此设置 `OTEL_METRICS_EXPORTER=none` 和 `OTEL_LOGS_EXPORTER=none`。

启用[浏览器录制](/zh/blackbox/reference/web-record)后，搜索航班、预订、支付、出票并查询订单。在 [Explorer](/zh/blackbox/how-to/confirm-first-session) 中确认 Go 服务端 span 与浏览器请求关联，并使用相同的会话 ID。打开支付 trace，检查 Go 发起的支付授权和出票调用。经典浏览器采集配置范围内的请求及响应消息体，并遮盖支付敏感字段。Go 的 `net/http` 自动埋点采集路由和状态码。如需在 Go span 中保留获准采集的消息体，请使用上文的可选属性。
