---
title: Query sessions with Databricks
---

# Query sessions with Databricks

Use an existing Iceberg catalog that publishes metadata for the original DuckLake files. In Unity Catalog, create a foreign catalog for the external catalog, such as AWS Glue. Authorize read access to the original object paths. Databricks documents Unity Catalog and Databricks Runtime 16.4 LTS or later for foreign Iceberg tables. Use compute that supports the types in your published schema. [Iceberg requirements](https://docs.databricks.com/aws/en/iceberg/#requirements) · [AWS Glue federation](https://docs.databricks.com/aws/en/query-federation/hms-federation-glue)

The Blackbox demo's managed-engine comparison is pending. Use a compatible Iceberg catalog for these steps and [query DuckLake directly with DuckDB](/en/blackbox/query/duckdb) for the verified demo path.

In Databricks SQL, substitute your registered table and the session ID and UTC bounds from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM blackbox_lake.telemetry.traces
WHERE session_id = 'session-123'
  AND `timestamp` >= TIMESTAMP_NTZ '2026-12-12 06:12:00'
  AND `timestamp` < TIMESTAMP_NTZ '2026-12-12 06:15:00'
ORDER BY `timestamp`, trace_id, span_id;
```
