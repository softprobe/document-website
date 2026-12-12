---
title: "@softprobe/e2e"
---

# `@softprobe/e2e`

> Reference for existing integrations using [version 0.2.12](https://www.npmjs.com/package/@softprobe/e2e/v/0.2.12). For current Blackbox browser capture and replay, follow the [browser SDK guide](/en/blackbox/reference/web-record).

Full-stack UI testing SDK for `@playwright/test`, web `e2e`, and mobile `@softprobe/e2e/mobile` on Node.js 22.13 or newer. Correlates client requests through W3C `traceparent` and `baggage` headers and asserts outgoing backend `CLIENT` HTTP calls through `BlackboxSink`. For workflow steps, see [Softprobe UI Testing](/en/ui-testing/), [How to generate UI tests from recorded sessions](/en/ui-testing/from-sessions), and [How to test iOS and Android apps](/en/ui-testing/mobile).

```bash
npm install -D @softprobe/e2e@0.2.12 @playwright/test
```

For web `e2e` suites, also install `e2e@0.24.0`, `@e2e-dev/web@0.16.1`, and `zod`. For iOS and Android suites, install `e2e@0.24.0`, `@e2e-dev/mobile@0.12.8`, and `zod`.

## Core exports

- `softprobeWeb(options?)` wraps `@e2e-dev/web` with Playwright `browser.route` W3C `traceparent` correlation, preserving existing `@softprobe/web-record` headers or minting a fallback header, and binds the `trace` test fixture.
- `softprobeReporter()` writes verified trace summaries to `.e2e/softprobe-traces.json` under `schemaVersion: "softprobe-traces-1"`.
- `softprobeCachedAgent(options?)` returns an `AgentConfig` (`{ model?, judge?, context?, cacheDir? }`) that replays recorded `.e2e/cache/` `trace-1` entries in CI with zero model calls and forwards uncached `agent.act` steps when you pass `options.model`.
- Re-exported `e2e` bindings include `test`, `describe`, `beforeEach`, `afterEach`, `beforeAll`, `afterAll`, `expect`, `credentials`, `secrets`, `unique`, `AgentError`, and `isAgentError`.

### `SoftprobeWebOptions`

Extends `@e2e-dev/web` `WebOptions`:

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `sink` | `SoftprobeSinkConfig` | Resolved from options and env | Explicit Blackbox sink `{ kind: "blackbox", endpoint, softprobeApiKey?, workspaceId?, explorerUrl? }` |
| `endpoint` | `string` | `SOFTPROBE_SINK_ENDPOINT`, `SOFTPROBE_TRACE_ENDPOINT`, `SOFTPROBE_URL`, or `https://explorer.softprobe.ai/api/thelake` | Blackbox trace query base URL |
| `softprobeApiKey` | `string` | `SOFTPROBE_API_KEY` | Workspace API key with Blackbox trace query access |
| `workspaceId` | `string` | Optional | Sent as `X-Workspace-Id` on Blackbox trace lookups |
| `explorerUrl` | `string` | `SOFTPROBE_EXPLORER_URL` or derived from `endpoint` | Base URL for `explorerTraceUrl` links |
| `apiOrigins` | `readonly (string \| RegExp)[]` | `[app.url]` | Origins matched by `browser.route` for `traceparent` correlation |
| `pollTimeoutMs` | `number` | `30000` | Maximum milliseconds to poll for the backend `SERVER` span and matching `CLIENT` call, also accepted as `traceTimeoutMs` |
| `pollIntervalMs` | `number` | `250` | Delay in milliseconds between Blackbox trace polls |
| `settleMs` | `number` | `150` | Post-`SERVER` observation window in milliseconds for `trace.expectNoOutboundHttp` |

For hosted trace lookups, set `SOFTPROBE_API_KEY` or pass `sink.softprobeApiKey` with a workspace API key that has query access. If lookup returns 401 or 403, check the query URL, key and workspace, then rerun the test. Use the workspace ingestion key in the application’s OTLP exporter. [Blackbox query API access](/en/blackbox/query/http-api#choose-your-query-url)

## `TraceScope` fixture and errors

- `trace.outboundHttp(query)` waits for the backend `SERVER` entry span of the latest client request matching `query.triggeredBy`, then polls until an outgoing `CLIENT` HTTP span matches `url`, optional `method`, optional `status`, and optional `serviceName`.
- `trace.expectNoOutboundHttp(query?)` confirms that every matching client request reached its backend `SERVER` span and produced zero matching outgoing `CLIENT` HTTP calls after `settleMs`.
- `trace.window(fn)` runs `fn` and returns a child `TraceScope` restricted to client requests captured while `fn` ran.
- `TraceInstrumentationError` and `isTraceInstrumentationError(value)` report `code: "TRACE_INSTRUMENTATION_MISSING"` when the backend `SERVER` span does not arrive within `pollTimeoutMs`.
- `TraceAssertionError` and `isTraceAssertionError(value)` report `code: "TRACE_ASSERTION_FAILED"` when the backend `SERVER` span arrived and the outbound HTTP assertion failed, exposing captured spans in `observedCalls`.
- `isTraceId(value)` and `isSpanId(value)` validate 32-character lowercase hex `TraceId` values and 16-character lowercase hex `SpanId` values.

## `@softprobe/e2e/playwright` exports {#softprobe-e2e-playwright}

Import from `@softprobe/e2e/playwright` to attach the `trace` fixture in `@playwright/test` suites over `context.route` without colliding with Playwright's built-in `use.trace` option:

- `test` and `expect` provide an extended `@playwright/test` test runner with `{ trace, softprobeTrace, softprobe }` fixtures and Playwright's `expect`.
- `extendPlaywrightTest(base?, defaultOptions?)` extends a custom Playwright `TestType` with the `softprobe` option and `trace` fixture.
- `createPlaywrightTraceScope(target, options?)` attaches `traceparent` route correlation directly to a Playwright `BrowserContext` or `Page` and returns `{ trace, dispose() }`.
- `SoftprobePlaywrightOptions` and `SoftprobePlaywrightFixtures` type `use.softprobe` in `playwright.config.ts`, accepting `sink`, `endpoint`, `softprobeApiKey`, `workspaceId`, `explorerUrl`, `apiOrigins`, `baseUrl`, `pollTimeoutMs`, `traceTimeoutMs`, `pollIntervalMs`, `settleMs`, and `env`.

## `@softprobe/e2e/mobile` exports {#softprobe-e2e-mobile}

Import from `@softprobe/e2e/mobile` to drive iOS Simulator and Android devices over `@e2e-dev/mobile`, export host `softprobe.ui.action` OTLP spans (`captureSource: "host_agent"`), and verify backend HTTP traces in `"proxy"` or `"session"` correlation mode:

- `softprobeMobile(options: SoftprobeMobileOptions)` wraps `@e2e-dev/mobile` `mobile(options)` with host OTLP semantic action capture, launch-argument injection, optional Android `adb reverse` port forwarding, and `trace` fixture correlation.
- `mobileTools(...engines)` unwraps `softprobeMobile(...)` handles and returns the `@e2e-dev/mobile/tools` `DefinedTool` map for `agents.<name>.tools` when authoring uncached steps with the built-in `e2e` agent.
- `test`, `describe`, `beforeEach`, `afterEach`, `beforeAll`, `afterAll`, `expect`, `credentials`, `secrets`, `unique`, `softprobeCachedAgent`, and `softprobeReporter` provide mobile-typed `e2e` test bindings with `{ device, app, screen, agent, trace }`.
- `wrapMobileEngine(baseEngine, options)` and `buildMobileCorrelationLaunchArguments(input)` expose low-level engine wrapping and launch-flag construction.

### `SoftprobeMobileOptions`

Extends `@e2e-dev/mobile` `MobileOptions` (`platform`, `device`, `session`, `snapshot`, `settle`, `transition`, `videoTouches`):

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `platform` | `"ios" \| "android"` | Required | Target mobile OS |
| `device` | `string \| readonly string[] \| DeviceProvider` | Booted platform device | Simulator name or UDID, Android serial (`emulator-5554`), device pool array, or hosted `DeviceProvider` |
| `correlation` | `SoftprobeMobileCorrelationConfig` | `{ mode: "session" }` | Selects `"proxy"` mode (Path 1 zero-SDK reverse proxy) or `"session"` mode (Path 2 OpenTelemetry SDK correlation) |
| `captureActions` | `boolean` | `true` | Exports host `softprobe.ui.action` OTLP spans (`captureSource: "host_agent"`). Set `false` when Path 2 in-app OpenTelemetry SDKs already emit `otel_sdk` action spans. |
| `secretSlots` | `Readonly<Record<string, string>>` | `undefined` | Maps mobile `testId`, resource ID name, `name`, or `placeholder` to secret slot identifiers |
| `serviceName` | `string` | `"softprobe-e2e-mobile"` | `service.name` resource attribute on host-exported `softprobe.ui.action` spans |
| `sink` | `SoftprobeSinkConfig` | Resolved from options and env | Explicit Blackbox or Arex sink configuration |
| `endpoint` | `string` | Env or `https://explorer.softprobe.ai/api/thelake` | Sink base URL for OTLP action export and `trace` queries |
| `softprobeApiKey` | `string` | `SOFTPROBE_API_KEY` | Workspace API key with Blackbox trace query access |
| `workspaceId` | `string` | Optional | Workspace header for Blackbox queries |
| `explorerUrl` | `string` | `SOFTPROBE_EXPLORER_URL` | Base URL for `explorerTraceUrl` links |
| `pollTimeoutMs` | `number` | `30000` | Maximum milliseconds to poll for backend `SERVER` and `CLIENT` spans (`traceTimeoutMs` alias supported) |
| `pollIntervalMs` | `number` | `250` | Delay in milliseconds between sink polls |
| `settleMs` | `number` | `150` | Post-`SERVER` observation window in milliseconds for `trace.expectNoOutboundHttp` |

The mobile host-action OTLP exporter uses the configured Blackbox API key when present and falls back to `INGESTION_KEY`. OTLP export needs ingestion access. Use `sink: { kind: "arex", endpoint, appId, token }` for Arex trace lookup.

### `SoftprobeMobileCorrelationConfig`

| Mode | Fields | Launch arguments injected |
|------|--------|---------------------------|
| `"proxy"` | `{ mode: "proxy", upstreamOrigin: string, launchArgKey?: string, adbReverse?: boolean }` | Starts an ephemeral HTTP proxy on `127.0.0.1`, runs `adb reverse` on Android unless `adbReverse` is `false` (using `device`, `SP_ANDROID_ADB_TARGET`, or `ANDROID_SERIAL`), and appends `--es <launchArgKey> <proxyOrigin>` on Android (default `"api_base_url"`) or `-<launchArgKey> <proxyOrigin>` on iOS (default `"-API_BASE_URL"`). |
| `"session"` | `{ mode: "session", sessionId?: string, launchArgKey?: string }` | Appends `--es <launchArgKey> <sessionId>` on Android (default `"sp_session_id"`) or `-<launchArgKey> <sessionId>` on iOS (default `"-spSessionId"`), and resolves `trace.outboundHttp` from Blackbox session spans. |
