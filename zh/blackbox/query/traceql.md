---
title: 用 TraceQL 查询 trace
---

# 用 TraceQL 查询 trace

使用 Blackbox 的 Tempo 兼容 API，查询 [Travel OTA 会话](/zh/blackbox/end-to-end-session-tracing)中的 REST 调用。选择实际运行的时间范围。

在 [Grafana Explore](/zh/blackbox/query/grafana) 中选中 Tempo 数据源后运行下面的查询。

```text
{ resource.service.name = "travel-ota" }
```

使用本地 Blackbox 时，也可以在终端运行同样的查询。

```bash
curl -fsS -G http://127.0.0.1:8090/api/search \
  --data-urlencode 'q={ resource.service.name = "travel-ota" }' \
  --data-urlencode 'limit=20'
```

如果服务需要认证，请使用该服务的查询地址，并添加 `-H "Authorization: Bearer $BLACKBOX_API_KEY"`，传入工作区 API Key。确保查询时间范围覆盖该次请求。在 Grafana 中打开匹配的 trace，或在 `/api/v2/traces/<trace-id>` 查询其详情。

Blackbox 支持按服务、span 属性、状态和耗时过滤。支持的过滤条件和运算符见 [Tempo API 与 TraceQL 兼容性](https://github.com/softprobe/thelake/blob/main/docs/compat/tempo.md)。
