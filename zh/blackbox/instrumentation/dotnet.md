---
title: .NET 的 OpenTelemetry 埋点
---

# .NET 的 OpenTelemetry 埋点

## 配置上报

安装 `OpenTelemetry.Exporter.OpenTelemetryProtocol` 并在 tracer provider 上调用 `AddOtlpExporter()`。ASP.NET Core 应用可在该 provider 上注册 `AddAspNetCoreInstrumentation()`，为每次请求创建服务端 activity。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/dotnet/exporters/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

.NET 的 `AddOtlpExporter()` 读取通用 exporter 环境变量。仅向本机上报 trace 时，设置以下基础地址。托管云使用基础地址 `https://explorer.softprobe.ai/api/thelake`，并在通用的 `OTEL_EXPORTER_OTLP_HEADERS` 中设置工作区密钥。[Exporter 环境变量](https://github.com/open-telemetry/opentelemetry-dotnet/tree/main/src/OpenTelemetry.Exporter.OpenTelemetryProtocol#configuration)

```bash
export OTEL_EXPORTER_OTLP_ENDPOINT=http://127.0.0.1:4318
export OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf
```

对于控制台应用或后台服务，用 `AddSource("travel-api")` 注册 `ActivitySource`，再用 `using var activity = source.StartActivity("review-credit");` 创建 activity。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```csharp
using System.Diagnostics;

// Inside the request handler.
var activity = Activity.Current;
activity?.SetTag("session.id", sessionId);
// Optional. These are approved, serialized JSON strings.
activity?.SetTag("http.request.body", requestJson);
activity?.SetTag("http.response.body", responseJson);
```

## 自动埋点 {#automatic-instrumentation}

安装官方 .NET 自动埋点。Linux 下先加载其启动脚本，再启动应用。在 ASP.NET Core 请求中使用同样的 `Activity.Current` 代码。如果创建了自己的 `ActivitySource`，用 `OTEL_DOTNET_AUTO_TRACES_ADDITIONAL_SOURCES` 注册。 [官方配置指南](https://opentelemetry.io/docs/zero-code/dotnet/)

```bash
. "$HOME/.otel-dotnet-auto/instrument.sh"
dotnet App.dll
```

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
