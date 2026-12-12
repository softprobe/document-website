---
title: 用列提升加速查询
---

# 用列提升加速查询

将经常用于筛选或分组的属性提升为有类型的列。例如，将 span 属性 `order.id` 提升为可直接查询的 `order_id` 列。Blackbox 保留原始属性，并在新写入的记录中填充专用列。查询可以直接读取有类型的值，并跳过不符合过滤条件的行组。

TheLake 的基准测试覆盖三种负载规模。使用提升后的工作流列进行分组，查询速度提升了**约 3 到 6 倍**。[列提升基准测试](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#2-workspace-column-promotion-promoted-vs-variant-sql--sml-read-scaling)

## 提升演示预订 ID

1. 在使用 PostgreSQL Catalog 的隔离自托管工作区中，完成一次 [Travel OTA 预订](/zh/blackbox/end-to-end-session-tracing)并打开对应的结账 span。记录会话 ID，以及预订、订单查询或付款出票的 JSON 响应中的 `bookingId`。
2. 在当前生效的 `traces` 提升清单的 `columns` 下添加以下条目，并保留该表的其他条目。如果部署使用内置列，可从 [Blackbox 默认清单](https://github.com/softprobe/blackbox/blob/main/config/softprobe-promotion.yaml)开始。将完整清单保存为 `promotion.yaml`。

```yaml
  - name: order_id
    type: string
    nullable: true
    source:
      from: http_response_body
      json_path: $.bookingId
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

返回 `applied: true` 后，完成第二次预订。用实际会话 ID 和预订 ID 替换 `NEW_SESSION_ID` 和 `NEW_BOOKING_ID`，然后在 [Explorer SQL](/zh/blackbox/query/explorer#run-sql-in-explorer)中运行以下查询。结果会包含携带该预订 ID 的响应。

```sql
SELECT session_id, trace_id, span_id, order_id
FROM traces
WHERE session_id = 'NEW_SESSION_ID' AND order_id = 'NEW_BOOKING_ID'
ORDER BY trace_id, span_id;
```

查询提升前写入的行时，可从原始响应中读取预订 ID。将 `OLD_SESSION_ID` 和 `NEW_SESSION_ID` 替换为两次会话的 ID。旧行的 `order_id` 为 NULL，`booking_id` 仍会返回预订 ID。

```sql
WITH bookings AS (
  SELECT session_id, trace_id, span_id, order_id,
         COALESCE(order_id, json_extract_string(
           TRY_CAST(http_response_body AS JSON), '$.bookingId'
         )) AS booking_id
  FROM traces
  WHERE session_id IN ('OLD_SESSION_ID', 'NEW_SESSION_ID')
)
SELECT * FROM bookings WHERE booking_id IS NOT NULL
ORDER BY session_id, trace_id, span_id;
```

[提升清单与应用 API](https://github.com/softprobe/thelake/blob/main/docs/how-to/promotion.md)
