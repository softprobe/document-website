---
title: Node.js environment variables
---

# Node.js environment variables

All Node.js packages (`@softprobe/tracing`, `@softprobe/vercel-ai-sdk`, `@softprobe/langchain`, `@softprobe/opencode-plugin`) share these environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `INGESTION_KEY` | Bearer token for OTLP trace export and score API | Parsed from `Authorization` header if omitted |
| `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` | Full OTLP HTTP traces URL, used as written | `https://explorer.softprobe.ai/api/thelake/v1/traces` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | Base OTLP URL; `/v1/traces` is appended | None |
| `OTEL_EXPORTER_OTLP_TRACES_HEADERS` | Comma-separated `key=value` headers (for example `Authorization=Bearer spk_...`) | Overrides `OTEL_EXPORTER_OTLP_HEADERS` |
| `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` | OTLP protocol (`http/protobuf`) | `http/protobuf` |
| `OTEL_SERVICE_NAME` | OpenTelemetry `service.name` (`SOFTPROBE_SERVICE_NAME` also accepted) | `"softprobe-app"` |
| `OTEL_RESOURCE_ATTRIBUTES` | Comma-separated resource attributes (for example `deployment.environment.name=staging`) | None |
| `SOFTPROBE_BASE_URL` | REST API base for `createScore` only. Does not change trace routing. | `https://explorer.softprobe.ai/api/thelake` |
| `SOFTPROBE_ENVIRONMENT` | Sets `deployment.environment.name` | None |
| `SOFTPROBE_SESSION_ID` | Fallback session ID when no run or request session ID is present | None |
| `SOFTPROBE_USER_ID` | Fallback user ID | None |
| `SOFTPROBE_LANGCHAIN` | Set to `0`, `false`, `off`, or `no` to disable `@softprobe/langchain` auto-instrumentation | Enabled when credentials exist |
