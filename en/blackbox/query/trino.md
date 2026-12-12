---
title: Query sessions with Trino
---

# Query sessions with Trino

Use Trino's Iceberg connector and a [compatible Iceberg catalog](/en/blackbox/query/iceberg) to query the original DuckLake warehouse files in place, with zero warehouse data copies. The verified setup uses Trino 484 and the [patched DuckIceLake v2 example](https://github.com/softprobe/blackbox/tree/dd9a0d560fcacfda4c445020fe47492053fb2786/examples/iceberg) over an existing PostgreSQL DuckLake catalog and S3 warehouse. Configure the [Trino Iceberg connector](https://trino.io/docs/484/connector/iceberg.html) for the bridge and grant read-only access to the warehouse path.

Use the catalog and namespace from your Trino configuration. Find the source snapshot the bridge published for the table.

```sql
SELECT value AS ducklake_snapshot
FROM iceberg.telemetry."traces$properties"
WHERE key = 'ducklake.snapshot-id';
```

Use that snapshot in the session query. Replace `57` with the returned snapshot ID and set the session ID and UTC window from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code,
       http_request_body, http_response_body, "$path" AS source_file,
       CAST("timestamp" AS varchar) AS recorded_at
FROM iceberg.telemetry.traces FOR VERSION AS OF BIGINT '57'
WHERE session_id = 'SESSION_ID'
  AND "timestamp" >= TIMESTAMP '2026-12-12 06:12:36.872593000'
  AND "timestamp" < TIMESTAMP '2026-12-12 06:12:48.167631000'
ORDER BY trace_id, span_id;
```

Check each `source_file` against `ducklake_list_files` at the source snapshot, as shown in the [Iceberg guide](/en/blackbox/query/iceberg#verify-a-session-and-its-data-file). Use the same typed UTC bounds in DuckDB and compare the span IDs, recorded timestamps, HTTP statuses, and captured bodies.

## Check native DuckLake compatibility

Choose a native connector only after qualifying the catalog version and table schema. The normal Trino DuckLake 0.5.4 distribution refused the Blackbox DuckLake 1.1 catalog. A build of its experimental 1.1 read-only lane listed the tables but could not read span rows because the metadata page snapshot was unavailable in the owned view. The Iceberg path above was verified against the same warehouse. [Trino DuckLake candidate support](https://github.com/brikk/trino-ducklake/blob/v0.5.4/dev-docs/CATALOG-CANDIDATE.md)
