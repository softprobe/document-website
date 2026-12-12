---
title: Query sessions with the HTTP API
---

# Query sessions with the HTTP API

Pull recorded sessions into scripts, support tools, and internal applications. Search by time, user, agent, or model, then fetch the session or trace that contains the calls and captured payloads you need.

## Choose your query URL

The examples use `http://127.0.0.1:8090` after you run [Blackbox locally](/en/blackbox/getting-started#run-on-your-machine). For a self-hosted server, use its base URL. For Managed Cloud, use `https://explorer.softprobe.ai/api/thelake`. On an authenticated deployment, add `-H "Authorization: Bearer $BLACKBOX_API_KEY"` to each request and set `BLACKBOX_API_KEY` to a workspace API key with query access.

## Find sessions with errors

Set `from` and `to` to a UTC time range that contains your captured traffic.

```bash
BLACKBOX_URL=http://127.0.0.1:8090

curl -fsS "$BLACKBOX_URL/v1/sessions/search" \
  -H 'Content-Type: application/json' \
  --data '{
    "from": "2026-12-12T14:00:00Z",
    "to": "2026-12-12T15:00:00Z",
    "has_errors": true,
    "limit": 20
  }'
```

Each entry in `items` includes the `session_id`, start time, and error count. To read another page, send the returned `next_cursor` as `cursor` with the same filters.

## Open a session and follow a trace

Replace `session-123` with a `session_id` from the search results. URL-encode the ID if it contains reserved characters.

```bash
curl -fsS "$BLACKBOX_URL/v1/sessions/session-123"
```

The session includes spans and their trace IDs. To open a full trace, replace the example ID below with the trace ID of the call you want to inspect.

```bash
curl -fsS "$BLACKBOX_URL/v1/traces/4bf92f3577b34da6a3ce929d0e0e4736"
```

## Search traces, spans, and logs

| To | Use |
| --- | --- |
| Search traces within a time range | `POST /v1/traces/search` |
| Search spans across services or within a session | `POST /v1/spans/search` |
| Read the attributes and captured payload for a specific span | `GET /v1/spans/{span_id}` |
| Search traces with TraceQL or logs with LogQL | [Tempo-compatible API](/en/blackbox/query/traceql), [Loki-compatible API](/en/blackbox/query/logql) |

For interactive investigation, [open the session in Softprobe Explorer](/en/blackbox/query/explorer) or [ask your coding agent via MCP](/en/blackbox/query/mcp).
