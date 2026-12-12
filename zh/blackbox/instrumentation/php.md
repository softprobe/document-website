---
title: PHP 的 OpenTelemetry 埋点
---

# PHP 的 OpenTelemetry 埋点

## 配置上报

通过 Composer 安装 `open-telemetry/sdk` 和 `open-telemetry/exporter-otlp`。加载 Composer autoloader 并配置 `OTEL_PHP_AUTOLOAD_ENABLED=true`，让 SDK 根据环境变量配置 OTLP exporter。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/php/sdk/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

通过 HTTP 上报 OTLP 需要 PSR-18 客户端。如果应用还没有，可以安装 `php-http/guzzle7-adapter`。

如果请求处理函数没有当前 span，可用 `Globals::tracerProvider()->getTracer("travel-api")->spanBuilder("review-credit")->startSpan()` 创建 span，在处理请求期间激活它，结束时解除作用域并关闭 span。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```php
use OpenTelemetry\API\Trace\Span;

// Inside the request handler.
$span = Span::getCurrent();
$span->setAttribute('session.id', $sessionId);
// Optional. These are approved, serialized JSON strings.
$span->setAttribute('http.request.body', $requestJson);
$span->setAttribute('http.response.body', $responseJson);
```

## 自动埋点 {#automatic-instrumentation}

安装 OpenTelemetry PHP 扩展和框架对应的埋点包。使用 Slim 时，添加 `open-telemetry/opentelemetry-auto-slim`，然后启用 SDK 自动加载并运行应用。 [官方配置指南](https://opentelemetry.io/docs/zero-code/php/auto/)

```bash
OTEL_PHP_AUTOLOAD_ENABLED=true php app.php
```

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
