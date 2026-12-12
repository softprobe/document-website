---
title: 用 TraceQL 查询 trace
---

# 用 TraceQL 查询 trace

通过 Blackbox 兼容 Tempo 的查询 API 查找服务中的错误 span。先触发一次会记录错误 span 的请求，并记下服务名。

在 [Grafana Explore](/zh/blackbox/query/grafana) 中选中 Tempo 数据源，把 `checkout` 换成你的 OpenTelemetry 服务名后运行查询。

```text
{ resource.service.name = "checkout" && status = error }
```

使用本地 Blackbox 时，也可以在终端运行同样的查询。

```bash
curl -fsS -G http://127.0.0.1:8090/api/search \
  --data-urlencode 'q={ resource.service.name = "checkout" && status = error }' \
  --data-urlencode 'limit=20'
```

如果服务需要认证，请使用该服务的查询地址，并添加 `-H "Authorization: Bearer $BLACKBOX_API_KEY"`，传入工作区 API Key。确保查询时间范围覆盖该次请求。在 Grafana 中打开匹配的 trace，或在 `/api/v2/traces/<trace-id>` 查询其详情。

Blackbox 支持按服务、span 属性、状态和耗时过滤。支持的过滤条件和运算符见 [Tempo API 与 TraceQL 兼容性](https://github.com/softprobe/thelake/blob/main/docs/compat/tempo.md)。
