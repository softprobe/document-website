---
title: 从应用直接上报 trace
---

# 从应用直接上报 trace

保留现有兼容 OpenTelemetry 的 SDK 或自动埋点工具，将其 OTLP traces exporter 指向 Blackbox。

1. [在本机启动 Blackbox](/zh/blackbox/getting-started#run-on-your-machine)。如果 OTLP/HTTP exporter 读取标准环境变量，请在应用运行环境中设置以下变量并重启应用。将 `travel-api` 替换为你的服务名。

   ```bash
   export OTEL_SERVICE_NAME="travel-api"
   export OTEL_EXPORTER_OTLP_TRACES_PROTOCOL="http/protobuf"
   export OTEL_EXPORTER_OTLP_TRACES_ENDPOINT="http://127.0.0.1:4318/v1/traces"
   ```

2. 如果 exporter 在代码或 YAML 中配置，请在那里设置相同的协议和地址。自托管或托管云用户请使用[对应的地址和鉴权配置](/zh/blackbox/configuration#send-telemetry)。
3. 为各服务设置不同的 `service.name`，在跨服务调用中传递 W3C `traceparent`，并在应用已知会话 ID 的 span 上设置 `session.id`。发起一次操作，在 Explorer 中[确认会话已正确关联](/zh/blackbox/how-to/confirm-first-session)。

如需同时将 trace 发送给 Blackbox 和已有的后端，可[在 Collector pipeline 中添加 Blackbox](/zh/blackbox/how-to/send-otlp-with-collector)。

如需 SDK 和自动埋点示例，请[选择应用语言](/zh/blackbox/instrumentation/#language-guides)。属性的格式见[会话 ID 和消息体](/zh/blackbox/instrumentation/session-attributes)。
