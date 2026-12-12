---
title: Speed up queries with column promotion
---

# Speed up queries with column promotion

Promote attributes you filter or group by often into typed columns. For example, turn an `order.id` span attribute into an `order_id` column you can query directly. Blackbox keeps the original attributes and writes promoted values into their own columns on new rows. Queries can scan the typed values directly and skip row groups that fall outside a filter.

In TheLake’s benchmark, grouping by a promoted workflow column ran **about 3× to 6× faster** across three workload sizes. [Column promotion benchmark](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#2-workspace-column-promotion-promoted-vs-variant-sql--sml-read-scaling)

## Promote an order ID

1. Capture a checkout span with an `order.id` attribute, such as `order-123`. Pick a key that already appears on the spans you want to query. [Add span attributes](/en/blackbox/instrumentation/session-attributes)
2. For a [self-hosted Blackbox server](/en/blackbox/self-hosting) with a PostgreSQL catalog, start with the active promotion manifest for your `traces` table. Blackbox’s [default manifest](https://github.com/softprobe/blackbox/blob/main/config/softprobe-promotion.yaml) is the starting point for a deployment using its built-in trace columns. Add the entry below under `columns` and keep the other entries for that table. Save the complete manifest as `promotion.yaml`.

```yaml
  - name: order_id
    type: string
    nullable: true
    source:
      from: attribute
      key: order.id
```

## Apply and query the column

Set `BLACKBOX_URL` to the server’s admin API base URL and `BLACKBOX_API_KEY` to a key with workspace admin access. Keep the complete manifest with your deployment and apply it after starting Blackbox. For a loopback server using local authentication, you can omit the authorization header.

```bash
jq -n --rawfile manifestYaml promotion.yaml '{manifestYaml: $manifestYaml}' \
  | curl -fsS "$BLACKBOX_URL/v1/promotions/apply" \
      -H "Authorization: Bearer $BLACKBOX_API_KEY" \
      -H 'Content-Type: application/json' \
      --data-binary @-
```

After the response reports `applied: true`, send a new span with `order.id`. In [Explorer SQL](/en/blackbox/query/explorer#run-sql-in-explorer), query the promoted column.

```sql
SELECT session_id, trace_id, span_id, timestamp
FROM traces
WHERE order_id = 'order-123'
  AND timestamp >= CAST((now() AT TIME ZONE 'UTC') - INTERVAL 24 HOUR AS TIMESTAMP_NS)
  AND timestamp < CAST(now() AT TIME ZONE 'UTC' AS TIMESTAMP_NS)
ORDER BY timestamp DESC
LIMIT 20;
```

For a query that includes rows captured before promotion, use the original attribute as a fallback with `COALESCE(order_id, CAST(attributes['order.id'] AS VARCHAR))`. [Promotion manifest and apply API](https://github.com/softprobe/thelake/blob/main/docs/how-to/promotion.md)
