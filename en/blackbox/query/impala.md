---
title: Query sessions with Impala
---

# Query sessions with Impala

Impala can read compatible Iceberg tables in place. Impala `4.5.3` converts all columns when loading an Iceberg table and rejects the `timestamp_ns` and `variant` types in the Blackbox demo schema. Selecting only scalar columns in SQL still requires loading the complete table schema. [Impala Iceberg schema conversion](https://github.com/apache/impala/blob/4.5.3/fe/src/main/java/org/apache/impala/util/IcebergSchemaConverter.java#L71).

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
