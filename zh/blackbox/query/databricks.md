---
title: 用 Databricks 查询会话
---

# 用 Databricks 查询会话

使用指向原始 DuckLake 文件的 Iceberg Catalog。在 Unity Catalog 中为 AWS Glue 等外部目录创建 Foreign Catalog，并为原始对象路径授予只读权限。Databricks 要求外部 Iceberg 表使用 Unity Catalog 和 Databricks Runtime 16.4 LTS 或更高版本。选择支持已发布表类型的计算环境。 [Iceberg 要求](https://docs.databricks.com/aws/en/iceberg/#requirements) · [AWS Glue 联合查询](https://docs.databricks.com/aws/en/query-federation/hms-federation-glue)

Blackbox 演示数据的托管引擎对照验证仍在进行。以下步骤需要兼容的 Iceberg Catalog。已验证的演示查询可[通过 DuckDB 直接读取 DuckLake](/zh/blackbox/query/duckdb)。

在 Databricks SQL 中，将示例表名、会话 ID 和 UTC 时间范围替换为 Explorer 中的实际值。

```sql
SELECT trace_id, span_id, service_name, http_request_path,
       http_response_status_code, http_request_body, http_response_body
FROM blackbox_lake.telemetry.traces
WHERE session_id = 'session-123'
  AND `timestamp` >= TIMESTAMP_NTZ '2026-12-12 06:12:00'
  AND `timestamp` < TIMESTAMP_NTZ '2026-12-12 06:15:00'
ORDER BY `timestamp`, trace_id, span_id;
```
