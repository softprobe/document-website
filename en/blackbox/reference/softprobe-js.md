---
title: JavaScript and TypeScript SDK (softprobe-js)
---

# JavaScript and TypeScript SDK (`softprobe-js`)

Choose the Softprobe package for your app, framework, or tests. This reference covers version `0.2.8`. The Node.js tracing SDKs require Node.js 20 or newer. `@softprobe/e2e` requires Node.js 22.13 or newer.

| Package | Purpose | Source |
|---------|---------|--------|
| <span id="softprobe-tracing"></span><span id="softprobeclient"></span><span id="softprobeclient-fromenv-overrides"></span><span id="new-softprobeclient-options"></span><span id="observation-and-generation-methods"></span><span id="context-scores-and-lifecycle"></span><span id="observation-and-generation"></span><span id="observeopenai-client-config"></span><span id="utility-exports"></span>[`@softprobe/tracing`](/en/blackbox/reference/tracing) | Core OpenTelemetry tracer, observations, generations, OpenAI wrapper, and scores | [`softprobe-js/packages/tracing`](https://github.com/softprobe/softprobe-js/tree/main/packages/tracing) |
| <span id="softprobe-web-record"></span><span id="recordsdk-init-options"></span><span id="webrecordinitoptions"></span><span id="httpbodycaptureoptions-and-httpbodycaptureroute"></span><span id="webrecordcontroller"></span>[`@softprobe/web-record`](/en/blackbox/reference/web-record) | Browser rrweb DOM recording, live semantic UI action spans, same-origin HTTP tracing, and JSON body capture | [`softprobe-js/packages/web-record`](https://github.com/softprobe/softprobe-js/tree/main/packages/web-record) |
| <span id="softprobe-react-native"></span><span id="installsoftprobereactnative-options-and-initsoftprobereactnative-options"></span><span id="softprobereactnativehandle-and-building-block-exports"></span>[`@softprobe/react-native`](/en/blackbox/reference/react-native) | OpenTelemetry JS extensions for React Native and Expo semantic action capture and W3C session propagation | [`softprobe-js/packages/react-native`](https://github.com/softprobe/softprobe-js/tree/main/packages/react-native) |
| <span id="softprobe-vercel-ai-sdk"></span><span id="initvercelaitelemetry-options"></span><span id="softprobevercelaisdkintegrationoptions"></span><span id="other-exports"></span>[`@softprobe/vercel-ai-sdk`](/en/blackbox/reference/vercel-ai-sdk) | Vercel AI SDK telemetry integration and HTTP context propagation | [`softprobe-js/packages/vercel-ai-sdk`](https://github.com/softprobe/softprobe-js/tree/main/packages/vercel-ai-sdk) |
| <span id="softprobe-langchain"></span><span id="exports"></span>[`@softprobe/langchain`](/en/blackbox/reference/langchain) | LangChain and LangGraph auto-instrumentation and `CallbackHandler` | [`softprobe-js/packages/langchain`](https://github.com/softprobe/softprobe-js/tree/main/packages/langchain) |
| <span id="softprobe-opencode-plugin"></span>[`@softprobe/opencode-plugin`](/en/blackbox/reference/opencode-plugin) | OpenCode coding-agent plugin | [`softprobe-js/packages/opencode-plugin`](https://github.com/softprobe/softprobe-js/tree/main/packages/opencode-plugin) |
| <span id="softprobe-e2e"></span><span id="core-exports"></span><span id="softprobeweboptions"></span><span id="tracescope-fixture-and-errors"></span><span id="softprobe-e2e-playwright"></span><span id="softprobe-e2e-mobile"></span><span id="softprobemobileoptions"></span><span id="softprobemobilecorrelationconfig"></span>[`@softprobe/e2e`](/en/blackbox/reference/e2e) | Full-stack `@playwright/test`, web `e2e`, and mobile `@softprobe/e2e/mobile` fixtures and W3C distributed-trace assertions on Node.js 22.13 or newer | [`softprobe-js/packages/e2e`](https://github.com/softprobe/softprobe-js/tree/main/packages/e2e) |

## Environment variables {#environment-variables}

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
