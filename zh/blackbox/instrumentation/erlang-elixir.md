---
title: Erlang / Elixir 的 OpenTelemetry 埋点
---

# Erlang / Elixir 的 OpenTelemetry 埋点

## 配置上报

在 release 中加入 `opentelemetry_api`、`opentelemetry` 和 `opentelemetry_exporter`。将 traces exporter 配置为 `otlp`，传输方式设为 `http_protobuf`。在 Elixir 中用 `config :opentelemetry, traces_exporter: :otlp` 和 `config :opentelemetry_exporter, otlp_protocol: :http_protobuf`，在 Erlang 中将对应设置写入 `sys.config`。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/erlang/exporters/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

在 Elixir 中如果需要为应用逻辑创建 span，可使用 `Tracer.with_span "POST /api/flights/book" do ... end` 并在块内设置属性。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```elixir
require OpenTelemetry.Tracer, as: Tracer

Tracer.set_attributes(%{
  "session.id" => session_id,
  "http.request.body.content" => request_json,
  "http.response.body.content" => response_json
})
```

Erlang 模块引入 `opentelemetry_api/include/otel_tracer.hrl` 后，可以调用 `?set_attributes(#{<<"session.id">> => SessionId})`。可选消息体使用相同的键。两种写法都作用于请求进程中的当前 span。

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。

## 验证 Travel OTA 会话

Travel OTA 的经典 Elixir 版本使用 Elixir 1.19.7 和 Erlang/OTP 28 运行 REST 服务。独立的采集配置固定使用 OpenTelemetry API 1.5.0、SDK 1.7.0 和 OTLP 导出器 1.11.0。构建时设置 `BEAM_API=elixir` 使用 Elixir tracer，或设置 `BEAM_API=erlang` 使用 Erlang 的 span 和属性宏。两个版本使用同一个经典网页和 REST 应用。[构建并验证两个示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/beam)

设置 `OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf`，并将 `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` 指向包含 `/v1/traces` 的端点。使用此版本的 BEAM 导出器时，在服务端设置 `OTEL_EXPORTER_OTLP_HEADERS="Authorization=Bearer $INGESTION_KEY"`，在 `Bearer` 后保留一个实际空格。浏览器通过同源网关发送 OTLP，由网关添加写入凭据。

完成搜索、预订、支付与订单查询。验证脚本检查浏览器到 REST 服务的原始链路、获准采集的请求和响应体、卡号和证件号掩码、浏览器回放，以及独立的支付授权和出票记录。服务端采集仅覆盖获准的业务路由和本地沙箱调用。
