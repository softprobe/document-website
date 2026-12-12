---
title: JavaScript 与 TypeScript SDK (softprobe-js)
---

# JavaScript 与 TypeScript SDK (`softprobe-js`)

`@softprobe/*` npm 包（版本 `0.2.8`）的 API 参考。各包需要 Node.js 20 及以上环境，其中 `@softprobe/e2e` 需要 Node.js 22.13 及以上环境。

| 包名 | 用途 | 源码目录 |
|------|------|----------|
| <span id="softprobe-tracing"></span><span id="softprobeclient"></span><span id="softprobeclient-fromenv-overrides"></span><span id="new-softprobeclient-options"></span>[`@softprobe/tracing`](/zh/blackbox/reference/tracing) | 核心 OpenTelemetry Tracer、Observation、Generation、OpenAI 包装器与评分上报 | [`softprobe-js/packages/tracing`](https://github.com/softprobe/softprobe-js/tree/main/packages/tracing) |
| <span id="softprobe-web-record"></span><span id="recordsdk-init-options"></span><span id="webrecordinitoptions"></span><span id="httpbodycaptureoptions-and-httpbodycaptureroute"></span>[`@softprobe/web-record`](/zh/blackbox/reference/web-record) | 浏览器 rrweb DOM 录制、实时语义 UI 动作 span、同源 HTTP 链路透传与 JSON 消息体采集 | [`softprobe-js/packages/web-record`](https://github.com/softprobe/softprobe-js/tree/main/packages/web-record) |
| <span id="softprobe-react-native"></span><span id="installsoftprobereactnative-options-与-initsoftprobereactnative-options"></span><span id="softprobereactnativehandle-与底层导出项"></span>[`@softprobe/react-native`](/zh/blackbox/reference/react-native) | 面向 React Native 与 Expo 的 OpenTelemetry JS 扩展，提供语义动作采集与 W3C 会话透传 | [`softprobe-js/packages/react-native`](https://github.com/softprobe/softprobe-js/tree/main/packages/react-native) |
| <span id="softprobe-vercel-ai-sdk"></span><span id="initvercelaitelemetry-options"></span>[`@softprobe/vercel-ai-sdk`](/zh/blackbox/reference/vercel-ai-sdk) | Vercel AI SDK 遥测接入与 HTTP 上下文透传 | [`softprobe-js/packages/vercel-ai-sdk`](https://github.com/softprobe/softprobe-js/tree/main/packages/vercel-ai-sdk) |
| <span id="softprobe-langchain"></span>[`@softprobe/langchain`](/zh/blackbox/reference/langchain) | LangChain 与 LangGraph 自动插桩及 `CallbackHandler` | [`softprobe-js/packages/langchain`](https://github.com/softprobe/softprobe-js/tree/main/packages/langchain) |
| <span id="softprobe-opencode-plugin"></span>[`@softprobe/opencode-plugin`](/zh/blackbox/reference/opencode-plugin) | OpenCode 编码 Agent 插件 | [`softprobe-js/packages/opencode-plugin`](https://github.com/softprobe/softprobe-js/tree/main/packages/opencode-plugin) |
| <span id="softprobe-e2e"></span><span id="核心导出项"></span><span id="softprobeweboptions"></span><span id="tracescope-夹具与错误类型"></span><span id="softprobe-e2e-playwright"></span><span id="softprobe-e2e-mobile"></span><span id="softprobemobileoptions"></span><span id="softprobemobilecorrelationconfig"></span>[`@softprobe/e2e`](/zh/blackbox/reference/e2e) | 面向 Node.js 22.13+ 的 `@playwright/test`、Web `e2e` 与移动端 `@softprobe/e2e/mobile` 测试夹具及 W3C 分布式链路断言 | [`softprobe-js/packages/e2e`](https://github.com/softprobe/softprobe-js/tree/main/packages/e2e) |

## 环境变量 {#environment-variables}

所有 Node.js 服务端包（`@softprobe/tracing`、`@softprobe/vercel-ai-sdk`、`@softprobe/langchain`、`@softprobe/opencode-plugin`）共用以下环境变量：

| 变量名 | 说明 | 默认值 |
|--------|------|--------|
| `INGESTION_KEY` | OTLP trace 导出与评分 API 使用的 Bearer 令牌 | 省略时尝试从 `Authorization` 请求头解析 |
| `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` | 完整 OTLP HTTP traces 地址，按原样使用 | `https://explorer.softprobe.ai/api/thelake/v1/traces` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | 基础 OTLP 地址，SDK 自动追加 `/v1/traces` | 无 |
| `OTEL_EXPORTER_OTLP_TRACES_HEADERS` | 逗号分隔的 `key=value` 请求头（如 `Authorization=Bearer spk_...`） | 优先级高于 `OTEL_EXPORTER_OTLP_HEADERS` |
| `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` | OTLP 协议（`http/protobuf`） | `http/protobuf` |
| `OTEL_SERVICE_NAME` | OpenTelemetry `service.name`（同时兼容 `SOFTPROBE_SERVICE_NAME`） | `"softprobe-app"` |
| `OTEL_RESOURCE_ATTRIBUTES` | 逗号分隔的资源属性（如 `deployment.environment.name=staging`） | 无 |
| `SOFTPROBE_BASE_URL` | 仅用于 `createScore` 的 REST API 基础地址，不改变 trace 导出路由 | `https://explorer.softprobe.ai/api/thelake` |
| `SOFTPROBE_ENVIRONMENT` | 设置 `deployment.environment.name` | 无 |
| `SOFTPROBE_SESSION_ID` | 未指定会话 ID 时的回退会话 ID | 无 |
| `SOFTPROBE_USER_ID` | 回退用户 ID | 无 |
| `SOFTPROBE_LANGCHAIN` | 设为 `0`、`false`、`off` 或 `no` 可禁用 `@softprobe/langchain` 自动插桩 | 存在凭据时默认开启 |
