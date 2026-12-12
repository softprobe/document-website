---
title: "@softprobe/react-native"
---

# `@softprobe/react-native`

> Reference for existing integrations using [version 0.2.12](https://www.npmjs.com/package/@softprobe/react-native/v/0.2.12). For current Blackbox browser capture and replay, follow the [browser SDK guide](/en/blackbox/reference/web-record).

OpenTelemetry JS extensions on `@opentelemetry/api` and `@opentelemetry/sdk-trace-base` for React Native and Expo applications. Stamps `sp.session.id` and `session.id` onto spans, propagates W3C `traceparent` and `baggage` (`sp.session.id`) headers on `fetch`, and records `softprobe.ui.action` (`sp-ui-action-1`, `captureSource: "otel_sdk"`) spans with secret-slot redaction. For setup steps, see [How to test iOS and Android apps](/en/ui-testing/mobile#path-2-react-native).

```bash
npm install @softprobe/react-native@0.2.12 @opentelemetry/api @opentelemetry/sdk-trace-base
```

## `installSoftprobeReactNative(options)` and `initSoftprobeReactNative(options)`

- `installSoftprobeReactNative(options: InstallSoftprobeReactNativeOptions): SoftprobeReactNativeHandle` attaches `SoftprobeMobileSpanProcessor`, `fetch` propagation, and `ReactNativeActionRecorder` onto an existing `MutableTracerProvider` such as `BasicTracerProvider`.
- `initSoftprobeReactNative(options: InitSoftprobeReactNativeOptions): SoftprobeReactNativeHandle` constructs a `BasicTracerProvider` with `SoftprobeMobileSpanProcessor` and `FetchOtlpJsonSpanExporter` when `options.tracerProvider` is omitted, then calls `installSoftprobeReactNative`.

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `platform` | `"ios" \| "android"` | Required | Mobile OS written to `sp.platform` and `sp.ui.action.platform` |
| `tracerProvider` | `MutableTracerProvider` | Required in `installSoftprobeReactNative`; created in `initSoftprobeReactNative` | OpenTelemetry `TracerProvider` receiving `SoftprobeMobileSpanProcessor` |
| `endpoint` | `string` | `undefined` | Base OTLP HTTP URL for `initSoftprobeReactNative`. Appends `/v1/traces` when `tracesEndpoint` is omitted. |
| `tracesEndpoint` | `string` | Production traces URL | Full OTLP HTTP JSON traces URL for `initSoftprobeReactNative` |
| `ingestionKey` | `string` | `undefined` | Sent as `Authorization: Bearer <ingestionKey>` by `FetchOtlpJsonSpanExporter` |
| `headers` | `Readonly<Record<string, string>>` | `{}` | Extra HTTP headers sent on OTLP exports in `initSoftprobeReactNative` |
| `exportTimeoutMillis` | `number` | `10000` | OTLP HTTP export timeout in milliseconds |
| `batchExport` | `boolean` | `false` | Uses `BatchSpanProcessor` when `true` and `SimpleSpanProcessor` when `false` |
| `registerGlobalTracerProvider` | `boolean` | `false` | Calls `provider.register()` when `initSoftprobeReactNative` creates the provider |
| `serviceName` | `string` | `undefined` | OpenTelemetry `service.name` resource and span attribute |
| `sessionId` | `string` | Resolved from `launchArguments` or generated | Explicit printable-ASCII `MobileSessionId` (`1..128` characters) |
| `launchArguments` | `Readonly<Record<string, unknown>> \| readonly string[]` | `undefined` | Extracts test session overrides from `sp_session_id`, `spSessionId`, `-spSessionId`, or `--sp-session-id` |
| `resourceAttributes` | `Readonly<Record<string, string \| number \| boolean>>` | `{}` | Additional OpenTelemetry resource attributes |
| `apiOrigins` | `readonly string[]` | All HTTP and HTTPS origins | Origins eligible for `traceparent` and `baggage` header injection |
| `baseOrigin` | `string` | `undefined` | Base origin used to resolve relative `fetch` request URLs |
| `ignoreUrls` | `readonly (string \| RegExp)[]` | `[tracesUrl]` | URLs excluded from `fetch` instrumentation |
| `httpBodyCapture` | `boolean \| HttpBodyCaptureOptions` | `false` | Captures sanitized JSON request and response bodies up to `maxBodyBytes` |
| `redactJsonPaths` | `readonly string[]` | `undefined` | JSONPath expressions replaced with `[REDACTED]` in captured HTTP bodies |
| `initialRoute` | `string` | `"/"` | Initial navigation route recorded on `softprobe.ui.action` spans |
| `inputCapture` | `"masked" \| "secrets-only" \| "unmasked"` | `"secrets-only"` | Redacts secure fields and `secretSlots` into `{ kind: "secret", slot }` under `"secrets-only"` |
| `secretSlots` | `Readonly<Record<string, string>>` | `undefined` | Maps `testId`, `accessibilityId`, `name`, or `label` to secret slot identifiers |
| `quietMs` | `number` | `40` | Quiet window in milliseconds after in-flight HTTP calls finish before settling an action |
| `maxSettleMs` | `number` | `15000` | Maximum action settle duration in milliseconds |
| `instrumentGlobalFetch` | `boolean` | `true` | Patches `globalThis.fetch` (or `fetchTarget.fetch`) when `true` |

## `SoftprobeReactNativeHandle` and building-block exports

`installSoftprobeReactNative` and `initSoftprobeReactNative` return a `SoftprobeReactNativeHandle`:

- `sessionId`, `getSessionId()`, and `setSessionId(nextSessionId)` inspect or rotate the active `MobileSessionId`.
- `actions` (`ReactNativeActionRecorder`) exposes `onNavigationRouteChange(routeNameOrPath, paramsOrOptions?)`, `recordTap(target, pointOrOptions?)`, `recordFill(target, rawValue, options?)`, `recordLongPress(target, options?)`, `recordSwipe(direction, target?, distanceRatio?, options?)`, `recordBack(options?)`, `recordDismissKeyboard(options?)`, `recordEndAnchors(anchors)`, `recordGoneAnchors(anchors)`, `flush()`, `waitForIdle()`, and `shutdown()`.
- `fetch` exposes the instrumented `fetch` implementation, and `flush()`, `shutdown()`, and `uninstall()` manage lifecycle teardown.
- Additional exports include `SoftprobeMobileSpanProcessor`, `FetchOtlpJsonSpanExporter`, `instrumentReactNativeFetch`, `createReactNativeActionRecorder`, `resolveMobileSessionId`, and `extractLaunchArgumentSessionId`.
