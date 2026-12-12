---
title: "@softprobe/react-native"
---

# `@softprobe/react-native`

> 本参考供使用 [0.2.12 版本](https://www.npmjs.com/package/@softprobe/react-native/v/0.2.12) 的已有集成查阅。当前 Blackbox 浏览器采集与回放请参阅[浏览器 SDK 指南](/zh/blackbox/reference/web-record)。

基于 `@opentelemetry/api` 与 `@opentelemetry/sdk-trace-base` 的 React Native 及 Expo 扩展包。自动在 span 上写入 `sp.session.id` 与 `session.id`，在 `fetch` 请求上透传 W3C `traceparent` 与 `baggage`（`sp.session.id`），并导出带敏感槽位脱敏的 `softprobe.ui.action`（`sp-ui-action-1`，`captureSource: "otel_sdk"`）span。接入步骤见[如何测试 iOS 与 Android 应用](/zh/ui-testing/mobile#path-2-react-native)。

```bash
npm install @softprobe/react-native@0.2.12 @opentelemetry/api @opentelemetry/sdk-trace-base
```

## `installSoftprobeReactNative(options)` 与 `initSoftprobeReactNative(options)`

- `installSoftprobeReactNative(options: InstallSoftprobeReactNativeOptions): SoftprobeReactNativeHandle` 将 `SoftprobeMobileSpanProcessor`、`fetch` 链路透传与 `ReactNativeActionRecorder` 挂载到现有的 `MutableTracerProvider`（如 `BasicTracerProvider`）。
- `initSoftprobeReactNative(options: InitSoftprobeReactNativeOptions): SoftprobeReactNativeHandle` 在未传入 `options.tracerProvider` 时自动创建带 `SoftprobeMobileSpanProcessor` 与 `FetchOtlpJsonSpanExporter` 的 `BasicTracerProvider`，随后调用 `installSoftprobeReactNative`。

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `platform` | `"ios" \| "android"` | 必填 | 写入 `sp.platform` 与 `sp.ui.action.platform` 的移动平台标识 |
| `tracerProvider` | `MutableTracerProvider` | `installSoftprobeReactNative` 必填；`initSoftprobeReactNative` 自动创建 | 挂载 `SoftprobeMobileSpanProcessor` 的 OpenTelemetry `TracerProvider` |
| `endpoint` | `string` | `undefined` | `initSoftprobeReactNative` 的 OTLP HTTP 基础地址；省略 `tracesEndpoint` 时自动追加 `/v1/traces` |
| `tracesEndpoint` | `string` | 生产环境 traces URL | `initSoftprobeReactNative` 使用的完整 OTLP HTTP JSON traces 地址 |
| `ingestionKey` | `string` | `undefined` | 由 `FetchOtlpJsonSpanExporter` 作为 `Authorization: Bearer <ingestionKey>` 发送 |
| `headers` | `Readonly<Record<string, string>>` | `{}` | `initSoftprobeReactNative` 导出 OTLP 请求时附加的 HTTP 请求头 |
| `exportTimeoutMillis` | `number` | `10000` | OTLP HTTP 导出超时时间（毫秒） |
| `batchExport` | `boolean` | `false` | 为 `true` 时使用 `BatchSpanProcessor`，为 `false` 时使用 `SimpleSpanProcessor` |
| `registerGlobalTracerProvider` | `boolean` | `false` | 在 `initSoftprobeReactNative` 创建 Provider 后调用 `provider.register()` |
| `serviceName` | `string` | `undefined` | OpenTelemetry `service.name` 资源与 span 属性 |
| `sessionId` | `string` | 从 `launchArguments` 解析或自动生成 | 显式指定的可打印 ASCII `MobileSessionId`（长度 `1..128`） |
| `launchArguments` | `Readonly<Record<string, unknown>> \| readonly string[]` | `undefined` | 自动从 `sp_session_id`、`spSessionId`、`-spSessionId` 或 `--sp-session-id` 提取测试会话 ID |
| `resourceAttributes` | `Readonly<Record<string, string \| number \| boolean>>` | `{}` | 附加的 OpenTelemetry 资源属性 |
| `apiOrigins` | `readonly string[]` | 全部 HTTP 与 HTTPS 源 | 允许注入 `traceparent` 与 `baggage` 请求头的目标源列表 |
| `baseOrigin` | `string` | `undefined` | 解析相对路径 `fetch` 请求时使用的基础源地址 |
| `ignoreUrls` | `readonly (string \| RegExp)[]` | `[tracesUrl]` | 排除在 `fetch` 追踪之外的 URL 列表 |
| `httpBodyCapture` | `boolean \| HttpBodyCaptureOptions` | `false` | 采集不超过 `maxBodyBytes` 的脱敏 JSON 请求与响应体 |
| `redactJsonPaths` | `readonly string[]` | `undefined` | 在采集到的 HTTP JSON 消息体中替换为 `[REDACTED]` 的 JSONPath 列表 |
| `initialRoute` | `string` | `"/"` | `softprobe.ui.action` span 记录的初始路由路径 |
| `inputCapture` | `"masked" \| "secrets-only" \| "unmasked"` | `"secrets-only"` | 在 `"secrets-only"` 模式下将密码框与 `secretSlots` 脱敏为 `{ kind: "secret", slot }` |
| `secretSlots` | `Readonly<Record<string, string>>` | `undefined` | 将 `testId`、`accessibilityId`、`name` 或 `label` 映射为敏感槽位名称 |
| `quietMs` | `number` | `40` | 在途 HTTP 请求结束后判定动作稳定的静默等待毫秒数 |
| `maxSettleMs` | `number` | `15000` | 单个动作等待稳定的最大毫秒数 |
| `instrumentGlobalFetch` | `boolean` | `true` | 为 `true` 时自动包装 `globalThis.fetch`（或 `fetchTarget.fetch`） |

## `SoftprobeReactNativeHandle` 与底层导出项

`installSoftprobeReactNative` 与 `initSoftprobeReactNative` 返回 `SoftprobeReactNativeHandle`：

- `sessionId`、`getSessionId()` 与 `setSessionId(nextSessionId)` 读取或轮换当前活动的 `MobileSessionId`。
- `actions`（`ReactNativeActionRecorder`）提供 `onNavigationRouteChange(routeNameOrPath, paramsOrOptions?)`、`recordTap(target, pointOrOptions?)`、`recordFill(target, rawValue, options?)`、`recordLongPress(target, options?)`、`recordSwipe(direction, target?, distanceRatio?, options?)`、`recordBack(options?)`、`recordDismissKeyboard(options?)`、`recordEndAnchors(anchors)`、`recordGoneAnchors(anchors)`、`flush()`、`waitForIdle()` 与 `shutdown()`。
- `fetch` 暴露已插桩的 `fetch` 函数；`flush()`、`shutdown()` 与 `uninstall()` 管理生命周期清理。
- 同时导出 `SoftprobeMobileSpanProcessor`、`FetchOtlpJsonSpanExporter`、`instrumentReactNativeFetch`、`createReactNativeActionRecorder`、`resolveMobileSessionId` 与 `extractLaunchArgumentSessionId`。
