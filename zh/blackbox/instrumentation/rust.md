---
title: Rust 的 OpenTelemetry 埋点
---

# Rust 的 OpenTelemetry 埋点

## 配置上报

在 `opentelemetry-otlp` 中启用 traces 和 HTTP/protobuf。使用 `opentelemetry_otlp::SpanExporter::builder().with_http().build()?` 创建 exporter，并在 `SdkTracerProvider` 上注册。为资源设置服务名，退出时关闭 provider，确保批处理的 span 已发送。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/rust/exporters/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```rust
use opentelemetry::{trace::Span, KeyValue};

// Use an active or newly started span.
span.set_attribute(KeyValue::new("session.id", session_id.to_owned()));
// Optional. These are approved, serialized JSON strings.
span.set_attribute(KeyValue::new("http.request.body", request_json.to_owned()));
span.set_attribute(KeyValue::new("http.response.body", response_json.to_owned()));
```

上游 Rust trace SDK 处于 Beta 阶段。对于受支持的 Linux 服务，也可以使用 [OBI](/zh/blackbox/instrumentation/obi)。

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
