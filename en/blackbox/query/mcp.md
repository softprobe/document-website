---
title: Query sessions with MCP
---

# Query sessions with MCP

Ask your coding agent to find a recorded session, follow it across services, and show the exact span that explains what happened. Blackbox MCP lets the agent read session summaries, traces, logs, and captured payloads in the same conversation where you work on the code.

[Connect your agent to local Blackbox](/en/blackbox/getting-started#connect-local-mcp) or [connect and sign in to Managed Cloud](/en/blackbox/coding-agent-skills). For Managed Cloud, tell the agent which workspace to query when you have access to more than one.

## Find a session from a time window

Try this prompt with a time window that covers the activity you want to inspect.

```text
Use Blackbox to find sessions with errors from the last hour. Open the
most recent match, identify the failing service and operation, and read
the captured response on the failing span. Give me the session ID,
trace ID, and span ID so I can check the evidence in Explorer.
```

Add an agent name or user ID if you know it. Use [Softprobe Explorer](/en/blackbox/query/explorer) to open the resulting session and inspect the cited call in Session Graph.

## Look up related evidence

| What you want to find | MCP tools |
| --- | --- |
| Sessions in a time window, filtered by error, user, agent, or model | `search_sessions` |
| A known session and its calls across services | `get_session`, `get_session_spans` |
| Spans for a service, a full trace, or the captured payload for one span | `search_spans`, `get_trace`, `get_span` |
| Logs correlated with a session or trace | `logs_by_session`, `logs_by_trace` |

## Follow up with DuckDB SQL

Ask your agent to find the session and its time bounds with MCP, then use those values in a SQL query. With isolated workspace storage, an agent with terminal access can submit the query to the [HTTP SQL endpoint](/en/blackbox/query/http-api#run-duckdb-sql) on your local or self-hosted Blackbox server.

```text
Use Blackbox MCP to find the latest session with errors in the last hour.
Then run a DuckDB SQL query through my Blackbox HTTP API to count
its spans by service and HTTP status. Show the counts and the session ID.
```

[Investigate a session you already have](/en/blackbox/how-to/investigate-with-mcp) or [query from a script with the HTTP API](/en/blackbox/query/http-api).
