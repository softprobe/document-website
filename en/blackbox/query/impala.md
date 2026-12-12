---
title: Query sessions with Impala
---

# Query sessions with Impala

Impala can read compatible Iceberg tables in place. Impala `4.5.3` converts all columns when loading an Iceberg table and rejects the `timestamp_ns` and `variant` types in the Blackbox demo schema. Selecting only scalar columns in SQL still requires loading the complete table schema. [Impala Iceberg schema conversion](https://github.com/apache/impala/blob/4.5.3/fe/src/main/java/org/apache/impala/util/IcebergSchemaConverter.java#L71).

For the Blackbox demo, use the existing unpartitioned Iceberg v2 metadata and publish an eight-column scalar projection in a separate local HadoopTables directory. Configure Impala 4.5.3 to allow the projected table to follow its original object paths, then register that directory as an external table. The projection retains trace and span IDs, service names, HTTP paths and statuses, and both HTTP body columns. The verifier compares the session and original snapshot file paths to a read-only DuckLake query. Use [DuckDB](./duckdb.md) for the full schema and nanosecond timestamps. [Runnable Impala example](https://github.com/softprobe/blackbox/tree/01c9a736ece59a1b91a68accd567936fe5964edd/examples/iceberg#read-scalar-session-data-with-impala)

Connect Impala to the Hive Metastore that holds the compatible Iceberg table. If a compatible HadoopTables table remains outside that metastore, register it as an external table that points to its existing table root. Give Impala read access to the original metadata and data files. [Impala Iceberg registration](https://impala.apache.org/docs/build/html/topics/impala_iceberg.html#impala_iceberg__iceberg_create).

```sql
CREATE EXTERNAL TABLE telemetry.traces
STORED AS ICEBERG
LOCATION 's3a://example-warehouse/telemetry/traces'
TBLPROPERTIES ('iceberg.catalog' = 'hadoop.tables',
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
