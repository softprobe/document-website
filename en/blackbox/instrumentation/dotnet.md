---
title: OpenTelemetry for .NET
---

# OpenTelemetry for .NET

## Set up export

Install `OpenTelemetry.Exporter.OpenTelemetryProtocol` and add `AddOtlpExporter()` to your tracer provider. In ASP.NET Core, register `AddAspNetCoreInstrumentation()` with that provider to get a server activity for each request. [Official SDK guide](https://opentelemetry.io/docs/languages/dotnet/exporters/)

Use the [Blackbox OTLP settings](/en/blackbox/instrumentation/#set-the-otlp-destination) for the target service. You can export to Blackbox directly or point the exporter at a Collector that forwards to Blackbox.

The .NET `AddOtlpExporter()` reads the generic exporter environment variables. For a local traces-only exporter, set the base endpoint below. For Managed Cloud, use the base URL `https://explorer.softprobe.ai/api/thelake` and the generic `OTEL_EXPORTER_OTLP_HEADERS` with the workspace key. [Exporter environment variables](https://github.com/open-telemetry/opentelemetry-dotnet/tree/main/src/OpenTelemetry.Exporter.OpenTelemetryProtocol#configuration)

```bash
export OTEL_EXPORTER_OTLP_ENDPOINT=http://127.0.0.1:4318
export OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf
```

For a console app or worker, register an `ActivitySource` with `AddSource("travel-api")` and start the activity with `using var activity = source.StartActivity("review-credit");`.

## Attach the session ID and optional bodies

Use the app’s session or conversation ID inside a request after it becomes available. If you are starting your own span, set the attributes before it ends. Only set the optional body attributes when the application has collected and approved those payloads. [Session and payload format](/en/blackbox/instrumentation/session-attributes)

```csharp
using System.Diagnostics;

// Inside the request handler.
var activity = Activity.Current;
activity?.SetTag("session.id", sessionId);
// Optional. These are approved, serialized JSON strings.
activity?.SetTag("http.request.body", requestJson);
activity?.SetTag("http.response.body", responseJson);
```

## Automatic instrumentation {#automatic-instrumentation}

Install the official .NET automatic instrumentation. On Linux, load its startup script before launching the app. Use the same `Activity.Current` code inside an ASP.NET Core request. Register any custom `ActivitySource` with `OTEL_DOTNET_AUTO_TRACES_ADDITIONAL_SOURCES`. [Official setup instructions](https://opentelemetry.io/docs/zero-code/dotnet/)

```bash
. "$HOME/.otel-dotnet-auto/instrument.sh"
dotnet App.dll
```

Run an app action and [check the session in Explorer](/en/blackbox/how-to/confirm-first-session).

## Verify the ASP.NET Core travel session

Use the published classic ASP.NET Core profile of demo-ota v3.0.0. It uses the existing browser, airline API and payment sandbox. Build the separate [Blackbox capture example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/dotnet) using the matching demo-ota source revision. [Demo-ota source for this image](https://github.com/softprobe/demo-ota/tree/9977503a1657afa7c36ed20db48829eb73fd49ec)

```sh
DEMO_IMAGE=docker.io/softprobe/demo-ota:v3.0.0-rc.4-classic-dotnet@sha256:236ad523c50a1906db2e70d0b20d04d45c4083bc38789fed829c521e359f1ffd
```

The example uses ASP.NET Core 10.0.16, OpenTelemetry .NET SDK 1.21.0 and the official automatic instrumentation 1.20.0. The stock automatic launcher gives the four REST operations their standard HTTP spans. Use the example's approved body annotations to capture masked JSON on both the SDK and automatic launch paths. Read back the committed session in Explorer to confirm search, booking, payment, ticket issuance and order lookup together.

[Verified sessions and span evidence](https://github.com/softprobe/dev/issues/595)
