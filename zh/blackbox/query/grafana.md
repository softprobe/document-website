---
title: 将 Grafana 连接到 Blackbox
---

# 将 Grafana 连接到 Blackbox

在 Grafana Explore 中使用同一个 Blackbox 查询地址搜索 trace 和日志。开始前，先采集一次 [Travel OTA 会话](/zh/blackbox/end-to-end-session-tracing)，并记录它的 UTC 时间范围。

1. 在 Grafana 中添加 **Tempo** 数据源查询 trace，再添加 **Loki** 数据源查询日志。
2. 将两个数据源的 URL 都设为 Blackbox 查询服务地址。如果 Grafana 和 Blackbox 同主机运行，且 Grafana 在容器外，可使用 `http://127.0.0.1:8090`。如果 Grafana 在容器中或另一台主机上运行，请使用 Grafana 服务端能够访问的地址。
3. 对于需要认证的部署，添加自定义 `Authorization` header，值设为 `Bearer <WORKSPACE_API_KEY>`。请使用有查询权限的工作区 API Key。需要选择特定工作区时，另加 `X-Workspace-Id`。
4. 打开 **Explore**，在 Tempo 中运行 `{ resource.service.name = "travel-ota" }`，打开付款出票的 trace。如果已采集演示应用的日志，在 Loki 中运行 `{service_name="travel-ota"} |= "processing payment"`。使用会话的时间范围，核对付款日志和付款 span 的 trace ID 与 span ID。

Tempo 的 **Save & test** 会请求 `GET /api/echo`。支持该端点的 Blackbox 查询服务会返回 200 和 `echo`。如果旧版返回 `Tempo echo endpoint returned status 404`，可在 **Explore** 中用已知的 trace ID 验证查询。

如需过滤结果，参见[用 TraceQL 查询 trace](/zh/blackbox/query/traceql)和[用 LogQL 查询日志](/zh/blackbox/query/logql)。

[配置 Grafana Tempo 数据源](https://grafana.com/docs/grafana/latest/datasources/tempo/configure-tempo-data-source/) · [配置 Grafana Loki 数据源](https://grafana.com/docs/grafana/latest/datasources/loki/)
