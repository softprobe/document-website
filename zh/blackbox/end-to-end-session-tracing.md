---
title: 端到端会话追踪
---

# 端到端会话追踪

运行 Travel OTA 演示，在同一个 Blackbox 会话中查看订票页面的回放、AI Agent 的工具调用，以及 Java 后端的 HTTP 请求和响应。

## 运行演示 {#run-the-demo-in-one-docker-command}

准备 Docker、Gemini API 密钥，以及 [Softprobe Explorer](https://explorer.softprobe.ai) 工作区的采集密钥。在 Explorer 中打开 **Settings → Ingestion Keys** 获取采集密钥。演示使用虚构的旅客信息。

```sh
export INGESTION_KEY="spk_REPLACE_WITH_INGESTION_KEY"
export GOOGLE_GENERATIVE_AI_API_KEY="YOUR_GEMINI_API_KEY"

docker run --rm --privileged -p 8080:8080 \
  -e INGESTION_KEY="$INGESTION_KEY" \
  -e GOOGLE_GENERATIVE_AI_API_KEY="$GOOGLE_GENERATIVE_AI_API_KEY" \
  docker.io/softprobe/demo-ota:vercel-ai-blackbox
```

也可以将镜像标签换成 `langgraph-py-blackbox` 或 `google-adk-py-blackbox`，体验 Python Agent。

## 在 Session Graph 中查看订票过程 {#_3-run-a-journey-and-inspect-the-session-graph}

1. 打开 [订票 Agent](http://127.0.0.1:8080/agent)，让它搜索一趟从伦敦希思罗机场到巴黎戴高乐机场的航班。
2. 选择机票，输入示例旅客姓名 `Alex Demo`，然后确认订单和出票。
3. 在 Explorer 中打开 **Sessions**，按 `travel-ota-demo` 筛选并打开最新会话。切换到 **Graph**，从浏览器操作跟到模型生成、工具调用和后端响应。

完成后，在终端按 `Ctrl+C` 停止演示。

## 接入你的应用 {#use-your-own-app}

- 前端用[浏览器录制](/zh/blackbox/reference/web-record)采集 DOM 和浏览器 HTTP 请求。
- AI Agent 可使用 [Vercel AI](/zh/blackbox/vercel-ai-sdk)、[LangChain 与 LangGraph](/zh/blackbox/langchain) 或 [Softprobe Python SDK](/zh/blackbox/reference/softprobe-py)。
- 后端可以沿用 [OpenTelemetry SDK](/zh/blackbox/instrumentation/#use-opentelemetry)，或通过 [OpenTelemetry eBPF（OBI）](/zh/blackbox/instrumentation/obi)采集 Linux 服务。

[完整演示说明（英文）](/en/blackbox/end-to-end-session-tracing)包含自托管配置、支持的镜像和各层埋点细节。
