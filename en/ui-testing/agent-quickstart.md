---
title: Start with a coding agent
---

# Start with a coding agent

Use your AI coding agent (Claude Code, Cursor, Codex, OpenCode, or Antigravity) to set up, write, and run Softprobe tests or Blackbox tracing from one sentence.

## Install the plugin or skills

Install the `softprobe-blackbox` plugin (includes skills and hosted Blackbox MCP), or install only the skills:

::: code-group

```text [Claude Code]
/plugin marketplace add softprobe/softprobe-plugin
/plugin install softprobe-blackbox@softprobe
```

```bash [OpenCode]
opencode plugin add @softprobe/opencode-blackbox
```

```bash [Cursor, Codex, or Antigravity (skills only)]
npx skills add softprobe/softprobe-plugin -g -y
```

:::

For UI-only tests without backend assertions, you do not need an Explorer account, MCP login, or an `INGESTION_KEY`.

## Pick a prompt by task

Open your project repository in your coding agent and send the prompt for your task:

| Task | How it works | Prompt | Account needed |
|---|---|---|---|
| **Test web UI** | Plain-English `agent.act()` steps cached in `.e2e/cache/` or Playwright, no app changes | `"Write and run a real UI test with Softprobe for this app's primary user flow"` | None |
| **Test mobile UI** | Plain-English or deterministic mobile UI tests with `@softprobe/e2e/mobile` or Maestro | `"Write and run a real mobile UI test with Softprobe for this app's primary user flow"` | None |
| **Validate UI and backend APIs** | UI tests that also assert downstream HTTP calls with `trace.outboundHttp` | `"Set up Blackbox UI tests with backend API validation for this repo"` | 1-click OAuth |
| **Generate a test from a recorded session** | Deterministic Playwright or mobile test built from an Explorer session | `"Generate an E2E test from https://blackbox.softprobe.ai/explorer?session=ses_..."` | 1-click OAuth |
| **Trace backend APIs** | Full-payload backend HTTP and database tracing with `obi.yaml` or OTLP | `"Set up Blackbox API tracing for this backend"` | 1-click OAuth |
| **Observe AI agents** | End-to-end agent sessions with LLM prompts, completions, and tool payloads | `/blackbox:setup` or `"Set up Blackbox for this repo"` | 1-click OAuth |

## What the agent does

- **For UI-only tasks:** The agent inspects your routes and screens, picks a primary user flow automatically, installs `@softprobe/e2e` or mobile test dependencies, writes and runs a real test, and shows how to add more flows, backend `trace.outboundHttp` checks, or recorded-session tests next.
- **For Cloud Blackbox tasks:** The agent checks MCP login, guides a 1-click browser sign-in if needed, ensures your workspace and retrieves the Workspace Ingestion Key with `bootstrap_project` (or `get_ingestion_key`), saves `INGESTION_KEY` to `.env.local` after checking `.gitignore`, configures the detected SDK or `obi.yaml` with `service.name` and optional `agent.name`, and verifies ingestion with a live request or connectivity check.

## Related guides

- [Your first web UI test](/en/ui-testing/classic-web-first-test)
- [Generate tests from recorded sessions](/en/ui-testing/from-sessions)
- [Blackbox quick start](/en/blackbox/getting-started)
- [Investigate with a coding agent](/en/blackbox/coding-agent-skills)
