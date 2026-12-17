---
title: Query sessions with MCP
---

# Query sessions with MCP

Ask your coding agent to find a recorded session, follow it across services, and show the exact span that explains what happened. Blackbox MCP lets the agent read session summaries, traces, logs, and captured payloads in the same conversation where you work on the code.

[Connect your agent to local Blackbox](/en/blackbox/getting-started#connect-local-mcp) or [connect and sign in to Managed Cloud](/en/blackbox/coding-agent-skills). The server speaks MCP `2026-07-28` and serves investigation skills with `io.modelcontextprotocol/skills`. For Managed Cloud, tell the agent which workspace to query when you have access to more than one.

## Find a session from a time window

Run the [Travel OTA demo](/en/blackbox/end-to-end-session-tracing). Replace `SESSION_ID` with the ID from Explorer and provide the UTC time window of the run.

```text
Use Blackbox to open my Travel OTA session SESSION_ID. Find its flight
search, booking and pay-and-issue spans in the UTC window of the run.
Show their trace IDs, span IDs and captured results so I can check the
same evidence in Explorer.
```

Add an agent name or user ID if you know it. Use [Softprobe Explorer](/en/blackbox/query/explorer) to open the resulting session and inspect the cited call in Session Graph.

## Look up related evidence

| What you want to find | MCP tools |
| --- | --- |
| Sessions in a time window, filtered by error, user, agent, or model | `search_sessions` |
| A known session and its calls across services | `get_session`, `get_session_spans` |
| The browser screen recording for a session | `get_session_ui_recording` |
| Spans for a service, a full trace, or the captured payload for one span | `search_spans`, `get_trace`, `get_span` |
| Logs correlated with a session or trace | `logs_by_session`, `logs_by_trace` |

Span tools omit screen recordings. Use `get_session_ui_recording` for the browser recording and `get_session_semantic_actions` for the click and page timeline.

## Follow up with DuckDB SQL

Ask your agent to find the session and its time bounds with MCP, then use those values in a SQL query. With isolated workspace storage, an agent with terminal access can submit the query to the [HTTP SQL endpoint](/en/blackbox/query/http-api#run-duckdb-sql) on your local or self-hosted Blackbox server.

```text
Use Blackbox MCP to open my Travel OTA session SESSION_ID and find its
UTC time bounds. Count its spans by service and HTTP status through my
Blackbox HTTP SQL endpoint. Show the counts and session ID.
```

[Investigate a session you already have](/en/blackbox/how-to/investigate-with-mcp) or [query from a script with the HTTP API](/en/blackbox/query/http-api).
