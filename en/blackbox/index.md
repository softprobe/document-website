---
title: Softprobe Blackbox
---

# Softprobe Blackbox

**Full-fidelity, end-to-end session tracing for AI agents, web apps, and backend services.**

When a user session goes wrong, start with what the user saw and follow it to the request that failed. In [Softprobe Explorer](https://explorer.softprobe.ai), replay the browser session, inspect model inputs and outputs, and follow tool calls into backend traces with full HTTP request and response bodies.

Send traces and logs from your existing OpenTelemetry-compatible instrumentation over OTLP, directly or through a Collector. Blackbox uses `session.id` to group a user journey and trace IDs to connect the calls across services in Session Graph.

The clue you need is often in a request body or a model response. Keeping that level of detail at scale can be expensive, so many tracing tools sample traces or drop payloads. Blackbox builds on [thelake](https://github.com/softprobe/thelake), an open-source real-time data lake that makes full-fidelity session storage practical with compressed Parquet.

The **Trajectory** shows what happened in order. The **Session Graph** connects browser actions, agent steps, and backend calls. Follow the evidence across every instrumented layer and open the exact response behind a failure, even when you revisit the session days later.

## Watch a session in Explorer {#watch-a-session-in-explorer}

Follow a flight search from the traveler's browser to the airline's response. The recording shows what the traveler saw, Trajectory exposes the model's input and tool results, and Session Graph opens the HTTP request and response behind the search.

<video controls playsinline preload="none" poster="/videos/blackbox/session-walkthrough.webp" aria-label="Blackbox flight-search walkthrough" style="display: block; width: 100%; height: auto; border-radius: 8px;">
  <source src="/videos/blackbox/session-walkthrough.mp4" type="video/mp4">
  <track kind="captions" src="/videos/blackbox/session-walkthrough.en.vtt" srclang="en" label="English" default>
</video>

## Use your existing tools {#use-your-existing-tools}

- **Keep your OpenTelemetry setup.** [Send OTLP directly](/en/blackbox/how-to/send-otlp-directly) · [Forward with a Collector](/en/blackbox/how-to/send-otlp-with-collector)
- **Keep using Grafana.** Explore Blackbox traces and logs with Grafana's Tempo and Loki data sources through the compatible query APIs. [Loki and Tempo compatibility](https://github.com/softprobe/thelake/tree/main/docs/compat)
- **Use your analytics stack.** With access to your DuckLake catalog, query session data in DuckDB. Export the results as Parquet for analysis in engines such as Apache Spark or Trino. [Query DuckLake with DuckDB](https://github.com/softprobe/thelake/blob/main/docs/how-to/adhoc-duckdb.md) · [Export to Parquet](https://duckdb.org/docs/stable/guides/file_formats/parquet_export)

## Start here

1. **[Quick start](/en/blackbox/getting-started).** Start the Blackbox executable on your machine or connect your app to Managed Cloud.
2. **[Start with a coding agent](/en/ui-testing/agent-quickstart).** Pick a one-sentence prompt by task (UI testing, API tracing, or AI agent observability).
3. **[Blackbox how-tos](/en/blackbox/workflows).** Follow a failed request from first capture to investigation and sharing.
4. **[Self-host Blackbox](/en/blackbox/self-hosting).** Use the same executable as a server with a PostgreSQL catalog.
5. **[End-to-end session tracing with payloads](/en/blackbox/end-to-end-session-tracing).** Run the pre-instrumented single-container Travel OTA demo (`vercel-ai-blackbox`, `langgraph-py-blackbox`, or `google-adk-py-blackbox`) in one `docker run` command.
6. **[Concepts](/en/blackbox/concepts).** Learn how Sessions, Steps, `gen_ai.conversation.id`, and Findings fit together.

## Instrument your app

| Stack | Integration guide | SDK / API reference |
|-------|-------------------|---------------------|
| **Browser + backend HTTP bodies** | [End-to-end session tracing](/en/blackbox/end-to-end-session-tracing#use-your-own-app) | [`@softprobe/web-record`](/en/blackbox/reference/softprobe-js#softprobe-web-record) |
| **Vercel AI SDK (Node.js)** | [Vercel AI SDK](/en/blackbox/vercel-ai-sdk) | [`@softprobe/vercel-ai-sdk`](/en/blackbox/reference/softprobe-js#softprobe-vercel-ai-sdk) |
| **LangChain or LangGraph** | [LangChain and LangGraph](/en/blackbox/langchain) | [`@softprobe/langchain`](/en/blackbox/reference/softprobe-js#softprobe-langchain), [`softprobe.langchain`](/en/blackbox/reference/softprobe-py#langchain-and-langgraph-softprobe-langchain) |
| **OpenCode** | [OpenCode](/en/blackbox/opencode) | [`@softprobe/opencode-plugin`](/en/blackbox/reference/softprobe-js#softprobe-opencode-plugin) |
| **Custom JS, Python, or OpenAI apps** | [OpenTelemetry configuration](/en/blackbox/configuration#send-telemetry) | [`@softprobe/tracing`](/en/blackbox/reference/softprobe-js#softprobe-tracing), [`softprobe-py`](/en/blackbox/reference/softprobe-py) |

## Investigate Sessions

After your app sends telemetry, connect [Blackbox MCP](/en/blackbox/coding-agent-skills) in Claude Code, Codex, Cursor, OpenCode, or Antigravity to query Sessions, spans, and traces over OAuth. You can also [generate UI tests from recorded sessions](/en/ui-testing/from-sessions) in `@playwright/test` or `e2e` and verify backend outbound HTTP calls in CI.

## Label sessions

Open a session and select the **Labels** tab to record what happened and what should have happened. Open a label card, or use **Manage labels** to define a question, value type, choices or numeric bounds. The latest saved value for each configured field is the current session label. Expand **Add note or evidence** to add a note, then select **Save label**. Each label is saved individually.

Existing definitions also appear as labels. Changing a definition creates a new version; existing scores keep their original definition. Saved annotations appear with their target and any recorded author. Labels describe the recording; an expected result describes what the reviewer believes should happen. Neither runs an evaluation.

For example, label a session's outcome as **Failed** and record `lookup_order` as the expected tool. A failed outcome helps find regression examples; the expected tool gives an evaluation a concrete behavior to check. When testing a new agent run, supply any necessary test data or mocks as part of your own evaluation.

Use the SQL page to query and export score records for your own evaluation workflow. That export contains query results; it does not create a frozen dataset. Review exported data for sensitive content before sharing it.

## Other Softprobe products

| Product | Use when |
|---------|----------|
| **[UI Testing](/en/ui-testing/)** | You want repeatable `@playwright/test` or zero-LLM `e2e` browser tests generated from recorded sessions or plain English. |
| **[Lisa](/en/lisa/)** | You want an AI QA agent to evaluate sessions against owner-approved policies. |
| **[Arex](/en/arex/)** | You run Java record and replay regression tests with the JVM agent. |
