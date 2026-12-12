---
title: Vercel AI
---

# Vercel AI

用 `@softprobe/vercel-ai-sdk` 为基于 [Vercel AI SDK](https://sdk.vercel.ai/) 的 Node.js 应用接入 Blackbox。Blackbox 采集 `generateText` 和 `streamText` 中的 Agent、模型生成及工具调用，并通过 W3C `traceparent` 将浏览器请求和下游服务调用关联起来。

## 1. 安装

```bash
npm install @softprobe/vercel-ai-sdk @softprobe/tracing
```

## 2. 配置凭证

在服务端环境中设置工作区采集密钥和 OpenTelemetry 服务名，也可将参数直接传给 [`initVercelAiTelemetry()`](#initvercelaitelemetry-options)。

```bash
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://explorer.softprobe.ai/api/thelake/v1/traces"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
export OTEL_SERVICE_NAME="my-vercel-ai-agent"
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment.name=production"
```

## 3. 在服务启动时初始化

在服务开始处理请求或导入 AI 路由之前，调用一次 `initVercelAiTelemetry()`。

```ts
import { initVercelAiTelemetry } from "@softprobe/vercel-ai-sdk";

const telemetry = initVercelAiTelemetry({
  serviceName: "my-vercel-ai-agent",
});
```

在 `generateText` 或 `streamText` 上启用遥测，并通过 `experimental_telemetry.metadata` 传入相同的 `sessionId`，将多轮对话归入同一会话。

```ts
import { generateText } from "ai";

const result = await generateText({
  model,
  prompt: "Find flights from LHR to CDG.",
  experimental_telemetry: {
    isEnabled: true,
    metadata: {
      sessionId: chatSessionId,
      userId: currentUserId,
    },
  },
});
```

对于短时脚本或无服务器处理器，在退出前调用 `await telemetry.forceFlush()`。在 [Softprobe Explorer](/zh/blackbox/query/explorer) 中搜索该会话并检查模型生成和工具调用。

## 会话与 trace 关联

由 [`@softprobe/web-record`](/zh/blackbox/reference/web-record) 采集的浏览器请求会携带 `traceparent`。`initVercelAiTelemetry()` 会读取 `traceparent`，并从 `/sessions/:id` 路径、`x-session-id` 或 `x-softprobe-session-id` 请求头、或 baggage 中提取会话 ID，再将 `traceparent` 透传给下游服务。

## API 参考 {#api-reference}

### `initVercelAiTelemetry(options?)` {#initvercelaitelemetry-options}

创建 `SoftprobeVercelAiSdkIntegration`，挂载 HTTP 上下文透传，并向 `ai` 包注册遥测集成。

| 选项 | 用途 |
| --- | --- |
| `ingestionKey` | 工作区采集密钥 |
| `serviceName` | AI 服务的 OpenTelemetry `service.name` |
| `agentName` | 用于在 Explorer 中发现 Agent 的 `agent.name` |
| `otlp` | Trace 导出地址、协议和请求头 |
| `resourceAttributes` | 附加 OpenTelemetry 资源属性 |
| `environment` | 设置 `deployment.environment.name` |
| `baseUrl` | 评分 API 的基础 URL |
| `tracer` | 已有的 OpenTelemetry `Tracer` |
| `useSimpleProcessor` | 在每个 span 结束时同步发送 |

### 其他导出项

- `SoftprobeVercelAiSdkIntegration` 提供生命周期钩子、`forceFlush()`、`shutdown()`、`executeTool()` 和 `executeLanguageModelCall()`。
- `SoftprobeVercelAiSpanProcessor` 将 Vercel AI 的 `ai.*` span 转换为 Blackbox 可识别的观测记录。
- `installIncomingHttpContextPropagation()` 在 Node.js 的 `http`、`https` 和 `fetch` 调用之间透传上下文。
- `createSoftprobeObservationAttributes()` 为自定义遥测集成生成观测属性。

[Node.js 环境变量](/zh/blackbox/reference/nodejs-environment) · [`@softprobe/tracing` 参考](/zh/blackbox/reference/tracing)
