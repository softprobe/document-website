---
title: Query sessions with Spark
---

# Query sessions with Spark

Use a [bounded export of the Travel OTA session](/en/blackbox/query/export-parquet) to read captured spans in Spark. The [MotherDuck DuckLake Spark connector](https://github.com/motherduckdb/ducklake-spark#limitations) currently supports writes only.

After exporting the session, make `travel-session.parquet` available to the Spark driver and executors. In Spark SQL, replace the path with your copy and run:

```sql
SELECT trace_id, span_id, service_name, http_request_path, http_response_status_code
FROM parquet.`/absolute/path/to/travel-session.parquet`
ORDER BY start_ns, trace_id, span_id;
```

Compare the trace IDs and REST paths for the search, booking and pay-and-issue spans with Explorer. Run a new export to include later data. [Spark Parquet files](https://spark.apache.org/docs/latest/sql-data-sources-parquet.html)

If your workspace publishes tables through a compatible [Iceberg catalog](/en/blackbox/query/iceberg), [configure Spark for that catalog](https://iceberg.apache.org/docs/latest/spark-configuration/) and query the registered traces table by session ID.
