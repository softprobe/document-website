---
title: 将 Grafana 连接到 Blackbox
---

# 将 Grafana 连接到 Blackbox

在 Grafana Explore 中使用同一个 Blackbox 查询地址搜索 trace 和日志。开始前，先采集应用的一条 trace 和一条日志。

1. 在 Grafana 中添加 **Tempo** 数据源查询 trace，再添加 **Loki** 数据源查询日志。
2. 将两个数据源的 URL 都设为 Blackbox 查询服务地址。如果 Grafana 和 Blackbox 同主机运行，且 Grafana 在容器外，可使用 `http://127.0.0.1:8090`。如果 Grafana 在容器中或另一台主机上运行，请使用 Grafana 服务端能够访问的地址。
3. 对于需要认证的部署，添加自定义 `Authorization` header，值设为 `Bearer <WORKSPACE_API_KEY>`。请使用有查询权限的工作区 API Key。
4. 打开 **Explore**，选择 Tempo 数据源并打开一个已知的 trace ID。接着选择 Loki 数据源，将 `{service_name="travel-ota"}` 中的服务名换成已发送日志的服务名并运行。时间范围需覆盖采集时间。

如果 **Save & test** 报告 `Tempo echo endpoint returned status 404`，请在 **Explore** 中用已知的 trace ID 验证 Tempo 数据源。Grafana 使用单独的 echo 端点执行健康检查。

如需过滤结果，参见[用 TraceQL 查询 trace](/zh/blackbox/query/traceql)和[用 LogQL 查询日志](/zh/blackbox/query/logql)。

[配置 Grafana Tempo 数据源](https://grafana.com/docs/grafana/latest/datasources/tempo/configure-tempo-data-source/) · [配置 Grafana Loki 数据源](https://grafana.com/docs/grafana/latest/datasources/loki/)
