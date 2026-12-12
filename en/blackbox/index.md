---
title: Softprobe Blackbox
---

# Softprobe Blackbox

Your business runs on software. How much of what happens inside it can you go back and see?

**Blackbox is a full-fidelity, end-to-end session tracing tool for AI agents, web apps, and backend services.**

It’s the flight recorder for your business. It keeps a record of what customers do, what models see and generate, which tools agents call, and what your services send back. Keep that record affordably at scale and learn which workflows succeed, where customers get stuck, and how your agents handle real requests.

- **Inspect the full session in [Softprobe Explorer](https://explorer.softprobe.ai).** Replay the browser session, read model inputs and outputs, and trace tool calls into backend traces with full HTTP request and response bodies. Trajectory shows what happened in order. Session Graph shows how the calls connect.
- **Work with your existing tools.** Send OpenTelemetry traces and logs over OTLP, directly or through a Collector. Query sessions in the built-in Explorer, explore traces and logs in Grafana with TraceQL and LogQL, or analyze open Parquet with DuckDB, Spark, Trino, ClickHouse, Databricks, Athena, BigQuery, and Snowflake.
- **Keep the evidence that used to cost too much to store.** Teams sample traces and drop payloads to control storage costs. Blackbox uses compressed Parquet to make it practical to retain full HTTP bodies, model messages, and tool results at scale. When you self-host, you choose where the evidence lives.
- **Speed up recurring queries.** Promote frequently queried attributes such as `user.id` or `order.id` to typed columns. TheLake’s benchmark measured **about 3× to 6× faster** workflow aggregations using a promoted column. [Column promotion](/en/blackbox/query/column-promotion) · [Benchmark](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#2-workspace-column-promotion-promoted-vs-variant-sql--sml-read-scaling)

## Watch a session in Explorer {#watch-a-session-in-explorer}

Follow a flight search from the traveler's browser to the airline's response. The recording shows what the traveler saw, Trajectory exposes the model's input and tool results, and Session Graph opens the HTTP request and response behind the search.

<video controls playsinline preload="none" poster="/videos/blackbox/session-walkthrough.webp" aria-label="Blackbox flight-search walkthrough" style="display: block; width: 100%; height: auto; border-radius: 8px;">
  <source src="/videos/blackbox/session-walkthrough.mp4" type="video/mp4">
  <track kind="captions" src="/videos/blackbox/session-walkthrough.en.vtt" srclang="en" label="English" default>
</video>

## Observability from first principles {#observability-from-first-principles}

**Capture the whole session. Query on demand.** Blackbox keeps the full record in low-cost object storage. Looking up a session by ID and time range keeps the read focused as your archive grows.

S3 Standard storage costs 2.3¢ per GB-month for the first 50 TB in US East (N. Virginia). [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/)

**What a gigabyte buys.** [TheLake](https://github.com/softprobe/thelake) is the open-source data lake that stores Blackbox sessions. In its December 8, 2026 benchmark, 32 writers stored 29,175,360 full-payload spans in 196.37 GB of compressed Parquet on Google Cloud Storage. At 160 spans per session, that’s about 1.1 MB per benchmark session. At the same density, 50 sessions would take about 54 MB. One gigabyte is more than 10 times that footprint. [TheLake benchmark and workload](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#1-sustained-full-payload-ingestion--single-session-read-1w-to-32w)

**What a lookup reads.** In the same benchmark, a session lookup skipped more than 99% of Parquet files and returned all 160 spans in 396 ms at warm p50. [TheLake session-read benchmark](https://github.com/softprobe/thelake/blob/main/docs/benchmarks/report.md#1-sustained-full-payload-ingestion--single-session-read-1w-to-32w)

## Query your sessions {#query-your-sessions}

- **Built-in Explorer.** [Find sessions and run SQL in Softprobe Explorer](/en/blackbox/query/explorer).
- **Agents and automation.** Ask your coding agent to find and inspect sessions with [MCP](/en/blackbox/query/mcp). Connect scripts and internal tools with the [HTTP API](/en/blackbox/query/http-api).
- **Traces and logs.** [Grafana](/en/blackbox/query/grafana), [TraceQL](/en/blackbox/query/traceql), [LogQL](/en/blackbox/query/logql)
- **Read DuckLake tables.** [DuckDB](/en/blackbox/query/duckdb), [Spark](/en/blackbox/query/spark), [Trino](/en/blackbox/query/trino), [DataFusion](/en/blackbox/query/datafusion)
- **Connect to Iceberg tables.** [ClickHouse](/en/blackbox/query/clickhouse), [Databricks](/en/blackbox/query/databricks), [Amazon Athena](/en/blackbox/query/athena), [BigQuery](/en/blackbox/query/bigquery), [Snowflake](/en/blackbox/query/snowflake), [Presto](/en/blackbox/query/presto), [Flink](/en/blackbox/query/flink), [Hive](/en/blackbox/query/hive), [Impala](/en/blackbox/query/impala), [StarRocks](/en/blackbox/query/starrocks), [Dremio](/en/blackbox/query/dremio)
- **Analyze in Python.** [Polars](/en/blackbox/query/polars)

A DuckLake client reads the catalog and queries the existing Parquet files in place. Start with [DuckDB](/en/blackbox/query/duckdb) or use a connector that supports your catalog version and storage. For Iceberg engines, [expose your tables through an Iceberg catalog](/en/blackbox/query/iceberg). We can help connect a bridge that reads the existing files. [DuckLake clients](https://ducklake.select/docs/stable/#list-of-ducklake-clients)

## Start here

1. **[Quick start](/en/blackbox/getting-started).** Start the Blackbox executable on your machine or connect your app to Managed Cloud.
2. **[Start with a coding agent](/en/ui-testing/agent-quickstart).** Pick a one-sentence prompt by task (UI testing, API tracing, or AI agent observability).
3. **[Blackbox how-tos](/en/blackbox/workflows).** Follow a failed request from first capture to investigation and sharing.
4. **[Self-host Blackbox](/en/blackbox/self-hosting).** Use the same executable as a server with a PostgreSQL catalog.
5. **[End-to-end session tracing with payloads](/en/blackbox/end-to-end-session-tracing).** Run the pre-instrumented single-container Travel OTA demo (`vercel-ai-blackbox`, `langgraph-py-blackbox`, or `google-adk-py-blackbox`) in one `docker run` command.
6. **[Concepts](/en/blackbox/concepts).** Learn how Sessions, Steps, `gen_ai.conversation.id`, and Findings fit together.

## Instrument your app {#instrument-your-app}

[Choose an instrumentation method](/en/blackbox/instrumentation/) for your AI framework, browser, language SDK, automatic instrumentation, or OBI. Each path shows how to get your first session into Explorer.

Already instrumented? [Send OTLP directly](/en/blackbox/how-to/send-otlp-directly) or [forward with a Collector](/en/blackbox/how-to/send-otlp-with-collector).

## Investigate Sessions

After your app sends telemetry, connect [Blackbox MCP](/en/blackbox/coding-agent-skills) in Claude Code, Codex, Cursor, OpenCode, or Antigravity to query Sessions, spans, and traces over OAuth. You can also [generate UI tests from recorded sessions](/en/ui-testing/from-sessions) in `@playwright/test` or `e2e` and verify backend outbound HTTP calls in CI.

## Label sessions

Open a session and select the **Labels** tab to record what happened and what should have happened. Open a label card, or use **Manage labels** to define a question, value type, choices or numeric bounds. The latest saved value for each configured field is the current session label. Expand **Add note or evidence** to add a note, then select **Save label**. Each label is saved individually.

Existing definitions also appear as labels. Changing a definition creates a new version; existing scores keep their original definition. Saved annotations appear with their target and any recorded author. Labels describe the recording; an expected result describes what the reviewer believes should happen. Neither runs an evaluation.

For example, label a session's outcome as **Failed** and record `lookup_order` as the expected tool. A failed outcome helps find regression examples; the expected tool gives an evaluation a concrete behavior to check. When testing a new agent run, supply any necessary test data or mocks as part of your own evaluation.

Use [Explorer’s SQL page](/en/blackbox/query/explorer#run-sql-in-explorer) to query and export score records for your own evaluation workflow. That export contains query results; it does not create a frozen dataset. Review exported data for sensitive content before sharing it.

## Other Softprobe products

| Product | Use when |
|---------|----------|
| **[UI Testing](/en/ui-testing/)** | You want repeatable `@playwright/test` or zero-LLM `e2e` browser tests generated from recorded sessions or plain English. |
| **[Lisa](/en/lisa/)** | You want an AI QA agent to evaluate sessions against owner-approved policies. |
| **[Arex](/en/arex/)** | You run Java record and replay regression tests with the JVM agent. |
