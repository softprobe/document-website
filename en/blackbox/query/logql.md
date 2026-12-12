---
title: Search logs with LogQL
---

# Search logs with LogQL

Find application logs for the [Travel OTA demo](/en/blackbox/end-to-end-session-tracing) through Blackbox's Loki-compatible query API. Collect the demo's application logs separately and set their OpenTelemetry `service.name` resource attribute to `travel-ota`.

In [Grafana Explore](/en/blackbox/query/grafana), choose your Loki data source and use the demo's service name. Add a line filter for a message that actually appears in your logs.

```text
{service_name="travel-ota"}
```

On a local Blackbox server, query the last hour from the terminal.

```bash
curl -fsS -G http://127.0.0.1:8090/loki/api/v1/query_range \
  --data-urlencode 'query={service_name="travel-ota"}' \
  --data-urlencode 'since=1h' \
  --data-urlencode 'limit=20'
```

For an authenticated server, use its query URL and add `-H "Authorization: Bearer $BLACKBOX_API_KEY"` with a workspace key. If a matching log includes a trace ID, use it to open the trace in Grafana.

Blackbox supports stream selectors, line filters, and JSON or logfmt parsing with field filters. See [Loki API and LogQL compatibility](https://github.com/softprobe/thelake/blob/main/docs/compat/loki.md) for the supported stages.
