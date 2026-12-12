---
title: Query sessions with DataFusion
---

# Query sessions with DataFusion

Use the Iceberg table provider to query Blackbox sessions with DataFusion. The metadata bridge points to the original DuckLake files, so DataFusion reads them in place with zero warehouse data copies.

## Read scalar session data through Iceberg

Python DataFusion 54.0.0 read the original Blackbox Parquet files through the existing unpartitioned Iceberg metadata. The example uses PyIceberg 0.12.0 and pyiceberg-core 0.11.0. The provider is built for DataFusion major version 54. A DataFusion 55.0.0 process rejected its table-provider ABI.

Use a flushed DuckLake snapshot with an existing [Iceberg metadata bridge](/en/blackbox/query/iceberg) and read-only storage access. The example projects the span IDs, service, HTTP route, status and bodies from a temporary metadata document on your machine. It uses the original Iceberg manifests and reads the original warehouse files. The verification matched all 71 ordered spans and 14 HTTP body pairs in DuckDB at source snapshot 57, with the same two original Parquet files in the Iceberg scan plan. [Runnable DataFusion verification](https://github.com/softprobe/blackbox/tree/feat/rc/examples/iceberg#read-scalar-session-data-with-datafusion)

Use the [read-only DuckDB query](/en/blackbox/query/duckdb) for the full schema, nanosecond timestamp filters and unflushed DuckLake data.

## Check native DuckLake compatibility

Blackbox stores span attributes in `VARIANT` columns. DataFusion 56.0.0 with `datafusion-ducklake` 0.10.0 listed the Blackbox table through the original PostgreSQL catalog. It returned `Unsupported DuckLake type: variant` during planning for both a span ID projection and a row count. [DataFusion DuckLake type support](https://docs.rs/crate/datafusion-ducklake/0.10.0/source/COMPATIBILITY.md)
