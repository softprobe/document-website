---
title: 用 DuckDB 查询会话
---

# 用 DuckDB 查询会话

用 DuckDB 查询工作区当前的 DuckLake 快照。先采集一个会话，再从 Explorer 复制会话 ID。要在浏览器中运行 SQL，请打开 [Explorer 的内置 SQL 页面](/zh/blackbox/query/explorer#run-sql-in-explorer)。

## 打开 Catalog

在运行 `blackbox up` 的主机上打开 DuckDB，并使用与 Blackbox 版本兼容的 DuckLake 和 SQLite 扩展。将示例中的绝对路径替换为 `catalog.sqlite` 的实际位置。默认位置是 `~/.blackbox/catalog.sqlite`，如果指定了 `--data-dir`，文件会放在该目录下。

```sql
INSTALL ducklake;
LOAD ducklake;
INSTALL sqlite;
LOAD sqlite;
ATTACH 'ducklake:sqlite:/absolute/path/to/catalog.sqlite' AS blackbox (READ_ONLY);
SHOW ALL TABLES;
```

如果使用 Blackbox 随附的扩展，请在版本匹配的 DuckDB 中用 `LOAD '/absolute/path/to/lib/ducklake.duckdb_extension'` 替换前两条语句。

把查询中的 Catalog、Schema 和表名换成上一步返回的 `traces` 位置。示例使用 `main` Schema。将 `session-123` 换成 Explorer 中的会话 ID。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM blackbox.main.traces
WHERE session_id = 'session-123'
LIMIT 20;
```

对[自托管的 PostgreSQL Catalog](/zh/blackbox/self-hosting)，使用工作区的 Catalog Schema 和仓库路径，并让 DuckDB 拥有两者的读取权限。在共享存储中，同时按 `workspace_id` 和 `session_id` 过滤。直接查询 Catalog 时使用你的数据库和存储权限。[PostgreSQL Catalog 配置](https://github.com/softprobe/thelake/blob/main/docs/how-to/adhoc-duckdb.md)

## 准备 Parquet 快照 {#prepare-a-parquet-snapshot}

如果要在其他 Parquet 读取工具中查询同一个会话，可以将已提交的记录写入文件。查询时使用同一个 Catalog，并在需要时加上工作区过滤条件。选择一个尚未使用的输出路径。

```sql
COPY (
  SELECT session_id, trace_id, span_id, service_name, http_response_status_code,
         http_request_body, http_response_body
  FROM blackbox.main.traces
  WHERE session_id = 'session-123'
) TO 'traces.parquet' (FORMAT PARQUET);
```

将文件放到引擎可以读取的存储位置。查询表快照时，使用支持 DuckLake 或 Iceberg 的引擎，以便根据 Catalog 元数据判定压缩合并或删除后的有效记录。

[DuckLake Catalog 选项](https://www.ducklake.select/docs/stable/duckdb/usage/choosing_a_catalog_database)
