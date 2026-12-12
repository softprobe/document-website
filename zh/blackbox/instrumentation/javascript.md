---
title: Node.js 埋点
---

# Node.js

通过 OTLP 将 JavaScript 和 TypeScript 服务端 trace 发送给 Blackbox。

| 应用场景 | 接入方式 |
| --- | --- |
| 已经在发送 OpenTelemetry 数据 | [在现有 Collector 中添加 Blackbox](/zh/blackbox/how-to/send-otlp-with-collector)，或[直接发送 OTLP](/zh/blackbox/how-to/send-otlp-directly)。 |
| 需要标准的服务端和库调用 trace | 使用 [OpenTelemetry SDK](#set-up-export) 或[自动埋点](#automatic-instrumentation)。 |
| 需要自定义模型、Agent 或工具观测 | 使用 [`@softprobe/tracing` 服务端 SDK](/zh/blackbox/reference/tracing)。 |
| 使用 AI 框架 | 参考 [Vercel AI](/zh/blackbox/vercel-ai-sdk) 或 [LangChain 与 LangGraph](/zh/blackbox/langchain) 的接入步骤。 |

对于 Web 前端，可使用[浏览器录制](/zh/blackbox/reference/web-record)采集 DOM 回放和浏览器请求。

## 配置上报 {#set-up-export}

在 Node.js 中安装 `@opentelemetry/sdk-node` 和 `@opentelemetry/exporter-trace-otlp-proto`。启动时调用 `new NodeSDK({ traceExporter: new OTLPTraceExporter() }).start()`，使用 HTTP protobuf exporter。在应用导入服务器库之前加载初始化代码。 [官方 SDK 指南](https://opentelemetry.io/docs/languages/js/exporters/)

为目标服务配置 [Blackbox OTLP 地址](/zh/blackbox/instrumentation/#set-the-otlp-destination)。既可以直接上报，也可以先发送给 Collector，由它转发到 Blackbox。

如果当前没有 span，请用 `trace.getTracer("travel-api").startActiveSpan(...)` 包裹请求处理函数，并在处理结束时关闭 span。

## 添加会话 ID 和可选消息体

在请求中取得应用的会话或对话 ID 后，给 span 添加属性。如果是自己创建的 span，请在它结束前设置。可选消息体属性仅用于应用已采集且允许保留的内容。[会话和消息体格式](/zh/blackbox/instrumentation/session-attributes)

```javascript
import { trace } from "@opentelemetry/api";

const span = trace.getActiveSpan();
span?.setAttribute("session.id", sessionId);
// Optional. These are approved, serialized JSON strings.
span?.setAttribute("http.request.body", requestJson);
span?.setAttribute("http.response.body", responseJson);
```

### 使用 OpenTelemetry Web SDK 跟踪浏览器会话 {#browser-sdk}

使用 Web SDK 通过 OTLP/HTTP 上报浏览器 HTTP CLIENT span。为每个 span 设置应用自己的不透明会话 ID，并且只附加经批准的请求和响应字段。将 W3C `traceparent` 传给 REST 服务，使 Explorer 可以在对应浏览器请求下显示服务端 span。

将数据发送至允许前端来源的 Collector 或凭证代理。Blackbox 摄取密钥保存在该服务的 exporter 配置中。浏览器只需要 Collector URL。

[经典版 demo-ota 示例](https://github.com/softprobe/blackbox/tree/feat/rc/e2e#verify-a-standard-opentelemetry-browser-session)使用 `@opentelemetry/sdk-trace` 3.1.2 和 OTLP protobuf exporter 0.302.0。在 Chromium 中完成搜索、预订、支付、出票和订单查询，然后在 Explorer 中查看获准采集的浏览器请求体与响应体以及关联的 Java 服务 span。OpenTelemetry 将[浏览器埋点标为实验性功能](https://opentelemetry.io/docs/languages/js/getting-started/browser/)。

如需在 Explorer 中查看语义操作和 DOM 回放，请使用[浏览器录制](/zh/blackbox/reference/web-record)。

### 在 Travel OTA 中验证标准 SDK

[Travel OTA LangGraph 示例](https://github.com/softprobe/blackbox/tree/feat/rc/examples/ingestion/langgraph-js) 通过 JavaScript 预加载模块启动 OpenTelemetry SDK，然后加载 TypeScript 智能体。示例使用 Node.js 22.24.0、NodeSDK 0.57.2 和 OTLP/HTTP Protobuf 导出器 0.57.2。预加载模块为已授权的结算请求添加请求和响应体，并将 W3C 上下文传递给现有 Java REST API。OpenInference 在智能体内记录模型和工具调用。按示例完成搜索、预订、付款授权和出票，再检查已写入的会话以及浏览器回放。

## 自动埋点 {#automatic-instrumentation}

安装 `@opentelemetry/api` 和 `@opentelemetry/auto-instrumentations-node`，在应用之前加载注册模块。使用上面的代码为已埋点的请求处理函数标记当前服务端 span。 [官方配置指南](https://opentelemetry.io/docs/zero-code/js/)

根据服务加载模块的方式选择启动命令。服务使用 ESM 导入时，即使由 CommonJS 入口启动，也应使用 ESM 加载器。demo-ota v3.0.0 的 Vercel AI 服务使用 ESM。在 agent 包目录中执行下方 ESM 命令时，请将入口改为 `server.mjs`。

::: code-group

```bash [CommonJS]
node --require @opentelemetry/auto-instrumentations-node/register app.cjs
```

```bash [ESM]
npm install @opentelemetry/instrumentation
node --experimental-loader=@opentelemetry/instrumentation/hook.mjs \
  --require @opentelemetry/auto-instrumentations-node/register app.mjs
```

:::

预加载会采集受支持的 HTTP 和库调用 span。要附加应用自身的会话 ID 或已获准采集的 HTTP 请求体和响应体，请使用上方的处理函数代码。要采集模型输入、输出和工具调用，请按 [Vercel AI 集成指南](/zh/blackbox/vercel-ai-sdk) 配置。

### 在 demo-ota 中验证 CommonJS 加载器 {#verify-the-commonjs-loader-on-demo-ota}

要对比 CommonJS 加载方式，用 esbuild 0.21.5 将 Agent 的 `server.mjs` 和本地预订模块编译成 `server.cjs` 入口，继续使用已发布的浏览器和 Java REST 服务。在测试 Agent 进程中使用 Node 22.24.0，按上方 CommonJS 命令加载 `@opentelemetry/auto-instrumentations-node@0.84.1`。将命令的入口设为生成的 `server.cjs`，并设置 `OTEL_NODE_ENABLED_INSTRUMENTATIONS=http,undici`。

该流程保存了五个 HTTP 服务端 span，均直接关联到对应的浏览器请求。标准启动器捕获了 Node 的下游 HTTP span，而应用向 Java 传递了原始浏览器父上下文。请按 [Vercel AI 指南](/zh/blackbox/vercel-ai-sdk) 采集模型和工具观测，并在两个服务边界配置经批准的 HTTP 请求体和响应体采集，以验证完整会话。[已存储的 CommonJS 流程](https://github.com/softprobe/dev/issues/504#issuecomment-7659330782)

执行一次应用操作，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。
