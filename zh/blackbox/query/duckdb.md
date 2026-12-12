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

## 连接 PostgreSQL Catalog {#connect-to-a-postgresql-catalog}

对使用 PostgreSQL 的[自托管部署](/zh/blackbox/self-hosting)，以只读方式连接现有 Catalog。在 DuckDB 中安装兼容的 DuckLake 和 PostgreSQL 扩展。把主机、数据库、用户和元数据 Schema 换成工作区的实际配置。查询前，使用只读数据库账号，并配置仓库文件的读取权限。

```sql
LOAD postgres;
ATTACH 'ducklake:postgres:host=db.example.com dbname=ducklake user=blackbox_reader'
  AS blackbox (READ_ONLY, METADATA_SCHEMA 'workspace_catalog_schema');
SHOW ALL TABLES;
```

对 `SHOW ALL TABLES` 返回的 `traces` 表执行上面的会话查询。在共享仓库中，同时按 `workspace_id` 和 `session_id` 过滤。DuckLake 通过 Catalog 确定当前表快照，直接读取现有文件。[PostgreSQL Catalog 配置](https://github.com/softprobe/thelake/blob/main/docs/how-to/adhoc-duckdb.md) · [DuckLake 连接选项](https://www.ducklake.select/docs/stable/duckdb/usage/connecting)
