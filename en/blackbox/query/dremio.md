---
title: Query sessions with Dremio
---

# Query sessions with Dremio

Dremio Software Enterprise provides the Iceberg REST Catalog source. Use it with an [Iceberg catalog integration](/en/blackbox/query/iceberg) that publishes metadata compatible with your Dremio release. The Blackbox demo catalog currently declares Iceberg v2 while exposing `timestamp_ns` and `variant`, which are Iceberg v3 types. This source and schema combination has yet to be verified in Dremio. [Iceberg type specification](https://iceberg.apache.org/spec/#version-3-extended-types-and-capabilities).

Add an **Iceberg REST Catalog** source named `blackbox_iceberg`. In **General**, enter the catalog endpoint. Keep **Use vended credentials** enabled when the catalog supplies temporary storage credentials. With separate read-only Amazon S3 credentials, turn it off and set `fs.s3a.aws.credentials.provider` to `org.apache.hadoop.fs.s3a.SimpleAWSCredentialsProvider` under **Catalog Properties**. Put `fs.s3a.access.key` and `fs.s3a.secret.key` under **Catalog Credentials**. Set any catalog-specific `warehouse`, `scope`, and `credential` values required by your deployment. [Dremio Iceberg REST configuration](https://docs.dremio.com/current/data-sources/lakehouse-catalogs/iceberg-rest-catalog/).

Replace the example table and `session-123` with your table name and the session ID from Explorer.

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM blackbox_iceberg.telemetry.traces
WHERE session_id = 'session-123'
LIMIT 20;
```
