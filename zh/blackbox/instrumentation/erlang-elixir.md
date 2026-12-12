---
title: Erlang / Elixir 的 OpenTelemetry 埋点
---

# Erlang / Elixir 的 OpenTelemetry 埋点

## 配置上报

在 release 中加入 `opentelemetry_api`、`opentelemetry` 和 `opentelemetry_exporter`。将 traces exporter 配置为 `otlp`，传输方式设为 `http_protobuf`。在 Elixir 中用 `config :opentelemetry, traces_exporter: :otlp` 和 `config :opentelemetry_exporter, otlp_protocol: :http_protobuf`，在 Erlang 中将对应设置写入 `sys.config`。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/erlang/exporters/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

在 Elixir 中如果需要为应用逻辑创建 span，可使用 `Tracer.with_span "review-credit" do ... end` 并在块内设置属性。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```elixir
require OpenTelemetry.Tracer, as: Tracer

Tracer.set_attributes([
  {:"session.id", session_id},
  {:"http.request.body", request_json},
  {:"http.response.body", response_json}
])
```

Erlang 模块引入 `opentelemetry_api/include/otel_tracer.hrl` 后，可以调用 `?set_attributes([{'session.id', SessionId}])`。可选消息体使用相同的键。两种写法都作用于请求进程中的当前 span。

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
