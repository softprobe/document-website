---
title: JavaScript 与 TypeScript SDK (softprobe-js)
---

# JavaScript 与 TypeScript SDK (`softprobe-js`)

根据应用或框架选择 Softprobe 软件包。本参考适用于 `0.2.8` 版本。Node.js 链路追踪 SDK 需要 Node.js 20 或更高版本。

| 包名 | 用途 | 源码目录 |
|------|------|----------|
| <span id="softprobe-tracing"></span><span id="softprobeclient"></span><span id="softprobeclient-fromenv-overrides"></span><span id="new-softprobeclient-options"></span>[`@softprobe/tracing`](/zh/blackbox/reference/tracing) | 核心 OpenTelemetry Tracer、Observation、Generation、OpenAI 包装器与评分上报 | [`softprobe-js/packages/tracing`](https://github.com/softprobe/softprobe-js/tree/main/packages/tracing) |
| <span id="softprobe-web-record"></span><span id="recordsdk-init-options"></span><span id="webrecordinitoptions"></span><span id="httpbodycaptureoptions-and-httpbodycaptureroute"></span>[`@softprobe/web-record`](/zh/blackbox/reference/web-record) | 浏览器 rrweb DOM 录制、实时语义 UI 动作 span、同源 HTTP 链路透传与 JSON 消息体采集 | [`softprobe-js/packages/web-record`](https://github.com/softprobe/softprobe-js/tree/main/packages/web-record) |

## 已发布的移动端与 UI 测试软件包

以下文档供现有集成查阅。浏览器采集和回放请使用 [`@softprobe/web-record`](/zh/blackbox/reference/web-record)。

| 包名 | 用途 | 源码目录 |
|------|------|----------|
| <span id="softprobe-react-native"></span><span id="installsoftprobereactnative-options-与-initsoftprobereactnative-options"></span><span id="softprobereactnativehandle-与底层导出项"></span>[`@softprobe/react-native`](/zh/blackbox/reference/react-native) | 面向 React Native 与 Expo 的 OpenTelemetry JS 扩展，提供语义动作采集与 W3C 会话透传 | [`softprobe-js/packages/react-native`](https://github.com/softprobe/softprobe-js/tree/main/packages/react-native) |
| <span id="softprobe-e2e"></span><span id="核心导出项"></span><span id="softprobeweboptions"></span><span id="tracescope-夹具与错误类型"></span><span id="softprobe-e2e-playwright"></span><span id="softprobe-e2e-mobile"></span><span id="softprobemobileoptions"></span><span id="softprobemobilecorrelationconfig"></span>[`@softprobe/e2e`](/zh/blackbox/reference/e2e) | 面向 Node.js 22.13+ 的 `@playwright/test`、Web `e2e` 与移动端 `@softprobe/e2e/mobile` 测试夹具及 W3C 分布式链路断言 | [`softprobe-js/packages/e2e`](https://github.com/softprobe/softprobe-js/tree/main/packages/e2e) |

## AI 框架与 Agent 集成

- <span id="softprobe-vercel-ai-sdk"></span><span id="initvercelaitelemetry-options"></span>[Vercel AI](/zh/blackbox/vercel-ai-sdk#api-reference)
- <span id="softprobe-langchain"></span>[LangChain 与 LangGraph](/zh/blackbox/langchain#javascript-api)
- <span id="softprobe-opencode-plugin"></span>[OpenCode](/zh/blackbox/opencode#plugin-reference)

<span id="environment-variables"></span>[Node.js 环境变量](/zh/blackbox/reference/nodejs-environment)
