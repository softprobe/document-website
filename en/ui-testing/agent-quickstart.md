---
title: Start with a coding agent
---

# Start with a coding agent

Use your AI coding agent (Claude Code, Cursor, Codex, OpenCode, or Antigravity) to scaffold, configure, write, and verify Softprobe tests or Blackbox observability from a single sentence.

## 1. Install the Softprobe plugin or skills

Install the `softprobe-blackbox` plugin (includes skills and hosted Blackbox MCP) or install only the skills:

::: code-group

```text [Claude Code]
/plugin marketplace add softprobe/softprobe-plugin
/plugin install softprobe-blackbox@softprobe
```

```bash [OpenCode]
opencode plugin add @softprobe/opencode-blackbox
```

```bash [Cursor / Codex / Antigravity (skills only)]
npx skills add softprobe/softprobe-plugin -g -y
```

:::

For UI-only tests without backend assertions, no Explorer account, MCP login, or `INGESTION_KEY` is required.

## 2. Pick your prompt by role and goal

Paste one sentence into your coding agent inside your project repository:

| User | Task | Preferred method | One-sentence prompt | Account needed |
|---|---|---|---|---|
| **Tester** | Test web UI | Zero-instrumentation UI tests (`@softprobe/e2e` / Playwright) | `"Set up Softprobe UI tests for this web app"` | None |
| **Tester** | Test mobile UI | Zero-instrumentation mobile UI tests (`@softprobe/e2e/mobile` / Maestro) | `"Set up Softprobe mobile UI tests for this app"` | None |
| **Tester / Dev** | Test web or mobile UI + API | UI testing with API call validation (`trace.outboundHttp`) | `"Set up Blackbox UI tests with backend API validation for this repo"` | 1-click OAuth |
| **Tester / Dev** | Test web or mobile UI + API from session | Deterministic Playwright / mobile test from recorded Explorer session | `"Generate an E2E test from https://explorer.softprobe.ai?session=ses_..."` | 1-click OAuth |
| **Dev** | Test API & backend services | Full-payload backend tracing (`obi.yaml` / OTLP) | `"Set up Blackbox API tracing for this backend"` | 1-click OAuth |
| **Dev** | Observe AI agents | E2E agent sessions with LLM/tool payloads | `/blackbox:setup` or `"Set up Blackbox for this repo"` | 1-click OAuth |

## 3. What happens next

- **Zero-instrumentation UI paths (rows 1 and 2):** Your agent inspects the repo, installs `@softprobe/e2e` or mobile test tooling, writes a runnable starter test, and runs it locally until it passes.
- **Cloud Blackbox paths (rows 3 to 6):** Your agent checks MCP auth, guides a 1-click browser sign-in if needed, provisions your workspace and agent with `bootstrap_project`, saves `INGESTION_KEY` to `.env.local` (verifying `.gitignore`), wires the matching SDK or `obi.yaml`, and verifies ingestion with a live request or connectivity ping.

## Related guides

- [Your first web UI test](/en/ui-testing/classic-web-first-test)
- [Generate tests from recorded sessions](/en/ui-testing/from-sessions)
- [Blackbox quick start](/en/blackbox/getting-started)
- [Investigate with a coding agent](/en/blackbox/coding-agent-skills)
