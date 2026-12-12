---
title: Ruby 的 OpenTelemetry 埋点
---

# Ruby 的 OpenTelemetry 埋点

## 配置上报

安装并加载 `opentelemetry-sdk` 和 `opentelemetry-exporter-otlp` gem（`opentelemetry/sdk` 和 `opentelemetry/exporter/otlp`），然后在启动时调用 `OpenTelemetry::SDK.configure`。如需自动埋点 Rack 和其他受支持的库，安装并加载 `opentelemetry-instrumentation-all`，在同一个配置块中调用 `config.use_all`。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/ruby/getting-started/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

## 体验 Ruby Travel OTA 会话

使用已发布的 `v3.0.0-rc.3-classic-ruby` 配置，其中包含 Ruby 3.4.13 和 Rack 3.2.9。构建外置采集包，然后运行已写入会话的验证脚本。采集包固定使用 OpenTelemetry Ruby SDK 1.14.0、OTLP exporter 0.37.1、Rack 埋点 0.32.0 和 Net::HTTP 埋点 0.30.0。[已发布的 Ruby 配置](https://hub.docker.com/r/softprobe/demo-ota/tags?name=v3.0.0-rc.3-classic-ruby) · [可运行的采集示例](https://github.com/softprobe/blackbox/tree/ff2fe8a657cd32d914700245bdfb39892604d7f5/examples/ingestion/ruby)

验证结果将浏览器、Rack 服务、独立的支付授权和出票通知调用关联到同一个会话。搜索、预订、支付出票和订单查询均保留经批准的 HTTP 消息体和浏览器回放。Rack 采集会遮盖证件号码、银行卡号和 CVV。浏览器通过同源网关上报，由网关在服务端添加工作区上报密钥。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```ruby
span = OpenTelemetry::Trace.current_span
span.set_attribute("session.id", session_id)
# Optional. These are approved, serialized JSON strings.
span.set_attribute("http.request.body", request_json)
span.set_attribute("http.response.body", response_json)
```

也可通过 `tracer.in_span("validate-booking") { |span| ... }` 创建应用 span。在当前请求上下文中运行此代码，可关联服务端请求和后续操作。

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
