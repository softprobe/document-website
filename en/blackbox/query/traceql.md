---
title: Search traces with TraceQL
---

# Search traces with TraceQL

Find the REST operations in your captured [Travel OTA session](/en/blackbox/end-to-end-session-tracing) through Blackbox's Tempo-compatible API. Choose the time window of your run.

Paste this selector into [Grafana Explore](/en/blackbox/query/grafana) with your Tempo data source.

```text
{ resource.service.name = "travel-ota" }
```

On a local Blackbox server, you can run the same search from the terminal.

```bash
curl -fsS -G http://127.0.0.1:8090/api/search \
  --data-urlencode 'q={ resource.service.name = "travel-ota" }' \
  --data-urlencode 'limit=20'
```

For an authenticated server, use its query URL and add `-H "Authorization: Bearer $BLACKBOX_API_KEY"` with a workspace key. Choose a time range that includes the request. Open a matching trace in Grafana or look up its ID at `/api/v2/traces/<trace-id>`.

Blackbox supports selectors for service, span attributes, status, and duration. See [Tempo API and TraceQL compatibility](https://github.com/softprobe/thelake/blob/main/docs/compat/tempo.md) for supported predicates and operators.
