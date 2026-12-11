---
title: 通过 OpenTelemetry Collector 上报 trace
---

# 通过 OpenTelemetry Collector 上报 trace

在现有 OpenTelemetry Collector 中添加一个 Blackbox exporter。应用继续向 Collector 上报，Collector 将 trace 同时转发给 Blackbox 和已有的目标。

1. 添加 `otlp_http/blackbox` exporter，并把它追加到现有 traces pipeline 的 `exporters` 列表。保留该 pipeline 的接收器、处理器和其他 exporter。下面的完整示例适用于同一台机器上的 Collector 和[本机 Blackbox 实例](/zh/blackbox/getting-started#run-on-your-machine)。

   ```yaml
   receivers:
     otlp:
       protocols:
         http:
           endpoint: 127.0.0.1:14318
   exporters:
     otlp_http/blackbox:
       endpoint: http://127.0.0.1:4318
   service:
     pipelines:
       traces:
         receivers: [otlp]
         exporters: [otlp_http/blackbox]
   ```

2. 用更新后的配置重启 Collector。如果是新建的本机 Collector，将示例保存为 `collector.yaml`，运行 `otelcol --config collector.yaml`，并将应用的 OTLP/HTTP traces 地址设为 `http://127.0.0.1:14318/v1/traces`。若使用早于 v0.144.0 的 Collector，请将两处 exporter 名称都改为 `otlphttp/blackbox`。
3. 发起一次请求，在 Explorer 中[确认会话](/zh/blackbox/how-to/confirm-first-session)。确认 Collector 的处理器保留了 `session.id` 及排查需要用到的消息体属性。

如果使用托管云，请更改 exporter 的基础地址，并通过 Collector 的环境变量传入[工作区采集密钥](/zh/blackbox/getting-started#connect-an-app-to-managed-cloud)。

```yaml
exporters:
  otlp_http/blackbox:
    endpoint: https://explorer.softprobe.ai/api/thelake
    headers:
      Authorization: "Bearer ${env:BLACKBOX_INGESTION_KEY}"
```

Exporter 会在基础地址后追加 `/v1/traces`。如果也要转发日志，将同一个 exporter 加到 Collector 的日志 pipeline。[Collector 配置参考](https://opentelemetry.io/docs/collector/configuration/)
