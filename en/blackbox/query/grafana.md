---
title: Connect Grafana to Blackbox
---

# Connect Grafana to Blackbox

Use Grafana Explore to search traces and logs from the same Blackbox endpoint. Start with a captured trace from your [Travel OTA session](/en/blackbox/end-to-end-session-tracing). Use the same UTC window when you query logs.

1. In Grafana, add a **Tempo** data source for traces and a **Loki** data source for logs.
2. Set both data source URLs to your Blackbox query server. For local Blackbox, use `http://127.0.0.1:8090` when Grafana runs on the same host outside a container. If Grafana runs on another host or in a container, use an address its server can reach.
3. For an authenticated deployment, configure a custom `Authorization` header with value `Bearer <WORKSPACE_API_KEY>`. Use a workspace API key with query access. Add `X-Workspace-Id` when you need to select a specific workspace.
4. Open **Explore**. Choose Tempo and run `{ resource.service.name = "travel-ota" }`. Open the pay-and-issue trace. If you collected the demo application logs, choose Loki and run `{service_name="travel-ota"} |= "processing payment"`. Use the session’s time range and match the log’s trace and span IDs to the payment.

Tempo **Save & test** calls `GET /api/echo`. A Blackbox query server with this endpoint returns 200 and `echo`. If an older build reports `Tempo echo endpoint returned status 404`, verify the query in **Explore** with the known trace ID.

To filter results, follow [Search traces with TraceQL](/en/blackbox/query/traceql) or [Search logs with LogQL](/en/blackbox/query/logql).

[Grafana Tempo data source setup](https://grafana.com/docs/grafana/latest/datasources/tempo/configure-tempo-data-source/) · [Grafana Loki data source setup](https://grafana.com/docs/grafana/latest/datasources/loki/)
