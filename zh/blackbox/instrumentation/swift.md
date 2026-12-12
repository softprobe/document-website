---
title: Swift 的 OpenTelemetry 埋点
---

# Swift 的 OpenTelemetry 埋点

## 配置上报

添加 `opentelemetry-swift-core` 的 `OpenTelemetryApi` 和 `OpenTelemetrySdk` 产品，以及 `opentelemetry-swift` 的 `OpenTelemetryProtocolExporterHTTP` 产品。导入 `OpenTelemetryProtocolExporterHttp` 模块。用包含 `/v1/traces` 的完整地址配置 `OtlpHttpTraceExporter(endpoint: traceURL)`，并通过批处理 span processor 在 tracer provider 上注册。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/swift/)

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

## 验证原生 Swift 旅行客户端

使用 [Swift 采集示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/swift)运行 [demo-ota 原生 Swift API 客户端](https://github.com/softprobe/demo-ota/tree/9977503a1657afa7c36ed20db48829eb73fd49ec/apps/mobile/native-ios)和同版本发布的经典 Java 服务 `docker.io/softprobe/demo-ota:v3.0.0-rc.4-classic@sha256:e9a5886eb20f1ad5a3bbfc30ce32941e39a0303d1462725b24f485db99bd633d`。示例使用 Swift 6.4.2 和 OpenTelemetry Swift 2.6.0。本地 Collector 接收 Swift 客户端的 OTLP/HTTP 数据，并在转发请求上附加工作区凭证。

示例通过真实 Swift 客户端完成搜索、预订、支付和订单查询。在 Explorer 中回读已提交的 Swift 和 Java span，检查获准采集的消息体、脱敏、授权和出票。该示例验证 Linux 上的客户端传输和 trace 采集。验证 SwiftUI 流程和 Apple 平台的 URLSession 自动埋点需要在 Apple 运行环境中连接真实演示后端。OpenTelemetry 目前将 Swift HTTP exporter 标为实验性。[Swift SDK 状态](https://github.com/open-telemetry/opentelemetry-swift/tree/2.6.0#current-status)

[固定版本的演示及会话证据](https://github.com/softprobe/dev/issues/608)
