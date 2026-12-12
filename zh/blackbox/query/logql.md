---
title: 用 LogQL 查询日志
---

# 用 LogQL 查询日志

用 Blackbox 的 Loki 兼容 API 查询 [Travel OTA](/zh/blackbox/end-to-end-session-tracing)应用日志。请单独采集应用日志，并将 OpenTelemetry 资源属性 `service.name` 设为 `travel-ota`。

在 [Grafana Explore](/zh/blackbox/query/grafana) 中选择 Loki 数据源后使用演示的服务名。按需添加匹配实际日志内容的文本过滤条件。

```text
{service_name="travel-ota"}
```

使用本地 Blackbox 时，可以在终端查询最近一小时。

```bash
curl -fsS -G http://127.0.0.1:8090/loki/api/v1/query_range \
  --data-urlencode 'query={service_name="travel-ota"}' \
  --data-urlencode 'since=1h' \
  --data-urlencode 'limit=20'
```

如果服务需要认证，请使用该服务的查询地址，并添加 `-H "Authorization: Bearer $BLACKBOX_API_KEY"`，传入工作区 API Key。如果匹配的日志带有 trace ID，可以用它在 Grafana 中打开对应的 trace。

Blackbox 支持日志流选择、文本过滤，以及解析 JSON 或 logfmt 后按字段过滤。支持的操作见 [Loki API 与 LogQL 兼容性](https://github.com/softprobe/thelake/blob/main/docs/compat/loki.md)。
