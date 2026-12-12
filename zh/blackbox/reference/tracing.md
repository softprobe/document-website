---
title: "@softprobe/tracing"
---

# `@softprobe/tracing`

用 `@softprobe/tracing` 在 Node.js 服务和 Agent 中记录自定义操作、模型生成、工具调用和评分。在服务端应用中安装该包。

```bash
npm install @softprobe/tracing
```

## `SoftprobeClient`

`SoftprobeClient` 配置 OpenTelemetry `NodeTracerProvider`，通过带自动重试的 OTLP HTTP/protobuf 导出 span，并向 Softprobe API 发送评分。

### `SoftprobeClient.fromEnv(overrides?)`

从标准 OpenTelemetry 与 Softprobe 环境变量构建客户端，并合并可选的 `overrides`（`Partial<SoftprobeClientOptions>`）。若在 `overrides.ingestionKey`、`INGESTION_KEY`、`OTEL_EXPORTER_OTLP_TRACES_HEADERS` 或 `OTEL_EXPORTER_OTLP_HEADERS` 中均未找到 Ingestion Key，则抛出 `MissingSoftprobeCredentialsError`。

```ts
import { SoftprobeClient } from "@softprobe/tracing";

const client = SoftprobeClient.fromEnv({ serviceName: "my-agent" });
```

### `new SoftprobeClient(options)`

根据显式 `SoftprobeClientOptions` 对象创建客户端。

| 选项 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| `ingestionKey` | `string` | 必填 | Workspace Ingestion Key（`spk_...`） |
| `baseUrl` | `string` | `https://explorer.softprobe.ai/api/thelake` | 评分 API 基础地址，不会改变 OTLP trace 导出地址 |
| `otlp` | `OtlpExportOptions` | `{}` | `{ endpoint?, tracesEndpoint?, protocol?, headers? }` |
| `otlpEndpoint` | `string` | 生产环境 traces URL | `otlp.tracesEndpoint` 的兼容别名 |
| `resourceAttributes` | `Record<string, ResourceAttributeValue>` | `{}` | 附加的 OpenTelemetry 资源属性 |
| `serviceName` | `string` | `"softprobe-app"` | 设置 OpenTelemetry `service.name` |
| `agentName` | `string` | `undefined` | 可选，写入 Span 的 OpenTelemetry `agent.name` 属性，供 Explorer 自动发现 Agent |
| `serviceVersion` | `string` | `undefined` | 设置 OpenTelemetry `service.version` |
| `environment` | `string` | `undefined` | 设置 `deployment.environment.name` |
| `release` | `string` | `undefined` | Observation 默认发布版本标签 |
| `sessionId` | `string` | `undefined` | 默认 `gen_ai.conversation.id` 与 `session.id` |
| `userId` | `string` | `undefined` | 默认 `user.id` |
| `tags` | `string[]` | `undefined` | Observation 默认标签列表 |
| `redactKeys` | `string[]` | `defaultRedactKeys()` | 在采集消息体时替换为 `[REDACTED]` 的键名列表 |
| `timeoutMs` | `number` | `10000` | HTTP 请求超时时间（毫秒） |
| `headers` | `Record<string, string>` | `{}` | 合并到 OTLP 与评分请求中的附加请求头 |
| `useSimpleProcessor` | `boolean` | `false` | 使用 `SimpleSpanProcessor` 替代 `BatchSpanProcessor` |
| `retryExport` | `boolean` | `true` | 使用 `RetryingSpanExporter` 包装 OTLP 导出器 |

[Node.js 环境变量](/zh/blackbox/reference/nodejs-environment)
