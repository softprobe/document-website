---
title: Add session IDs and payloads
---

# Add session IDs and payloads

## Group traces into a session

Set `session.id` as a string **span attribute** using the session ID your app already knows. Use the same opaque ID across all requests in one user journey. For AI spans, Blackbox also recognizes `gen_ai.conversation.id`. Keep the two values consistent if you set both.

- Create a span with the ID or add it to the current server or agent span after the application resolves the session. A resource attribute describes a service or process. Use span attributes for values that change with each request.
- Send W3C `traceparent` across service calls so Blackbox can connect the parent and child spans. Session IDs group multiple traces. Trace context connects calls inside one trace.
- Automatic instrumentation can start HTTP spans before your app knows the user’s session. Add the attribute in a handler, or start an application span under the current trace after resolving the ID. Blackbox can correlate spans sharing that trace ID. To group a later request that starts a new trace, attach the same session ID again.
- To pass identity between trusted services, you can carry it in W3C Baggage and copy it to a span attribute in your instrumentation. [OBI can also export the request baggage header](/en/blackbox/instrumentation/obi#connect-the-trace-to-a-session). Use an opaque value that is safe to propagate. [W3C Baggage in OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/baggage/)

## Add HTTP bodies

On the HTTP span, set `http.request.body` and `http.response.body` to strings. For JSON, serialize the body once. Attach it before the span ends. Capture only the routes and fields you intend to retain, and redact credentials or sensitive values before exporting.

```json
{
  "session.id": "travel-session-42",
  "http.request.body": "{\"from\":\"LHR\",\"to\":\"CDG\"}",
  "http.response.body": "{\"offerCount\":2}"
}
```

## Record model and tool payloads {#record-model-and-tool-payloads}

Use `gen_ai.input.messages` and `gen_ai.output.messages` on a generation span with the appropriate `gen_ai.operation.name`, such as `chat`. The payload values below are JSON arrays. Serialize each array to a JSON string when setting it as a span attribute through an SDK that accepts string attributes. [OpenTelemetry GenAI attributes](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-spans.md)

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

On an `execute_tool` span, use `gen_ai.tool.name` for the tool name and `gen_ai.tool.call.arguments` and `gen_ai.tool.call.result` for its optional payloads.

## Verify the grouping

Send two requests in the same application session. In Explorer, open **Sessions** and find that ID. Check that both traces appear, then open one HTTP or model span and inspect its captured content. If you see the spans under **Traces**, inspect their attributes for the session ID. If a service is missing from the trace, check that your exporter delivers spans and that the request passes trace context. [Confirm your first session](/en/blackbox/how-to/confirm-first-session)
