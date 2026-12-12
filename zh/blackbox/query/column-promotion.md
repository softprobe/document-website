---
title: 用列提升加速查询
---

# 用列提升加速查询

将经常用于筛选或分组的属性提升为有类型的列。例如，将 span 属性 `order.id` 提升为可直接查询的 `order_id` 列。Blackbox 保留原始属性，并在新写入的记录中填充专用列。查询可以直接读取有类型的值，并跳过不符合过滤条件的行组。

TheLake 的基准测试覆盖三种负载规模。使用提升后的工作流列进行分组，查询速度提升了**约 3 到 6 倍**。[列提升基准测试](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#2-workspace-column-promotion-promoted-vs-variant-sql--sml-read-scaling)

## 提升订单 ID

1. 采集一条包含 `order.id` 的结账 span，例如值为 `order-123`。选择目标 span 上已存在的属性。[添加 span 属性](/zh/blackbox/instrumentation/session-attributes)
2. 如果[自托管 Blackbox](/zh/blackbox/self-hosting) 使用 PostgreSQL Catalog，请打开 `traces` 表当前生效的提升清单。如果部署使用内置 trace 列，以 [Blackbox 默认清单](https://github.com/softprobe/blackbox/blob/main/config/softprobe-promotion.yaml)为起点。将下面的条目添加到 `columns` 下，保留该表已有的其他列，并将完整清单保存为 `promotion.yaml`。

```yaml
  - name: order_id
    type: string
    nullable: true
    source:
      from: attribute
      key: order.id
```

## 应用配置并查询

将 `BLACKBOX_URL` 设为服务的管理 API 地址，将 `BLACKBOX_API_KEY` 设为具有工作区管理权限的 Key。将完整清单和部署配置一起保存，在启动 Blackbox 后应用。如果服务器仅监听回环地址并启用本地认证，可以省略授权 header。

```bash
jq -n --rawfile manifestYaml promotion.yaml '{manifestYaml: $manifestYaml}' \
  | curl -fsS "$BLACKBOX_URL/v1/promotions/apply" \
      -H "Authorization: Bearer $BLACKBOX_API_KEY" \
      -H 'Content-Type: application/json' \
      --data-binary @-
```

返回 `applied: true` 后，再发送一条带有 `order.id` 的 span。打开 [Explorer SQL](/zh/blackbox/query/explorer#run-sql-in-explorer)，通过专用列查询。

```sql
SELECT session_id, trace_id, span_id, timestamp
FROM traces
WHERE order_id = 'order-123'
  AND timestamp >= CAST((now() AT TIME ZONE 'UTC') - INTERVAL 24 HOUR AS TIMESTAMP_NS)
  AND timestamp < CAST(now() AT TIME ZONE 'UTC' AS TIMESTAMP_NS)
ORDER BY timestamp DESC
LIMIT 20;
```

如果查询涵盖列提升之前采集的数据，可用 `COALESCE(order_id, CAST(attributes['order.id'] AS VARCHAR))` 回退到原始属性。[提升清单与应用 API](https://github.com/softprobe/thelake/blob/main/docs/how-to/promotion.md)
