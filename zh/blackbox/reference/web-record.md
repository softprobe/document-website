---
title: 浏览器录制
---

# 浏览器录制

用 `@softprobe/web-record` 采集用户在网页中看到的内容和执行的操作。Blackbox 通过 W3C `traceparent` 将 rrweb DOM 录制、语义 UI 动作、浏览器 HTTP 请求和后端 trace 串联起来。SDK 还会采集脱敏后的 JSON 请求与响应体。

```bash
npm install @softprobe/web-record
```

## `RecordSdk.init(options)` {#recordsdk-init-options}

初始化浏览器采集并返回 `WebRecordController`。

```ts
import { RecordSdk } from "@softprobe/web-record";

const recorder = RecordSdk.init({
	ingestionKey: "spk_REPLACE_WITH_INGESTION_KEY",
	serviceName: "my-web",
	captureSemanticActions: true,
	inputCapture: "secrets-only",
});
```

## 在 HTML 中加载 SDK

在 HTML `<head>` 中加载 UMD 脚本。用 `data-softprobe-options` 传入 JSON 配置，或用 `data-ingestion-key` 指定采集密钥。

```html
<script
  src="https://unpkg.com/@softprobe/web-record/dist/browser.js"
  data-softprobe-options='{"ingestionKey":"spk_REPLACE_WITH_INGESTION_KEY","serviceName":"my-web"}'
  defer
></script>
```

## 通过同源 OTLP 网关发送 {#send-through-a-same-origin-otlp-gateway}

如果站点已有同源 OTLP 网关，请将录制器的 traces 地址设为该路由。网关将请求转发到 Blackbox，并在服务端添加工作区采集密钥。

```ts
import { RecordSdk } from "@softprobe/web-record";

RecordSdk.init({
  serviceName: "travel-ota-web",
  otlp: { tracesEndpoint: "/telemetry/v1/traces", protocol: "http/protobuf" },
});
```

录制器以 protobuf 导出数据，并将 trace 上下文附加到同一应用的请求中。直接向 Managed Cloud 或其他源导出时，请配置工作区采集密钥。

## 检查录制结果

打开应用并进行操作。用录制器的 `sessionId` [在 Explorer 中打开会话](/zh/blackbox/query/explorer)。在回放中查看浏览器内的操作，在 Session Graph 中查看这些操作触发的 HTTP 调用。

## 配置采集

### `WebRecordInitOptions`

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `ingestionKey` | `string` | 直接导出时必填 | 工作区采集密钥（`spk_...`）。明确配置同源 `otlp.tracesEndpoint` 时可以省略。 |
| `serviceName` | `string` | `"softprobe-web"` | 浏览器 span 的 OpenTelemetry `service.name` |
| `otlp` | `OtlpExportOptions` | 生产环境 traces URL | 配置 `otlp.tracesEndpoint`（绝对 URL 或同源路径）或 `otlp.endpoint`（基础 URL） 以及 `protocol: "http/protobuf"` |
| `resourceAttributes` | `ResourceAttributes` | `{}` | 附加资源属性（例如 `deployment.environment.name`） |
| `environment` | `string` | `undefined` | `deployment.environment.name` 简写配置 |
| `sessionId` | `string` | 自动识别 | 显式会话 ID；省略时自动从 `sessionStorage`、`/sessions/:id` 路径或 `/sessions` 响应提取 |
| `userId` | `string` | `undefined` | 写入 span 的终端用户标识 |
| `apiOrigins` | `string[]` | `window.location.origin` | 需要追踪并注入 `traceparent` 请求头的完整源地址列表 |
| `httpBodyCapture` | `boolean \| HttpBodyCaptureOptions` | `true` | 在 `softprobe.http.body.capture` 子 span 上记录同源 JSON 请求与响应体；传入 `false` 关闭 |
| `captureSemanticActions` | `boolean` | `false` | 将 `navigate`、`click`、`dblclick`、`contextmenu`、`hover`、`fill`、`select`、`check`、`press`、`upload`、`drag`、`scroll`、`dialog` 与 `resize` 实时导出为 `softprobe.ui.action` span（`sp-ui-action-1`） |
| `inputCapture` | `"masked" \| "secrets-only" \| "unmasked"` | `"masked"`（启用语义动作时默认 `"secrets-only"`） | 在 `"secrets-only"` 下将密码框、银行卡号、验证码、令牌与 `secretSlots` 字段导出为 `{ kind: "secret", slot }` |
| `secretSlots` | `Readonly<Record<string, string>>` | `undefined` | 将 CSS 选择器（如 `'input[name="apiKey"]'`）映射为敏感槽位名（如 `"API_KEY"`），在测试中通过 `SP_SECRET_<SLOT>` 读取 |

### `HttpBodyCaptureOptions` 与 `HttpBodyCaptureRoute` {#httpbodycaptureoptions-and-httpbodycaptureroute}

| 字段 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `maxBodyBytes` | `number` | `65536` | 超过该字节上限的消息体会被省略 |
| `routes` | `HttpBodyCaptureRoute[]` | `undefined` | 可选路由白名单，每个条目支持 `method`、`path`、可选 `origin` 与可选 `redactJsonPaths` |
