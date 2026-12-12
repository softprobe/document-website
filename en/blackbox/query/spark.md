---
title: Query sessions with Spark
---

# Query sessions with Spark

Use Spark's JDBC reader with DuckDB to query the existing DuckLake catalog. DuckDB reads the original warehouse files with read-only access. Spark receives the bounded query result. This path was verified with Spark 4.1.4, DuckDB JDBC 2.0.1.0 and a PostgreSQL catalog with S3 storage.

Create a local SQL setup file that loads the extensions, configures read-only storage access and [attaches the catalog as `blackbox`](/en/blackbox/query/duckdb#connect-to-a-postgresql-catalog). Restrict the file to your user if it contains credentials. Make it available to the process running this local Spark example.

Save the following as `query-session.py`. Replace the SQL setup path, table schema, source snapshot ID, session ID and UTC window with values for your workspace. Use UTC bounds ending in `Z`, with up to nine fractional digits.

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Blackbox session query").getOrCreate()

sql = """
SELECT trace_id, span_id, parent_span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body,
       epoch_ns(timestamp) AS timestamp_ns, filename AS source_file
FROM blackbox.telemetry.traces AT (VERSION => 57)
WHERE session_id = 'SESSION_ID'
  AND timestamp >= CAST('FROM_UTC' AS TIMESTAMP_NS)
  AND timestamp < CAST('TO_UTC' AS TIMESTAMP_NS)
"""
result = (
    spark.read.format("jdbc")
    .option("driver", "org.duckdb.DuckDBDriver")
    .option("url", "jdbc:duckdb:;session_init_sql_file=/absolute/path/read-only.sql")
    .option("query", sql)
    .option("TimeZone", "UTC")
    .load()
    .orderBy("trace_id", "span_id")
)
result.show(truncate=False)
spark.stop()
```

Run the example with the matching JDBC driver:

```sh
spark-submit --master 'local[2]' --packages org.duckdb:duckdb_jdbc:2.0.1.0 query-session.py
```

Compare the span IDs and payloads with the same snapshot in DuckDB. The `source_file` column identifies the original warehouse object for the span, when the row is in a data file.

## Read a published snapshot with native Spark {#read-a-published-snapshot-with-native-spark}

Spark 4.1.4 with Iceberg 1.12.0 can read the trace IDs, HTTP statuses and body strings through a scalar Iceberg schema. Use the [native Spark verification example](https://github.com/softprobe/blackbox/blob/feat/rc/examples/iceberg/README.md#read-scalar-session-data-with-native-spark) with an unpartitioned Iceberg metadata snapshot. The example passes the existing manifests to Spark and uses its Parquet row reader. Spark reads the original DuckLake files directly and checks the reported path for every span against DuckDB.

Use the JDBC example above for the complete schema or nanosecond timestamp predicates.

## Check connector compatibility

The MotherDuck Spark connector supports DuckLake writes. For the Blackbox traces schema, both Spark 4.0.1 and 4.1.4 with the Iceberg 1.12.0 runtime rejected the Iceberg `timestamp_ns` type during planning. Use a Spark JDBC read for this schema. [MotherDuck connector scope](https://github.com/motherduckdb/ducklake-spark#limitations) · [Iceberg Spark types](https://iceberg.apache.org/docs/latest/spark-writes/)

Spark 4.3.0 previews nanosecond timestamp types. The released Iceberg 1.12.0 Spark runtimes target Spark 3.5, 4.0 and 4.1. Use the verified JDBC path until a Spark 4.3 Iceberg runtime has been qualified against the original Blackbox schema. [Spark 4.3 release notes](https://spark.apache.org/releases/spark-release-4-3-0.html) · [Iceberg 1.12.0 support](https://iceberg.apache.org/blog/apache-iceberg-1.12.0-release/)
