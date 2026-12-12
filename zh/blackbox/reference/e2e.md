---
title: "@softprobe/e2e"
---

# `@softprobe/e2e`

> 本参考供使用 [0.2.12 版本](https://www.npmjs.com/package/@softprobe/e2e/v/0.2.12) 的已有集成查阅。当前 Blackbox 浏览器采集与回放请参阅[浏览器 SDK 指南](/zh/blackbox/reference/web-record)。

面向 Node.js 22.13 及以上环境的 `@playwright/test`、Web `e2e` 与移动端 `@softprobe/e2e/mobile` 全栈 UI 测试 SDK。通过 W3C `traceparent` 与 `baggage` 请求头关联客户端请求，并借助 `BlackboxSink` 断言后端发出的下游 `CLIENT` HTTP 调用。完整用法见 [Softprobe UI 测试](/zh/ui-testing/)、[如何从录制的会话生成 UI 测试](/zh/ui-testing/from-sessions)与[如何测试 iOS 与 Android 应用](/zh/ui-testing/mobile)。

```bash
npm install -D @softprobe/e2e@0.2.12 @playwright/test
```

运行 Web `e2e` 套件时需同时安装 `e2e@0.24.0`、`@e2e-dev/web@0.16.1` 与 `zod`。运行 iOS 与 Android 套件时需安装 `e2e@0.24.0`、`@e2e-dev/mobile@0.12.8` 与 `zod`。

## 核心导出项

- `softprobeWeb(options?)` 包装 `@e2e-dev/web`，通过 Playwright `browser.route` 注入或保留 W3C `traceparent` 请求头，并绑定 `trace` 测试夹具。
- `softprobeReporter()` 将通过校验的链路摘要写入 `.e2e/softprobe-traces.json`（`schemaVersion: "softprobe-traces-1"`）。
- `softprobeCachedAgent(options?)` 返回 `AgentConfig`（`{ model?, judge?, context?, cacheDir? }`），在 CI 中回放录制的 `.e2e/cache/` `trace-1` 缓存条目时实现零模型调用，并在传入 `options.model` 时将未命中缓存的 `agent.act` 步骤转发给模型。
- 重新导出 `e2e` 的 `test`、`describe`、`beforeEach`、`afterEach`、`beforeAll`、`afterAll`、`expect`、`credentials`、`secrets`、`unique`、`AgentError` 与 `isAgentError`。

### `SoftprobeWebOptions`

继承自 `@e2e-dev/web` 的 `WebOptions`：

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `sink` | `SoftprobeSinkConfig` | 从选项与环境变量解析 | 显式 Blackbox 配置 `{ kind: "blackbox", endpoint, softprobeApiKey?, workspaceId?, explorerUrl? }` |
| `endpoint` | `string` | `SOFTPROBE_SINK_ENDPOINT`、`SOFTPROBE_TRACE_ENDPOINT`、`SOFTPROBE_URL` 或 `https://explorer.softprobe.ai/api/thelake` | Blackbox 链路查询基础地址 |
| `softprobeApiKey` | `string` | `SOFTPROBE_API_KEY` | 有 Blackbox trace 查询权限的工作区 API 密钥 |
| `workspaceId` | `string` | 可选 | 查询 Blackbox 时发送的 `X-Workspace-Id` 请求头 |
| `explorerUrl` | `string` | `SOFTPROBE_EXPLORER_URL` 或从 `endpoint` 推导 | 生成报错信息中 `explorerTraceUrl` 的基础地址 |
| `apiOrigins` | `readonly (string \| RegExp)[]` | `[app.url]` | 由 `browser.route` 拦截并关联 `traceparent` 的目标源列表 |
| `pollTimeoutMs` | `number` | `30000` | 轮询后端 `SERVER` span 与下游 `CLIENT` 调用的最大毫秒数（兼容别名 `traceTimeoutMs`） |
| `pollIntervalMs` | `number` | `250` | 两次 Blackbox 链路轮询之间的间隔毫秒数 |
| `settleMs` | `number` | `150` | `trace.expectNoOutboundHttp` 在收到后端 `SERVER` span 后的额外观察窗口毫秒数 |

在托管环境查询 trace 时，通过 `SOFTPROBE_API_KEY` 或 `sink.softprobeApiKey` 提供有查询权限的工作区 API 密钥。如果查询返回 401 或 403，检查查询地址、密钥和工作区，然后重新运行测试。应用的 OTLP 导出器使用工作区采集密钥。[Blackbox 查询权限](/zh/blackbox/query/http-api)

## `TraceScope` 夹具与错误类型

- `trace.outboundHttp(query)` 等待匹配 `query.triggeredBy` 的最新客户端请求对应的后端入口 `SERVER` span，随后轮询直到下游 `CLIENT` HTTP span 匹配 `url` 及可选的 `method`、`status`、`serviceName`。
- `trace.expectNoOutboundHttp(query?)` 验证匹配的客户端请求均已到达后端 `SERVER` span，且在等待 `settleMs` 后未产生任何匹配的下游 `CLIENT` HTTP 调用。
- `trace.window(fn)` 执行 `fn` 并返回仅包含 `fn` 运行期间产生的客户端请求的子 `TraceScope`。
- `TraceInstrumentationError` 与 `isTraceInstrumentationError(value)` 在后端 `SERVER` span 超出 `pollTimeoutMs` 仍未到达时报告 `code: "TRACE_INSTRUMENTATION_MISSING"`。
- `TraceAssertionError` 与 `isTraceAssertionError(value)` 在后端 `SERVER` span 已到达但出站断言不匹配时报告 `code: "TRACE_ASSERTION_FAILED"`，并通过 `observedCalls` 暴露实际观测到的调用。

## `@softprobe/e2e/playwright` 导出项 {#softprobe-e2e-playwright}

从 `@softprobe/e2e/playwright` 导入可在 `@playwright/test` 套件中通过 `context.route` 挂载 `trace` 夹具，且不与 Playwright 内置的 `use.trace` 选项冲突。导出 `test`、`expect`、`extendPlaywrightTest`、`createPlaywrightTraceScope`、`SoftprobePlaywrightOptions` 与 `SoftprobePlaywrightFixtures`。

## `@softprobe/e2e/mobile` 导出项 {#softprobe-e2e-mobile}

从 `@softprobe/e2e/mobile` 导入可通过 `@e2e-dev/mobile` 驱动 iOS 模拟器与 Android 设备，从宿主机导出 `softprobe.ui.action` OTLP span（`captureSource: "host_agent"`），并在 `"proxy"` 或 `"session"` 关联模式下校验后端出站 HTTP 链路：

- `softprobeMobile(options: SoftprobeMobileOptions)` 包装 `@e2e-dev/mobile` 的 `mobile(options)`，提供宿主机 OTLP 语义动作导出、启动参数自动注入、Android `adb reverse` 端口转发以及 `trace` 夹具关联。
- `mobileTools(...engines)` 解包 `softprobeMobile(...)` 引擎句柄并返回供内置 `e2e` Agent（`agents.<name>.tools`）录制新步骤时使用的 `@e2e-dev/mobile/tools` 工具表。
- `test`、`describe`、`beforeEach`、`afterEach`、`beforeAll`、`afterAll`、`expect`、`credentials`、`secrets`、`unique`、`softprobeCachedAgent` 与 `softprobeReporter` 提供带 `{ device, app, screen, agent, trace }` 夹具类型的移动端测试绑定。
- `wrapMobileEngine(baseEngine, options)` 与 `buildMobileCorrelationLaunchArguments(input)` 提供底层引擎包装与启动参数构造函数。

### `SoftprobeMobileOptions`

继承自 `@e2e-dev/mobile` 的 `MobileOptions`（`platform`、`device`、`session`、`snapshot`、`settle`、`transition`、`videoTouches`）：

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `platform` | `"ios" \| "android"` | 必填 | 目标移动操作系统 |
| `device` | `string \| readonly string[] \| DeviceProvider` | 当前已启动的同平台设备 | 模拟器名称或 UDID、Android 序列号（如 `emulator-5554`）、设备池数组或云端 `DeviceProvider` |
| `correlation` | `SoftprobeMobileCorrelationConfig` | `{ mode: "session" }` | 选择 `"proxy"` 模式（路径 1 零 SDK 本地反向代理）或 `"session"` 模式（路径 2 OpenTelemetry SDK 会话关联） |
| `captureActions` | `boolean` | `true` | 从宿主机导出 `softprobe.ui.action` OTLP span（`captureSource: "host_agent"`）。当路径 2 客户端 SDK 已在应用内导出 `otel_sdk` 动作 span 时请设为 `false`。 |
| `secretSlots` | `Readonly<Record<string, string>>` | `undefined` | 将移动端控件 `testId`、资源 ID 名称、`name` 或 `placeholder` 映射为敏感槽位名 |
| `serviceName` | `string` | `"softprobe-e2e-mobile"` | 宿主机导出的 `softprobe.ui.action` span 上的 `service.name` 资源属性 |
| `sink` | `SoftprobeSinkConfig` | 从选项与环境变量解析 | 显式 Blackbox 或 Arex 后端存储配置 |
| `endpoint` | `string` | 环境变量或 `https://explorer.softprobe.ai/api/thelake` | OTLP 动作导出与 `trace` 查询共用的基础地址 |
| `softprobeApiKey` | `string` | `SOFTPROBE_API_KEY` | 有 Blackbox trace 查询权限的工作区 API 密钥 |
| `workspaceId` | `string` | 可选 | 查询 Blackbox 时附带的 Workspace ID 请求头 |
| `explorerUrl` | `string` | `SOFTPROBE_EXPLORER_URL` | 生成 `explorerTraceUrl` 排障链接的基础地址 |
| `pollTimeoutMs` | `number` | `30000` | 轮询后端 `SERVER` 与 `CLIENT` span 的最大毫秒数（支持别名 `traceTimeoutMs`） |
| `pollIntervalMs` | `number` | `250` | 两次轮询之间的间隔毫秒数 |
| `settleMs` | `number` | `150` | `trace.expectNoOutboundHttp` 在收到后端 `SERVER` span 后的观察窗口毫秒数 |

移动端宿主机的 OTLP 动作导出器优先使用配置的 Blackbox API 密钥，其次使用 `INGESTION_KEY`。OTLP 导出需要采集权限。查询 Arex trace 时使用 `sink: { kind: "arex", endpoint, appId, token }`。

### `SoftprobeMobileCorrelationConfig`

| 模式 | 字段 | 注入的启动参数 |
|------|------|----------------|
| `"proxy"` | `{ mode: "proxy", upstreamOrigin: string, launchArgKey?: string, adbReverse?: boolean }` | 在宿主机 `127.0.0.1` 启动临时 HTTP 反向代理，在 Android 上默认执行 `adb reverse`（除非 `adbReverse` 为 `false`），并在 Android 启动参数中追加 `--es <launchArgKey> <proxyOrigin>`（默认键名 `"api_base_url"`），在 iOS 启动参数中追加 `-<launchArgKey> <proxyOrigin>`（默认参数 `"-API_BASE_URL"`）。 |
| `"session"` | `{ mode: "session", sessionId?: string, launchArgKey?: string }` | 在 Android 启动参数中追加 `--es <launchArgKey> <sessionId>`（默认键名 `"sp_session_id"`），在 iOS 启动参数中追加 `-<launchArgKey> <sessionId>`（默认参数 `"-spSessionId"`），并直接从 Blackbox 会话 span 解析 `trace.outboundHttp`。 |
