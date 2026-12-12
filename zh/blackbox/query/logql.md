---
title: 用 LogQL 查询日志
---

# 用 LogQL 查询日志

通过 Blackbox 兼容 Loki 的查询 API 查找失败请求的日志。发送 OpenTelemetry 日志时，将资源属性 `service.name` 设为要查看的服务名。

在 [Grafana Explore](/zh/blackbox/query/grafana) 中选择 Loki 数据源，换成你的服务名和要搜索的文本后运行。

```text
{service_name="checkout"} |= "timeout"
```

使用本地 Blackbox 时，可以在终端查询最近一小时。

```bash
curl -fsS -G http://127.0.0.1:8090/loki/api/v1/query_range \
  --data-urlencode 'query={service_name="checkout"} |= "timeout"' \
  --data-urlencode 'since=1h' \
  --data-urlencode 'limit=20'
```

如果服务需要认证，请使用该服务的查询地址，并添加 `-H "Authorization: Bearer $BLACKBOX_API_KEY"`，传入工作区 API Key。如果匹配的日志带有 trace ID，可以用它在 Grafana 中打开对应的 trace。

Blackbox 支持日志流选择、文本过滤，以及解析 JSON 或 logfmt 后按字段过滤。支持的操作见 [Loki API 与 LogQL 兼容性](https://github.com/softprobe/thelake/blob/main/docs/compat/loki.md)。
