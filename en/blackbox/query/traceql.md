---
title: Search traces with TraceQL
---

# Search traces with TraceQL

Find error spans in a service through Blackbox's Tempo-compatible query API. Run a request that records an error span and note the service name.

Paste this selector into [Grafana Explore](/en/blackbox/query/grafana) with your Tempo data source, replacing `checkout` with your OpenTelemetry service name.

```text
{ resource.service.name = "checkout" && status = error }
```

On a local Blackbox server, you can run the same search from the terminal.

```bash
curl -fsS -G http://127.0.0.1:8090/api/search \
  --data-urlencode 'q={ resource.service.name = "checkout" && status = error }' \
  --data-urlencode 'limit=20'
```

For an authenticated server, use its query URL and add `-H "Authorization: Bearer $BLACKBOX_API_KEY"` with a workspace key. Choose a time range that includes the request. Open a matching trace in Grafana or look up its ID at `/api/v2/traces/<trace-id>`.

Blackbox supports selectors for service, span attributes, status, and duration. See [Tempo API and TraceQL compatibility](https://github.com/softprobe/thelake/blob/main/docs/compat/tempo.md) for supported predicates and operators.
