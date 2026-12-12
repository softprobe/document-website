---
title: "@softprobe/vercel-ai-sdk"
---

# `@softprobe/vercel-ai-sdk`

将 Vercel AI SDK 的 `generateText`、`streamText` 与工具调用接入 Softprobe，并在 Node.js 入站与出站 HTTP 请求之间自动透传 W3C `traceparent` 与会话 ID。

```bash
npm install @softprobe/vercel-ai-sdk @softprobe/tracing
```

## `initVercelAiTelemetry(options?)` {#initvercelaitelemetry-options}

创建 `SoftprobeVercelAiSdkIntegration`，挂载 HTTP 上下文透传，并向 `ai` 包注册遥测集成。支持 `ingestionKey`、`serviceName`、`otlp`、`resourceAttributes`、`environment`、`baseUrl`、`tracer` 与 `useSimpleProcessor`。

[Node.js 环境变量](/zh/blackbox/reference/softprobe-js#environment-variables)
