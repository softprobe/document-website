---
title: 添加会话 ID 和消息体
---

# 添加会话 ID 和消息体

## 把 trace 归入会话

使用应用已有的会话 ID，将 `session.id` 设置为字符串 **span 属性**。同一次用户操作过程中的各次请求使用同一个不透明 ID。对于 AI span，Blackbox 也识别 `gen_ai.conversation.id`。如果同时设置两个属性，请使用相同的值。

- 可在创建 span 时附带会话 ID，也可等应用确定会话后，把它添加到当前服务端或 Agent span。资源属性描述服务或进程，随请求变化的值请放在 span 属性中。
- 在服务调用间传递 W3C `traceparent`，让 Blackbox 关联父子 span。会话 ID 用于归组多条 trace，trace 上下文用于连接单条 trace 内的调用。
- 自动埋点可能在应用识别会话之前就创建了 HTTP span。可在请求处理函数中添加属性，也可在确定会话后在当前 trace 下创建应用 span。Blackbox 能关联具有相同 trace ID 的 span。如果后续请求开启了新的 trace，请再次记录相同的会话 ID。
- 在受信任的服务间可以通过 W3C Baggage 传递标识，并由埋点复制到 span 属性中。[OBI 也可上报请求中的 baggage header](/zh/blackbox/instrumentation/obi#connect-the-trace-to-a-session)。请选择可安全传递的不透明值。[OpenTelemetry 的 W3C Baggage 说明](https://opentelemetry.io/docs/concepts/signals/baggage/)

## 添加 HTTP 消息体

在 HTTP span 上，将 `http.request.body` 和 `http.response.body` 设置为字符串。JSON 消息体序列化一次即可。在 span 结束前添加属性，仅采集计划保留的路由与字段，并在上报前遮盖凭证或敏感值。

```json
{
  "session.id": "travel-session-42",
  "http.request.body": "{\"from\":\"LHR\",\"to\":\"CDG\"}",
  "http.response.body": "{\"offerCount\":2}"
}
```

## 采集模型和工具消息体 {#record-model-and-tool-payloads}

在模型生成 span 上设置 `gen_ai.input.messages`、`gen_ai.output.messages` 和相应的 `gen_ai.operation.name`，例如 `chat`。下面的消息内容是 JSON 数组。如果 SDK 的 span 属性使用字符串，请先把各数组序列化为 JSON 字符串。[OpenTelemetry GenAI 属性](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md)

```json
{
  "gen_ai.input.messages": [
    { "role": "user", "parts": [{ "type": "text", "content": "Find a flight to Paris." }] }
  ],
  "gen_ai.output.messages": [
    {
      "role": "assistant",
      "parts": [{ "type": "text", "content": "I found two flights." }],
      "finish_reason": "stop"
    }
  ]
}
```

在 `execute_tool` span 上，用 `gen_ai.tool.name` 保存工具名，并按需用 `gen_ai.tool.call.arguments` 和 `gen_ai.tool.call.result` 保存调用参数与结果。

## 验证会话关联

在同一个应用会话中发送两次请求。在 Explorer 的 **Sessions** 中找到该 ID，确认两条 trace 都出现，再打开 HTTP 或模型 span 查看已采集的内容。如果 span 只出现在 **Traces**，请检查是否记录了会话 ID。如果某个服务未出现在 trace 中，请检查 exporter 是否在上报，以及请求是否传递了 trace 上下文。[确认首个会话](/zh/blackbox/how-to/confirm-first-session)
