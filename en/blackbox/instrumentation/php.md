---
title: OpenTelemetry for PHP
---

# OpenTelemetry for PHP

## Set up export

Install `open-telemetry/sdk` and `open-telemetry/exporter-otlp` with Composer. Load Composer’s autoloader and enable SDK autoloading with `OTEL_PHP_AUTOLOAD_ENABLED=true` so the SDK can configure the OTLP exporter from your environment. [Official SDK guide](https://opentelemetry.io/docs/languages/php/sdk/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

For the SDK to send OTLP over HTTP, provide a PSR-18 client if your app does not already have one. For example, install `php-http/guzzle7-adapter`.

If your handler has no active span, create one with `Globals::tracerProvider()->getTracer("travel-api")->spanBuilder("validate-booking")->startSpan()` and activate it while handling the request. Detach its scope and end the span when done.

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

## Try the PHP Travel OTA session

Start with the published `v3.0.0-rc.4-classic-php` profile. It runs PHP 8.4.28 with Slim 4.16.1 and Guzzle 7.18.0. The external bundle adds OpenTelemetry PHP SDK 1.19.0, OTLP exporter 1.7.0, the PHP extension 1.5.0, and Slim and Guzzle instrumentation 1.5.1. [Published PHP profile](https://hub.docker.com/r/softprobe/demo-ota/tags?name=v3.0.0-rc.4-classic-php) · [Runnable capture recipe](https://github.com/softprobe/blackbox/tree/ec588f67ff70f9320a8f9958920804ce183708c0/examples/ingestion/php)

```text
docker.io/softprobe/demo-ota:v3.0.0-rc.4-classic-php@sha256:2aeb3f12f0f8b23ab8f1a7572b69a924a44ffbb67d69e711284a000680b6cef9
```

The session verifier follows the browser through the Slim server span and its route action to payment authorization and the separate ticket notification. It checks approved HTTP bodies, document and payment masking, and replay for search, booking, pay-and-issue, and order lookup. The same-origin gateway attaches the workspace ingestion key on the server.

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).
