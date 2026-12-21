---
title: Query sessions in Softprobe Explorer
---

# Query sessions in Softprobe Explorer

Explorer is built into Blackbox. Open `http://127.0.0.1:8090` after running `blackbox up`, your self-hosted Blackbox URL, or [Managed Cloud](https://blackbox.softprobe.ai/explorer). Select a workspace with captured telemetry.

## Find and open a session

1. Open **Sessions**. Set the time range for the activity you’re investigating. Use **Filter** to narrow the list to an agent when you know which one captured the session.
2. Select a row to open it. If you already have a session ID, paste it into **Session ID** and select **Open**.
3. Open **Trajectory** to see the ordered steps or **Graph** to follow a call into its spans and captured payloads.

[Follow a recorded session from browser action to backend response](/en/blackbox/how-to/investigate-a-failure).

In **Settings**, choose **English** or **中文** under **Language**. Explorer remembers your choice in the browser.

On a recorded session, open **Labels** to save a review or expected behavior. Use **Manage labels** to define a field, then open its card, enter a value, and select **Save label**. You can add a note or attach the selected span as evidence.

## Run SQL in Explorer {#run-sql-in-explorer}

Open **SQL** in the sidebar to query your workspace. Paste this query, replace `session-123` with the session you opened, and select **Run**. Adjust the time bounds if the session is older than 24 hours.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM traces
WHERE session_id = 'session-123'
  AND timestamp >= CAST((now() AT TIME ZONE 'UTC') - INTERVAL 24 HOUR AS TIMESTAMP_NS)
  AND timestamp < CAST(now() AT TIME ZONE 'UTC' AS TIMESTAMP_NS)
ORDER BY timestamp DESC
LIMIT 100;
```

Use the returned trace and span IDs to identify the calls you want to inspect. Choose **Export CSV** or **Export JSONL** to save the result rows.
