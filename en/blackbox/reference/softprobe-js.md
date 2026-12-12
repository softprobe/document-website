---
title: JavaScript and TypeScript SDK (softprobe-js)
---

# JavaScript and TypeScript SDK (`softprobe-js`)

Choose the Softprobe package for your app or framework. This reference covers version `0.2.8`. The Node.js tracing SDKs require Node.js 20 or newer.

| Package | Purpose | Source |
|---------|---------|--------|
| <span id="softprobe-tracing"></span><span id="softprobeclient"></span><span id="softprobeclient-fromenv-overrides"></span><span id="new-softprobeclient-options"></span><span id="observation-and-generation-methods"></span><span id="context-scores-and-lifecycle"></span><span id="observation-and-generation"></span><span id="observeopenai-client-config"></span><span id="utility-exports"></span>[`@softprobe/tracing`](/en/blackbox/reference/tracing) | Core OpenTelemetry tracer, observations, generations, OpenAI wrapper, and scores | [`softprobe-js/packages/tracing`](https://github.com/softprobe/softprobe-js/tree/main/packages/tracing) |
| <span id="softprobe-web-record"></span><span id="recordsdk-init-options"></span><span id="webrecordinitoptions"></span><span id="httpbodycaptureoptions-and-httpbodycaptureroute"></span><span id="webrecordcontroller"></span>[`@softprobe/web-record`](/en/blackbox/reference/web-record) | Browser rrweb DOM recording, live semantic UI action spans, same-origin HTTP tracing, and JSON body capture | [`softprobe-js/packages/web-record`](https://github.com/softprobe/softprobe-js/tree/main/packages/web-record) |

## Published mobile and UI testing packages

These package references are available for existing integrations. For browser capture and replay, use [`@softprobe/web-record`](/en/blackbox/reference/web-record).

| Package | Purpose | Source |
|---------|---------|--------|
| <span id="softprobe-react-native"></span><span id="installsoftprobereactnative-options-and-initsoftprobereactnative-options"></span><span id="softprobereactnativehandle-and-building-block-exports"></span>[`@softprobe/react-native`](/en/blackbox/reference/react-native) | OpenTelemetry JS extensions for React Native and Expo semantic action capture and W3C session propagation | [`softprobe-js/packages/react-native`](https://github.com/softprobe/softprobe-js/tree/main/packages/react-native) |
| <span id="softprobe-e2e"></span><span id="core-exports"></span><span id="softprobeweboptions"></span><span id="tracescope-fixture-and-errors"></span><span id="softprobe-e2e-playwright"></span><span id="softprobe-e2e-mobile"></span><span id="softprobemobileoptions"></span><span id="softprobemobilecorrelationconfig"></span>[`@softprobe/e2e`](/en/blackbox/reference/e2e) | Full-stack `@playwright/test`, web `e2e`, and mobile `@softprobe/e2e/mobile` fixtures and W3C distributed-trace assertions on Node.js 22.13 or newer | [`softprobe-js/packages/e2e`](https://github.com/softprobe/softprobe-js/tree/main/packages/e2e) |

## AI framework and agent integrations

- <span id="softprobe-vercel-ai-sdk"></span><span id="initvercelaitelemetry-options"></span><span id="softprobevercelaisdkintegrationoptions"></span><span id="other-exports"></span>[Vercel AI](/en/blackbox/vercel-ai-sdk#api-reference)
- <span id="softprobe-langchain"></span><span id="exports"></span>[LangChain and LangGraph](/en/blackbox/langchain#javascript-api)
- <span id="softprobe-opencode-plugin"></span>[OpenCode](/en/blackbox/opencode#plugin-reference)

<span id="environment-variables"></span>[Node.js environment variables](/en/blackbox/reference/nodejs-environment)
