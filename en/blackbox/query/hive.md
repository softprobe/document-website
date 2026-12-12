---
title: Query sessions with Hive
---

# Query sessions with Hive

Hive can read compatible Iceberg tables in place. The Hive `4.2.1` storage handler rejects the `timestamp_ns` fields in the Blackbox demo schema during schema conversion. This applies even when the query selects only trace IDs, statuses, or bodies. [Hive Iceberg schema conversion](https://github.com/apache/hive/blob/rel/release-4.2.1/iceberg/iceberg-catalog/src/main/java/org/apache/iceberg/hive/HiveSchemaUtil.java#L358).

Hive 4.2.1 registered a scalar projection of the same snapshot. Its bundled Parquet 1.15.2 reader then failed while parsing the original file footer, even with vectorized reading disabled. Use [DuckDB](./duckdb.md) to query this Blackbox schema directly. [Hive reader compatibility](https://github.com/softprobe/dev/issues/609)

If a compatible table is already registered in the Hive Metastore, use its database and table name. For an existing compatible HadoopTables table, the Iceberg storage handler can register a Hive table over the existing metadata. Use the table root location that contains the Iceberg `metadata` directory. Give Hive read access to the original metadata and data files. [Hive external table registration](https://iceberg.apache.org/docs/latest/hive/#path-based-hadoop-tables).

```sql
CREATE EXTERNAL TABLE telemetry.traces
STORED BY 'org.apache.iceberg.mr.hive.HiveIcebergStorageHandler'
LOCATION 's3a://example-warehouse/telemetry/traces'
TBLPROPERTIES ('iceberg.catalog' = 'location_based_table',
               'external.table.purge' = 'false');
```

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```
