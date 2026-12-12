---
title: Query sessions with Presto
---

# Query sessions with Presto

Use the Presto Iceberg connector to query the existing workspace files through a compatible catalog. Start with a live catalog integration. [Iceberg catalog integration](/en/blackbox/query/iceberg)

Presto 0.300 read snapshot metadata for the Travel OTA fixture. Its session query failed to plan because the connector could not map the source table’s `timestamp_ns` column. The DuckIceLake version tested also returned a namespace error when Presto checked for a view that did not exist. Use the live DuckLake or Trino Iceberg query for this fixture. [DuckDB](/en/blackbox/query/duckdb) · [Trino](/en/blackbox/query/trino)

## Configure a compatible REST catalog

Set the catalog endpoint and warehouse name. Give Presto read access to the metadata catalog and the object paths it references. The query assumes this configuration is saved as `iceberg.properties`.

```properties
connector.name=iceberg
iceberg.catalog.type=rest
iceberg.rest.uri=https://catalog.example.com
iceberg.catalog.warehouse=blackbox
```

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_response_status_code,
       http_request_body, http_response_body
FROM iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

[Presto Iceberg setup](https://prestodb.github.io/docs/current/connector/iceberg.html#rest-catalog)
