---
title: "@softprobe/langchain"
---

# `@softprobe/langchain`

LangChain and LangGraph tracing for TypeScript and Node.js. See the [LangChain install guide](/en/blackbox/langchain) for setup steps.

```bash
npm install @softprobe/langchain @softprobe/tracing @langchain/core
```

Importing `@softprobe/langchain` calls `autoInstrumentFromEnv()` automatically when OTLP credentials are present, unless `SOFTPROBE_LANGCHAIN` is `0`, `false`, `off`, or `no`.

## Exports

- `instrument(params?: CallbackHandlerParams): CallbackHandler`: Registers a LangChain configure hook so all runs in the async context are traced.
- `uninstrument(): void`: Clears the active LangChain hook handler.
- `isInstrumented(): boolean` and `getHandler(): CallbackHandler | null`.
- `autoInstrumentFromEnv(params?, env?): CallbackHandler | null`.
- `CallbackHandler`: Extends `@langchain/core/callbacks/base` `BaseCallbackHandler`.
  - Constructor `CallbackHandlerParams`: `softprobeClient?`, `sessionId?`, `userId?`, `tags?`, `metadata?`, `version?`, `parentSpanContext?`.
  - `handler.flush(): Promise<void>` flushes pending spans.
  - `handler.lastTraceId` exposes the most recent trace ID.

[Node.js environment variables](/en/blackbox/reference/softprobe-js#environment-variables)
