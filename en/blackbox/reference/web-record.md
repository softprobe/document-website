---
title: Browser recording
---

# Browser recording

Add `@softprobe/web-record` to capture what users see and do in your web app. Blackbox connects rrweb DOM recordings and semantic UI actions to browser HTTP calls and backend traces through W3C `traceparent`. The SDK also captures redacted JSON request and response bodies.

```bash
npm install @softprobe/web-record
```

## `RecordSdk.init(options)` {#recordsdk-init-options}

Initializes browser capture once and returns a `WebRecordController`.

```ts
import { RecordSdk } from "@softprobe/web-record";

const recorder = RecordSdk.init({
  ingestionKey: "spk_REPLACE_WITH_INGESTION_KEY",
  serviceName: "my-web",
  otlp: {
    tracesEndpoint: "https://explorer.softprobe.ai/api/thelake/v1/traces",
    protocol: "http/protobuf",
  },
  resourceAttributes: {
    "deployment.environment.name": "production",
  },
});
```

## Load the SDK in HTML

Load the UMD bundle in HTML `<head>` with either `data-softprobe-options` for full JSON options or `data-ingestion-key`, along with optional `data-capture-semantic-actions="true"` and `data-input-capture="secrets-only"` attributes:

```html
<script
  src="https://unpkg.com/@softprobe/web-record/dist/browser.js"
  data-softprobe-options='{"ingestionKey":"spk_REPLACE_WITH_INGESTION_KEY","serviceName":"my-web"}'
  defer
></script>
```

## Send through a same-origin OTLP gateway {#send-through-a-same-origin-otlp-gateway}

If your site already has a same-origin OTLP gateway, initialize the recorder with that route. The gateway forwards the request to Blackbox and adds the workspace ingestion key on the server.

```ts
import { RecordSdk } from "@softprobe/web-record";

RecordSdk.init({
  serviceName: "travel-ota-web",
  otlp: { tracesEndpoint: "/telemetry/v1/traces", protocol: "http/protobuf" },
});
```

The recorder exports protobuf and attaches trace context to the same application requests. Supply a workspace ingestion key when exporting directly to Managed Cloud or another origin.

## Check your recording

Open your app and interact with it. Use the recorder’s `sessionId` to [open the session in Explorer](/en/blackbox/query/explorer). Check the replay for browser activity and Session Graph for the HTTP calls it triggered.

## Configure capture

### `WebRecordInitOptions`

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `ingestionKey` | `string` | Required for direct export | Workspace ingestion key (`spk_...`). You can omit it for an explicit same-origin `otlp.tracesEndpoint`. |
| `serviceName` | `string` | `"softprobe-web"` | OpenTelemetry `service.name` for browser spans |
| `otlp` | `OtlpExportOptions` | Production traces URL | Set `otlp.tracesEndpoint` (absolute URL or same-origin path) or `otlp.endpoint` (base URL) and `protocol: "http/protobuf"` |
| `resourceAttributes` | `ResourceAttributes` | `{}` | Extra resource attributes such as `deployment.environment.name` |
| `environment` | `string` | `undefined` | Shorthand for `deployment.environment.name` |
| `sessionId` | `string` | Auto-detected | Explicit session ID. When omitted, adopts IDs from `sessionStorage`, `/sessions/:id` URLs, or `/sessions` JSON responses. |
| `userId` | `string` | `undefined` | End-user identifier on spans |
| `apiOrigins` | `string[]` | `window.location.origin` | Exact HTTP(S) origins to trace and inject `traceparent` headers into |
| `httpBodyCapture` | `boolean \| HttpBodyCaptureOptions` | `true` | Captures same-origin JSON request and response bodies on a `softprobe.http.body.capture` child span. Pass `false` to disable. |
| `interval` | `number` | `5000` | rrweb flush interval in milliseconds (minimum `5000`) |
| `manual` | `boolean` | `false` | When `true`, do not start rrweb until `recorder.record()` is called |
| `captureSemanticActions` | `boolean` | `false` | Captures live DOM semantic user actions including `navigate`, `click`, `dblclick`, `contextmenu`, `hover`, `fill`, `select`, `check`, `press`, `upload`, `drag`, `scroll`, `dialog`, and `resize` as `softprobe.ui.action` OTLP spans with `sp.observation.type: "ui_action"`, `sp.ui.action.schema: "sp-ui-action-1"`, WAI-ARIA target descriptors, `rrweb` mirror node IDs, causal `causedTraces`, and settled `endAnchors` and `goneAnchors`. Also supported on `<script>` with `data-capture-semantic-actions="true"`. |
| `inputCapture` | `"masked" \| "secrets-only" \| "unmasked"` | `"masked"`, or `"secrets-only"` when `maskAllInputs` is `false` or when `captureSemanticActions` is `true` without `maskAllInputs: true` | Controls input value capture on semantic actions and defaults `maskAllInputs` to `false` when `"secrets-only"` or `"unmasked"` is active unless you pass `maskAllInputs` explicitly. Under `"secrets-only"`, password, payment-card, one-time-code, token, secret, and `secretSlots` inputs emit `{ kind: "secret", slot }` tokens without exporting plaintext values. Also supported on `<script>` with `data-input-capture="secrets-only"`. |
| `secretSlots` | `Readonly<Record<string, string>>` | `undefined` | Maps CSS selectors such as `'input[name="apiKey"]'` to named secret slots such as `"API_KEY"`, consumed as `process.env.SP_SECRET_<SLOT>` in generated tests |
| `maskAllInputs` | `boolean` | `true`, or `false` when `inputCapture` is `"secrets-only"` or `"unmasked"` | Mask all HTML `<input>` values in DOM recordings |
| `maskTextSelector` | `string` | `undefined` | CSS selector for visible text masked by rrweb |
| `blockSelector` | `string` | `undefined` | CSS selector for DOM regions excluded from rrweb |
| `tags` | `Tags` | `{}` | Browser metadata tags (`userId`, `clientId`, `email`, `phoneNo`, or custom string keys) |
| `softDisable` | `boolean` | `true` | Disable quietly when credentials are incomplete instead of throwing |
| `onUploadStatus` | `(status) => void` | `undefined` | Callback receiving `"idle"`, `"pending"`, `"uploaded"`, `"failed"`, or `"incomplete"` |

### `HttpBodyCaptureOptions` and `HttpBodyCaptureRoute`

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `maxBodyBytes` | `number` | `65536` | Bodies larger than this byte limit are omitted |
| `routes` | `HttpBodyCaptureRoute[]` | `undefined` | Optional route allowlist. Omit to capture JSON bodies on all traced `apiOrigins`. |

Each `HttpBodyCaptureRoute` accepts:

- `method` (`string`): HTTP method such as `"POST"`.
- `path` (`string`): Relative path (`"/agent/api/sessions/*/messages"`, wildcard `*` segments supported) or full HTTP(S) URL without query string or fragment.
- `origin` (`string`, optional): Exact origin for cross-origin relative paths.
- `redactJsonPaths` (`string[]`, optional): JSONPath expressions such as `["$.paymentDetails.cardNumber"]`. Built-in redaction already replaces `cardNumber`, `cvv`, `cvc`, `password`, and `secret` anywhere in JSON with `[REDACTED]`.

### `WebRecordController`

`RecordSdk.init()` returns a `WebRecordController` with:

- `enabled` (`boolean`) and `sessionId` (`string`) and `uploadStatus` (`RecordingUploadStatus`)
- `record(opts?: { tags?: Tags }): RecordingHandle | null`
- `stop(): void`
- `setTags(tags: Tags, override?: boolean): void`
- `setSessionId(sessionId: string): void | Promise<void>`
- `flush(): Promise<boolean>`
