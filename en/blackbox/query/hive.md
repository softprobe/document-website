---
title: Query sessions with Hive
---

# Query sessions with Hive

Hive 4.2.1 verified the original Blackbox files with a scalar Iceberg schema and Parquet Java 1.18.2 first on the Hive classpath. The bundled reader fails on the original Parquet footer. The Hive Iceberg storage handler also rejects the full schema's `timestamp_ns` column. Use DuckDB or Trino for typed nanosecond time filters. [DuckDB](./duckdb.md) · [Trino](./trino.md)

## Register the original files

Generate a scalar HadoopTables overlay from the existing unpartitioned Iceberg v2 snapshot and use the same original manifests and objects. The verified Docker example prepends the released Parquet reader. Give Hive read access to the existing object paths and to the projected metadata on the host. [Run the Hive example](https://github.com/softprobe/blackbox/tree/feat/rc/examples/iceberg#read-scalar-session-data-with-hive)

In Hive, use a table location that contains the overlay's `metadata` directory. For a local HiveServer2 run, use the non-vectorized reader with local MapReduce.

```sql
SET hive.vectorized.execution.enabled=false;
SET hive.execution.engine=mr;
SET mapreduce.framework.name=local;
SET hive.exec.mode.local.auto=true;

CREATE EXTERNAL TABLE telemetry.traces
STORED BY 'org.apache.iceberg.mr.hive.HiveIcebergStorageHandler'
LOCATION 'file:///tmp/hive-traces'
TBLPROPERTIES ('iceberg.catalog' = 'location_based_table',
               'external.table.purge' = 'false');
```

## Verify the session

Replace the table name and session ID with the ones from your workspace.

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM telemetry.traces
WHERE session_id = '12345678-1234-1234-1234-123456789abc'
ORDER BY trace_id, span_id;

SELECT file_path FROM telemetry.traces.files;
```

At source snapshot 57, the verifier matched 71 Travel OTA spans and 14 HTTP body pairs with direct read-only DuckLake. The Hive Iceberg files table matched all six original snapshot paths.
