---
title: Query sessions with Spark
---

# Query sessions with Spark

Use a DuckLake connector to query the existing catalog and files from Spark.

In Spark 3.x, install the MotherDuck DuckLake connector and configure `com.motherduck.spark.catalog.DuckLakeCatalog` for the workspace catalog. Use the PostgreSQL setup for a self-hosted catalog and give Spark access to the warehouse. Select the connector release that matches your Spark and Scala versions.

Replace `ducklake.main.traces` with the registered table name for your workspace. Replace `session-123` with a session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM ducklake.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Spark DuckLake connector setup](https://github.com/motherduckdb/ducklake-spark#postgres-ducklake-catalog)

If your workspace already [exposes its tables through Iceberg](/en/blackbox/query/iceberg), [configure Spark’s Iceberg catalog](https://iceberg.apache.org/docs/latest/spark-configuration/) and use its catalog and namespace in the same query.
