---
title: Search logs with LogQL
---

# Search logs with LogQL

Find a message tied to a failing request using Blackbox's Loki-compatible query API. Send OpenTelemetry logs with a `service.name` resource attribute that matches the service you want to inspect.

In [Grafana Explore](/en/blackbox/query/grafana), choose your Loki data source and use this query with your service name and search text.

```text
{service_name="checkout"} |= "timeout"
```

On a local Blackbox server, query the last hour from the terminal.

```bash
curl -fsS -G http://127.0.0.1:8090/loki/api/v1/query_range \
  --data-urlencode 'query={service_name="checkout"} |= "timeout"' \
  --data-urlencode 'since=1h' \
  --data-urlencode 'limit=20'
```

For an authenticated server, use its query URL and add `-H "Authorization: Bearer $BLACKBOX_API_KEY"` with a workspace key. If a matching log includes a trace ID, use it to open the trace in Grafana.

Blackbox supports stream selectors, line filters, and JSON or logfmt parsing with field filters. See [Loki API and LogQL compatibility](https://github.com/softprobe/thelake/blob/main/docs/compat/loki.md) for the supported stages.
