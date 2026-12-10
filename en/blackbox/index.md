---
title: Softprobe Blackbox
---

# Softprobe Blackbox

Capture full-stack web, CLI, and AI agent sessions locally or in [Softprobe Explorer](https://explorer.softprobe.ai). Inspect browser DOM replay, HTTP request and response bodies, LLM generations, tool calls, and Findings in one place, and replay captured traces as deterministic regression cases.

Blackbox ships as a single executable (`blackbox`) backed by DuckLake/Parquet and embeds the Explorer UI, OTLP ingest (`:4318` / `:4317`), MCP server (`/mcp` and `blackbox mcp`), and portable YAML trace replay (`blackbox pull` / `blackbox replay`), alongside [Managed Cloud](https://explorer.softprobe.ai) and multi-role Kubernetes deployments.

## Start here

1. **[Quick start](/en/blackbox/getting-started).** Install `blackbox`, start a zero-auth local daemon with `blackbox up`, run commands via `blackbox run`, or connect Managed Cloud with `softprobe-blackbox`.
2. **[Self-host Blackbox](/en/blackbox/self-hosting).** Run the zero-auth local binary (`blackbox up`), Docker Compose, or the role-split Kubernetes Helm chart (`deploy/helm/sp-backend`).
3. **[Investigate with a coding agent](/en/blackbox/coding-agent-skills).** Connect `blackbox mcp` (`stdio` or `/mcp`) or `softprobe-blackbox` across Claude Code, Codex, Cursor, OpenCode, and Antigravity.
4. **[Start with a coding agent](/en/ui-testing/agent-quickstart).** Pick a one-sentence prompt by task (UI testing, API tracing, or AI agent observability).
5. **[End-to-end session tracing with payloads](/en/blackbox/end-to-end-session-tracing).** Run the pre-instrumented single-container Travel OTA demo (`vercel-ai-blackbox`, `langgraph-py-blackbox`, or `google-adk-py-blackbox`) in one `docker run` command.
6. **[Concepts](/en/blackbox/concepts).** Learn how Sessions, Steps, `gen_ai.conversation.id`, and Findings fit together.

## Instrument your app

| Stack | Integration guide | SDK / API reference |
|-------|-------------------|---------------------|
| **Browser + backend HTTP bodies** | [End-to-end session tracing](/en/blackbox/end-to-end-session-tracing#use-your-own-app) | [`@softprobe/web-record`](/en/blackbox/reference/softprobe-js#softprobe-web-record) |
| **Vercel AI SDK (Node.js)** | [Vercel AI SDK](/en/blackbox/vercel-ai-sdk) | [`@softprobe/vercel-ai-sdk`](/en/blackbox/reference/softprobe-js#softprobe-vercel-ai-sdk) |
| **LangChain or LangGraph** | [LangChain and LangGraph](/en/blackbox/langchain) | [`@softprobe/langchain`](/en/blackbox/reference/softprobe-js#softprobe-langchain), [`softprobe.langchain`](/en/blackbox/reference/softprobe-py#langchain-and-langgraph-softprobe-langchain) |
| **OpenCode** | [OpenCode](/en/blackbox/opencode) | [`@softprobe/opencode-plugin`](/en/blackbox/reference/softprobe-js#softprobe-opencode-plugin) |
| **Custom JS, Python, or OpenAI apps** | [Quick start](/en/blackbox/getting-started#direct-otlp-export-for-existing-opentelemetry-apps) | [`@softprobe/tracing`](/en/blackbox/reference/softprobe-js#softprobe-tracing), [`softprobe-py`](/en/blackbox/reference/softprobe-py) |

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
