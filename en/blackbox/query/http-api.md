---
title: Query sessions with the HTTP API
---

# Query sessions with the HTTP API

Pull recorded sessions into scripts, support tools, and internal applications. Search by time, user, agent, or model, then fetch the session or trace that contains the calls and captured payloads you need. Run DuckDB SQL over HTTP with isolated workspace storage.

## Choose your query URL

The examples use `http://127.0.0.1:8090` after you run [Blackbox locally](/en/blackbox/getting-started#run-on-your-machine). For a self-hosted server, use its base URL. For session, trace, and span queries in Managed Cloud, use `https://explorer.softprobe.ai/api/thelake`. On an authenticated deployment, add `-H "Authorization: Bearer $BLACKBOX_API_KEY"` to each request and set `BLACKBOX_API_KEY` to a workspace API key with query access.

## Find your Travel OTA session

Run the [Travel OTA v3.0.0 demo](/en/blackbox/end-to-end-session-tracing). Set `from` and `to` to the UTC window that contains your search, booking and pay-and-issue steps.

```bash
BLACKBOX_URL=http://127.0.0.1:8090

curl -fsS "$BLACKBOX_URL/v1/sessions/search" \
  -H 'Content-Type: application/json' \
  --data '{
    "from": "2026-12-12T14:00:00Z",
    "to": "2026-12-12T15:00:00Z",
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

## Run DuckDB SQL over HTTP {#run-duckdb-sql}

Send a `SELECT` to `POST /v1/query/sql` on Blackbox with isolated workspace storage. This works with the SQLite catalog used by `blackbox up` and with [self-hosted PostgreSQL in isolated mode](/en/blackbox/self-hosting). For shared workspaces, use the session, trace, and span queries in this guide.

This example groups calls by service and HTTP status. Replace `session-123` with your session ID. Adjust the time bounds to include the session if it is older than 24 hours.

```bash
curl -fsS "$BLACKBOX_URL/v1/query/sql" \
  -H 'Content-Type: application/json' \
  --data-binary @- <<'JSON'
{
  "sql": "SELECT service_name, http_response_status_code, count(*) AS spans FROM traces WHERE session_id = 'session-123' AND timestamp >= CAST((now() AT TIME ZONE 'UTC') - INTERVAL 24 HOUR AS TIMESTAMP_NS) AND timestamp < CAST(now() AT TIME ZONE 'UTC' AS TIMESTAMP_NS) GROUP BY service_name, http_response_status_code ORDER BY spans DESC LIMIT 20"
}
JSON
```

The response contains `columns`, `rows`, and `row_count`. You can also [run SQL in Softprobe Explorer](/en/blackbox/query/explorer#run-sql-in-explorer) or [connect DuckDB directly to your DuckLake catalog](/en/blackbox/query/duckdb).

## Search traces, spans, and logs

| To | Use |
| --- | --- |
| Search traces within a time range | `POST /v1/traces/search` |
| Search spans across services or within a session | `POST /v1/spans/search` |
| Read the browser screen recording for a session | `GET /v1/sessions/{session_id}/recording` |
| Read the attributes and captured payload for a specific span | `GET /v1/spans/{span_id}` |
| Search traces with TraceQL or logs with LogQL | [Tempo-compatible API](/en/blackbox/query/traceql), [Loki-compatible API](/en/blackbox/query/logql) |

For interactive investigation, [open the session in Softprobe Explorer](/en/blackbox/query/explorer) or [ask your coding agent via MCP](/en/blackbox/query/mcp).
