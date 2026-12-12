---
title: Node.js 环境变量
---

# Node.js 环境变量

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
