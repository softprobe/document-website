---
title: C++ 的 OpenTelemetry 埋点
---

# C++ 的 OpenTelemetry 埋点

## 配置上报

构建 OpenTelemetry C++ 时启用 OTLP/HTTP exporter（`WITH_OTLP_HTTP=ON`）。用 `OtlpHttpExporterFactory::Create(OtlpHttpExporterOptions{})` 创建 exporter，并注册到 tracer provider。默认 exporter 配置读取 OTLP 环境变量。如果在代码中构造资源，请设置 `service.name`。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/cpp/exporters/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

如需创建 span，请调用 `tracer->StartSpan("review-credit")`，并在处理请求期间通过 `tracer->WithActiveSpan(span)` 使其成为当前 span。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```cpp
#include <opentelemetry/trace/provider.h>

// Inside the request scope with an active OpenTelemetry span.
auto tracer = opentelemetry::trace::Provider::GetTracerProvider()
                  ->GetTracer("travel-api");
auto span = tracer->GetCurrentSpan();
span->SetAttribute("session.id", session_id);
// Optional. These are approved, serialized JSON strings.
span->SetAttribute("http.request.body", request_json);
span->SetAttribute("http.response.body", response_json);
```

如果希望在不修改源代码的情况下观测 Linux 上受支持的 C++ 服务，请使用 [OBI](/zh/blackbox/instrumentation/obi)。

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。

## 运行 Travel OTA 示例 {#run-the-travel-ota-example}

使用 Debian 的 OpenTelemetry C++ SDK 软件包 `1.19.0-3` 构建 demo-ota v3.0.0 的 C++ REST 版本，通过 OTLP/HTTP protobuf 上报。将 `flavor` 设为 `cpp`，并使用合成的预订数据。[可运行的 C++ 示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/rest-sdk#build-and-verify-the-session)

浏览器会完成搜索、预订、付款、出票和订单查询。C++ 后端读取浏览器传入的 W3C 追踪上下文和会话 baggage，并将它们传给下游 HTTP 服务。验证脚本会在同一个已存储的会话中检查浏览器与 REST span、脱敏后的 JSON 请求和响应、支付授权和出票通知。
