---
title: Pi
---

# 追踪 Pi 会话

用 `@softprobe/pi` 将 Pi 编码 Agent 的会话发送到 Blackbox，在 Explorer 中查看用户提示、模型回复和工具调用的输入与输出。

## 准备工作 {#before-you-begin}

使用 Pi 1.8.x、Node.js 22.19 或更高版本，并在 Pi 中配置模型。在对应环境的 Explorer 中打开 **Agents → + Connect agent**，获取工作区的采集密钥。

## 选择追踪端点 {#select-the-trace-endpoint}

在启动 Pi 或应用的终端中设置完整的追踪端点，并使用对应工作区的采集密钥。自托管时，请使用[部署自己的 OTLP 端点](/zh/blackbox/configuration#managed-cloud-endpoints)。

::: code-group

```sh [Staging]
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://blackbox-ingest-staging.softprobe.ai/v1/traces"
```

```sh [生产环境（切换后）]
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="https://blackbox-ingest.softprobe.ai/v1/traces"
```

```sh [本机默认]
export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:4318/v1/traces"
```

:::

## 安装并配置插件 {#install-and-configure-the-coding-agent-extension}

运行以下命令安装已发布的 `@softprobe/pi` 扩展。此安装方式已在 0.2.12 版本上验证。启动 Pi 前，在同一个终端中设置采集密钥。

```sh
pi install npm:@softprobe/pi
export INGESTION_KEY="<Ingestion Key>"
export OTEL_EXPORTER_OTLP_TRACES_HEADERS="Authorization=Bearer ${INGESTION_KEY}"
export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/json"
```

## 查看会话 {#try-a-session}

启动 Pi，发起一次会调用工具的对话。等 Pi 回复后，在 [Explorer 的 Sessions](/zh/blackbox/query/explorer) 中打开刚才的会话，查看这一轮的提示、模型回复和工具结果。如果没有看到会话，请核对时间范围、采集密钥和上报地址，再重启 Pi。

Pi 的对话文本和工具结果可能含有敏感信息。在可以发送这些内容的工作区启用采集。

## 集成 Pi agent core

应用直接使用 `@earendil-works/pi-agent-core` 时，可以在 Node.js 启动时加载 `@softprobe/pi/register`，或通过 `attachPiAgent()` 接入。已有 OpenTelemetry SDK 的应用可沿用原有上报配置。完整的 [agent core、嵌入式 Pi 与采集配置](/en/blackbox/pi#trace-pi-agent-core-without-changing-code)见英文指南。

嵌入式 Pi 只需加载一次扩展。如果资源加载器已经注册了扩展工厂，请从嵌入式宿主的软件包列表中移除 npm 扩展，以免产生重复的 span。

### 关联 Pi 工具与 REST span {#link-pi-tools-to-rest-spans}

此功能需要使用包含 `withPiToolContext` 的候选版 SDK。已发布版本仍可按上文配置来采集 Pi 会话。显式接入和 OpenTelemetry 预加载均已在 Pi agent core 0.80.10 上验证。 [构建已验证的 SDK 候选版](https://github.com/softprobe/softprobe-js/blob/c5534da406667d48c7fa84846ba8d4b6d9911b0f/README.md#develop)

在 Pi `Agent` 工具的 `execute(toolCallId, input)` 回调中，使用 Pi 提供的调用 ID 来发起下游请求。以下示例使用 demo-ota v3.0.0。`travelApiUrl` 是传统 REST 后端的地址，`input` 是航班搜索请求。

```ts
import { withPiToolContext } from "@softprobe/pi/core";

async function searchFlights(toolCallId: string, input: object) {
  return withPiToolContext(agent, toolCallId, injectHeaders =>
    fetch(new URL("/api/flights/search", travelApiUrl), {
      method: "POST",
      headers: injectHeaders({ "content-type": "application/json" }),
      body: JSON.stringify(input),
    }),
  );
}
```

如果 HTTP 客户端没有接入 OpenTelemetry，请调用 `injectHeaders`。如果预加载的 OpenTelemetry 已经为 `fetch` 接入自动追踪，请直接传入 content-type，并在回调中发起请求。HTTP 自动插桩会传播工具调用的上下文，避免重复添加追踪标头。

完成行程后，在 Explorer 中按 Pi 会话 ID 查找。确认搜索、预订、付款和订单查询的 REST span 都关联到同一会话里的对应工具。核对工具和 HTTP 的请求与响应，并确认已付款的订单包含单独的出票通知。示例使用 Java Collector 配置保留会话 ID 和 HTTP 请求及响应。 [Java Collector 配置](https://github.com/softprobe/blackbox/tree/fb389e7a2e2a76abb5a8f192933c33b695dc639a/examples/ingestion/java-http2) · [demo-ota 操作指南](/zh/blackbox/end-to-end-session-tracing)

### 关联编码 Agent 工具与 REST span {#link-coding-agent-tools-to-rest-spans}

构建 [Pi 扩展候选版](https://github.com/softprobe/softprobe-js/tree/97e174abb96d41568a1ddb73be336ef4cccb07cc/packages/pi)。启动 CLI 会话时，用 `pi install /path/to/softprobe-js/packages/pi` 安装本地包。嵌入式 Pi 通过资源加载器加载同一构建。两条路径均已使用 Pi coding-agent 1.8.0 和 OTLP HTTP/JSON 验证。

使用 Pi 向工具 `execute` 处理函数传入的会话管理器和调用 ID。

```ts
import { withPiExtensionToolContext } from "@softprobe/pi";

async function execute(toolCallId, input, signal, _onUpdate, ctx) {
  const response = await withPiExtensionToolContext(ctx.sessionManager, toolCallId, injectHeaders =>
    fetch(new URL("/api/flights/search", travelApiUrl), {
      method: "POST",
      headers: injectHeaders({ "content-type": "application/json" }),
      body: JSON.stringify(input),
      signal,
    }),
  );
  return { content: [{ type: "text", text: await response.text() }], details: {} };
}
```

在已写入的 Pi 会话中验证 demo-ota 的四个业务操作 span 和出票事件。[CLI 安装与嵌入式行程验证](https://github.com/softprobe/dev/issues/517#issuecomment-7658071102)
