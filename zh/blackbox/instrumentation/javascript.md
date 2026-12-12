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

如果前端已使用 [OpenTelemetry Web SDK](https://opentelemetry.io/docs/languages/js/getting-started/browser/)，可以在浏览器 span 上设置同一属性，再发往浏览器可访问且允许当前来源的地址。工作区凭证应保存在自己的代理服务端。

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
