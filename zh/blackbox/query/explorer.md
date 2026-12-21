---
title: 在 Softprobe Explorer 中查询会话
---

# 在 Softprobe Explorer 中查询会话

Explorer 内置于 Blackbox。运行 `blackbox up` 后打开 `http://127.0.0.1:8090`，或访问你的自托管 Blackbox 地址或[托管云端](https://blackbox.softprobe.ai/explorer)。选择一个已采集遥测的工作区。

## 查找并打开会话

1. 打开 **Sessions**，将时间范围设为要排查的时段。如果知道是哪个 Agent 采集的，可以用 **Filter** 按 Agent 筛选。
2. 点击一行打开会话。如果已知会话 ID，将其粘贴到 **Session ID** 并点击 **Open**。
3. 打开 **Trajectory** 按顺序查看步骤，或通过 **Graph** 沿调用追踪对应的 span 与已采集的消息体。

[跟随录制会话，从浏览器操作追踪到后端响应](/zh/blackbox/how-to/investigate-a-failure)。

在**设置**的**语言**中选择 **English** 或 **中文**。Explorer 会在浏览器中保存你的选择。

打开已录制会话的**标签**页，可记录评审结果或预期行为。在**管理标签定义**中创建字段，然后展开该字段、填写值并点击**保存标注**。还可以添加备注，或将选中的 span 作为证据。

## 在 Explorer 中运行 SQL {#run-sql-in-explorer}

在侧栏打开 **SQL** 查询当前工作区。粘贴下面的查询，将 `session-123` 换成打开的会话 ID，再点击 **Run**。如果会话发生在 24 小时之前，请调整查询的时间范围。

```sql
SELECT trace_id, span_id, service_name, http_response_status_code
FROM traces
WHERE session_id = 'session-123'
  AND timestamp >= CAST((now() AT TIME ZONE 'UTC') - INTERVAL 24 HOUR AS TIMESTAMP_NS)
  AND timestamp < CAST(now() AT TIME ZONE 'UTC' AS TIMESTAMP_NS)
ORDER BY timestamp DESC
LIMIT 100;
```

通过返回的 trace ID 和 span ID 定位要检查的调用。点击 **Export CSV** 或 **Export JSONL** 可保存查询结果。
