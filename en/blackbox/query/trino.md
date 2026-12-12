---
title: Query sessions with Trino
---

# Query sessions with Trino

Query live data through a compatible catalog, or read a [bounded Parquet export](/en/blackbox/query/export-parquet) of the Travel OTA session.

Install a Trino DuckLake connector that supports your Trino version, DuckLake catalog version, and table schema. Configure its catalog connection and storage access for the workspace. Use the catalog name from your Trino configuration in the query.

Replace `ducklake.main.traces` with the registered table name for your workspace. Replace `session-123` with a session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM ducklake.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Trino DuckLake connector setup](https://ducklake.select/docs/stable/#list-of-ducklake-clients)

If your workspace already [exposes its tables through Iceberg](/en/blackbox/query/iceberg), [configure Trino’s Iceberg catalog](https://trino.io/docs/current/connector/iceberg.html) and use its catalog and namespace in the same query.

## Read a Parquet export

Place the exported file in a storage location available to your Trino cluster. Register that location as an external Parquet table in the Hive catalog with the columns emitted by the export. Use a directory dedicated to this export so the query scans only that file. [Trino Hive connector](https://trino.io/docs/current/connector/hive.html)

Run the following against your registered table:

```sql
SELECT trace_id, span_id, service_name, http_request_path, http_response_status_code
FROM hive.telemetry.travel_session
ORDER BY start_ns, trace_id, span_id;
```

Compare the ordered span IDs and the search, booking and pay-and-issue paths with Explorer. The export remains fixed until you produce and register a newer copy.
