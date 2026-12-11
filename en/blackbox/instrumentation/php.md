---
title: OpenTelemetry for PHP
---

# OpenTelemetry for PHP

## Set up export

Install `open-telemetry/sdk` and `open-telemetry/exporter-otlp` with Composer. Load Composer’s autoloader and enable SDK autoloading with `OTEL_PHP_AUTOLOAD_ENABLED=true` so the SDK can configure the OTLP exporter from your environment. [Official SDK guide](https://opentelemetry.io/docs/languages/php/sdk/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

For the SDK to send OTLP over HTTP, provide a PSR-18 client if your app does not already have one. For example, install `php-http/guzzle7-adapter`.

If your handler has no active span, create one with `Globals::tracerProvider()->getTracer("travel-api")->spanBuilder("review-credit")->startSpan()` and activate it while handling the request. Detach its scope and end the span when done.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```php
use OpenTelemetry\API\Trace\Span;

// Inside the request handler.
$span = Span::getCurrent();
$span->setAttribute('session.id', $sessionId);
// Optional. These are approved, serialized JSON strings.
$span->setAttribute('http.request.body', $requestJson);
$span->setAttribute('http.response.body', $responseJson);
```

## Automatic instrumentation {#automatic-instrumentation}

Install the OpenTelemetry PHP extension and the instrumentation package for your framework. For Slim, add `open-telemetry/opentelemetry-auto-slim`. Then run the app with SDK autoloading enabled. [Official setup instructions](https://opentelemetry.io/docs/zero-code/php/auto/)

```bash
OTEL_PHP_AUTOLOAD_ENABLED=true php app.php
```

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
