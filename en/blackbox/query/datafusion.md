---
title: Query sessions with DataFusion
---

# Query sessions with DataFusion

Use a [bounded Parquet export](/en/blackbox/query/export-parquet) of the Travel OTA session. The [DataFusion DuckLake connector](https://github.com/datafusion-contrib/datafusion-ducklake/blob/main/COMPATIBILITY.md#type-support) cannot read Blackbox's traces table because it contains `VARIANT` columns.

In DataFusion SQL, register the exported file and read the same trip. Replace the path with your copy:

```sql
CREATE EXTERNAL TABLE travel_session
STORED AS PARQUET
LOCATION '/absolute/path/to/travel-session.parquet';

SELECT trace_id, span_id, service_name, http_request_path, http_response_status_code
FROM travel_session
ORDER BY start_ns, trace_id, span_id;
```

Compare the trace IDs and REST paths for the search, booking and pay-and-issue spans with Explorer. This query reads the snapshot included in the export. [DataFusion external tables](https://datafusion.apache.org/user-guide/sql/ddl.html#create-external-table)
