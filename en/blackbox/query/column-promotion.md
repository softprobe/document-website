---
title: Speed up queries with column promotion
---

# Speed up queries with column promotion

Promote attributes you filter or group by often into typed columns. For example, turn an `order.id` span attribute into an `order_id` column you can query directly. Blackbox keeps the original attributes and writes promoted values into their own columns on new rows. Queries can scan the typed values directly and skip row groups that fall outside a filter.

In TheLake’s benchmark, grouping by a promoted workflow column ran **about 3× to 6× faster** across three workload sizes. [Column promotion benchmark](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#2-workspace-column-promotion-promoted-vs-variant-sql--sml-read-scaling)

## Promote the demo booking ID

1. Complete a [Travel OTA booking](/en/blackbox/end-to-end-session-tracing) and open its checkout spans in an isolated, self-hosted workspace with a PostgreSQL catalog. Record the session ID and the `bookingId` from a captured JSON response for booking, order lookup, or pay and issue.
2. Add this entry under `columns` in the active `traces` promotion manifest. Keep the other entries for that table. For a deployment using the built-in columns, start with the [Blackbox default manifest](https://github.com/softprobe/blackbox/blob/main/config/softprobe-promotion.yaml). Save the complete manifest as `promotion.yaml`.

```yaml
  - name: order_id
    type: string
    nullable: true
    source:
      from: http_response_body
      json_path: $.bookingId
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

After the response reports `applied: true`, complete a second booking. Replace `NEW_SESSION_ID` and `NEW_BOOKING_ID` with the observed values, then run this query in [Explorer SQL](/en/blackbox/query/explorer#run-sql-in-explorer). The results include the captured responses that carry that booking ID.

```sql
SELECT session_id, trace_id, span_id, order_id
FROM traces
WHERE session_id = 'NEW_SESSION_ID' AND order_id = 'NEW_BOOKING_ID'
ORDER BY trace_id, span_id;
```

Use the original response as a fallback for rows captured before promotion. Replace `OLD_SESSION_ID` and `NEW_SESSION_ID` with the two session IDs. Earlier rows have a null `order_id` but still return the booking ID in `booking_id`.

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

[Promotion manifest and apply API](https://github.com/softprobe/thelake/blob/main/docs/how-to/promotion.md)
