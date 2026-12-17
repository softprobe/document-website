---
title: Investigate with a coding agent
---

# Use Blackbox with a coding agent

Add the hosted MCP server `https://explorer.softprobe.ai/mcp` and sign in with your Explorer account. The server speaks MCP `2026-07-28`. It serves the investigation skills with `io.modelcontextprotocol/skills` on that same connection, plus 26 tools for Sessions, spans, traces, the browser screen recording, logs, semantic action timelines, services, agents, Workspace Ingestion Keys, Lisa triage, and project setup.

This is separate from **capture** (the `@softprobe/web-record` browser SDK, OBI, or AI framework SDKs). Capture records Sessions. The MCP server lets your coding agent **manage Workspace Ingestion Keys, bootstrap projects, and investigate Sessions**.

## 1. Add the MCP server

Register the server as `blackbox`. A client that speaks MCP `2026-07-28` loads skills from `skills/list`. Do not install a plugin or a local skill pack.

Use the client command or config below. For OpenCode, run the command from the project directory. OpenCode writes it to that project's config by default.

::: code-group

```bash [Claude Code]
claude mcp remove blackbox 2>/dev/null; claude mcp add --transport http blackbox https://explorer.softprobe.ai/mcp
```

```bash [Codex]
codex mcp add blackbox --url https://explorer.softprobe.ai/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox": {
      "url": "https://explorer.softprobe.ai/mcp"
    }
  }
}
```

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox": {
      "type": "http",
      "url": "https://explorer.softprobe.ai/mcp"
    }
  }
}
```

```json [Gemini CLI]
{
  "mcpServers": {
    "blackbox": {
      "httpUrl": "https://explorer.softprobe.ai/mcp"
    }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox --url https://explorer.softprobe.ai/mcp
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox": {
      "url": "https://explorer.softprobe.ai/mcp"
    }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox": {
      "serverUrl": "https://explorer.softprobe.ai/mcp"
    }
  }
}
```

:::

- **Cursor**: Save the JSON snippet in `.cursor/mcp.json` or `~/.cursor/mcp.json`, or select [Add Blackbox to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=Blackbox&config=eyJ1cmwiOiJodHRwczovL2V4cGxvcmVyLnNvZnRwcm9iZS5haS9tY3AifQ%3D%3D).
- **VS Code / GitHub Copilot**: Save the JSON snippet in `.vscode/mcp.json` (workspace) or your VS Code user `mcp.json`.
- **Gemini CLI**: Save the JSON snippet in `~/.gemini/settings.json` or `.gemini/settings.json`.
- **Antigravity (`agy`)**: Save the JSON snippet in `~/.gemini/config/mcp_config.json` (global) or `.agents/mcp_config.json` (workspace).
- **Windsurf**: Save the JSON snippet in `~/.codeium/windsurf/mcp_config.json`.

### Staging / development (`blackbox-staging`)

To use staging alongside production without overwriting your production login, register `https://explorer-staging.softprobe.ai/mcp` under `blackbox-staging`:

::: code-group

```bash [Claude Code]
claude mcp remove blackbox-staging 2>/dev/null; claude mcp add --transport http blackbox-staging https://explorer-staging.softprobe.ai/mcp
```

```bash [Codex]
codex mcp add blackbox-staging --url https://explorer-staging.softprobe.ai/mcp
```

```json [Cursor]
{
  "mcpServers": {
    "blackbox-staging": {
      "url": "https://explorer-staging.softprobe.ai/mcp"
    }
  }
}
```

```json [VS Code / Copilot]
{
  "servers": {
    "blackbox-staging": {
      "type": "http",
      "url": "https://explorer-staging.softprobe.ai/mcp"
    }
  }
}
```

```bash [Gemini CLI]
{
  "mcpServers": {
    "blackbox-staging": {
      "httpUrl": "https://explorer-staging.softprobe.ai/mcp"
    }
  }
}
```

```bash [OpenCode]
opencode mcp add blackbox-staging --url https://explorer-staging.softprobe.ai/mcp
```

```json [Antigravity]
{
  "mcpServers": {
    "blackbox-staging": {
      "url": "https://explorer-staging.softprobe.ai/mcp"
    }
  }
}
```

```json [Windsurf]
{
  "mcpServers": {
    "blackbox-staging": {
      "serverUrl": "https://explorer-staging.softprobe.ai/mcp"
    }
  }
}
```

:::

Sign in to `blackbox-staging` with the same client command using `blackbox-staging` as the server name (for example, `codex mcp login blackbox-staging`, `opencode mcp auth blackbox-staging`, or `/mcp` in Claude Code or Antigravity).

### Self-hosted local MCP (`blackbox-local`)

A local Blackbox process with `AUTH_MODE=local` serves the same protocol and skills at `http://127.0.0.1:8090/mcp` and does not ask you to sign in. See [Self-host Blackbox](/en/blackbox/self-hosting#_3-connect-local-mcp).

## 2. Sign in and verify access

Authenticate with your Explorer account in the browser:

::: code-group

```text [Claude Code]
/mcp
```

```bash [Codex]
codex mcp login blackbox
```

```bash [Cursor]
agent mcp enable blackbox && agent mcp login blackbox
```

```bash [OpenCode]
opencode mcp auth blackbox
```

```text [Antigravity]
/mcp
```

:::

- **Claude Code**: Run `/mcp` in Claude Code and authorize `blackbox` with your Explorer account in the browser.
- **Codex**: Run `codex mcp login blackbox` and complete Explorer sign-in in the browser.
- **Cursor**: Run `agent mcp enable blackbox && agent mcp login blackbox` from the terminal (or open **Customize → MCPs** in Cursor and choose **Sign in**). You can manage and inspect the server from the terminal with `agent mcp`:

| Command | Purpose |
|---------|---------|
| `agent mcp list` | Display configured servers, transport types, and current status |
| `agent mcp list-tools blackbox` | List tools and parameters exposed by Blackbox MCP |
| `agent mcp login blackbox` | Authenticate with Blackbox MCP through the browser OAuth flow |
| `agent mcp enable blackbox` | Approve and mount Blackbox MCP for the agent |
| `agent mcp disable blackbox` | Unload Blackbox MCP so the agent ignores it |

- **OpenCode**: Run `opencode mcp list` to confirm `blackbox` is registered, then run `opencode mcp auth blackbox` and complete Explorer sign-in in the browser. Add the server from the project directory if `opencode mcp list` does not show it.
- **Antigravity (`agy`)**: Run `/mcp` in `agy`, select `blackbox`, and choose **Authenticate** to sign in through the browser (or open **MCP Servers** in the Antigravity app or IDE).
- **VS Code / GitHub Copilot, Gemini CLI, and Windsurf**: Trigger any Blackbox MCP tool or open your client's MCP panel to complete the browser OAuth sign-in flow.

Then ask your coding agent to call `whoami` or `list_workspaces` to confirm access. If you have multiple workspaces, ask it to call `select_workspace` with the target `workspace_id` to switch.

## 3. Available Blackbox MCP tools

Blackbox exposes 26 MCP tools across account context, telemetry investigation, test generation, Workspace Ingestion Keys, and Lisa instances:

| Category | Tools | Purpose |
|----------|-------|---------|
| **Account & workspace** | `whoami`, `list_workspaces`, `select_workspace` | Check signed-in user, list accessible workspaces, and switch the active workspace |
| **Sessions & E2E tests** | `search_sessions`, `get_session`, `get_session_spans`, `get_session_ui_recording`, `get_session_semantic_actions` | Search Sessions by service, agent, status, or time range, inspect Session metadata and spans, read the browser screen recording, and read a compact semantic action timeline with locators and caused `trace_id`s for AI-driven E2E test generation |
| **Spans & traces** | `search_spans`, `get_span`, `search_traces`, `get_trace`, `list_trace_tags`, `list_trace_tag_values` | Filter GenAI, tool, and HTTP spans, inspect full distributed traces, and discover trace tag keys and values |
| **Logs** | `logs_by_session`, `logs_by_trace` | Read structured logs correlated to a Session or trace |
| **Services, agents & keys** | `list_services`, `list_agents`, `list_ingestion_keys`, `create_ingestion_key`, `get_ingestion_key`, `rotate_ingestion_key`, `bootstrap_project` | Discover telemetry-emitted services (`service.name`) and AI agents (`agent.name`), manage Workspace Ingestion Keys, and generate project instrumentation prompts |
| **Lisa triage** | `list_lisa_instances`, `provision_lisa_instance`, `manage_lisa_instance` | List, provision, and manage workspace Lisa policy-triage instances |

## 4. Ask your agent

Examples:

- Use Blackbox: why did session `sess_…` fail? Check tool errors, logs, and the last generation.
- Blackbox: list Sessions from the last 24 hours with errors for service `my-agent`.
- Blackbox: open trace `…` and summarize tool results versus the model's final answer.
- Blackbox: call `get_session_semantic_actions` on session `sess_…`, inspect the booking and payment traces with `get_trace`, and write a `@playwright/test` + `@softprobe/e2e` test that skips stray clicks and asserts the confirmation email call.
- Blackbox: create a Workspace Ingestion Key named `checkout-bot` and generate a setup prompt for Vercel AI.

The agent cites `session_id`, `trace_id`, or `span_id` and links directly to Explorer:

`https://explorer.softprobe.ai?session=<session_id>`


## Privacy

- Hosted MCP uses your Softprobe user login (OAuth). Tokens stay with your MCP client.
- Session, span, trace, and log tools are read-only.
- Service discovery (`list_services`, `list_agents`), key management (`list_ingestion_keys`, `create_ingestion_key`, `get_ingestion_key`, `rotate_ingestion_key`), and project bootstrapping use your selected workspace membership. `get_ingestion_key` returns an ingest-only key only when requested.
- Ingestion Keys can only send telemetry. They cannot use MCP or read Sessions.

## Troubleshoot

| Symptom | Fix |
|---------|-----|
| Browser auth loop | Finish Allow on the Softprobe consent page and confirm you are signed into Explorer |
| Workspace picker / 409 | Use the workspace picker at the bottom of Explorer's sidebar, or ask the agent to call `list_workspaces` and `select_workspace` |
| MCP tools missing | Add `https://explorer.softprobe.ai/mcp` as `blackbox`, then complete browser sign-in |
| Skills missing | Connect with MCP `2026-07-28` so the client can call `skills/list` for `io.modelcontextprotocol/skills` |
| Confused with OpenCode capture | Capture uses `@softprobe/opencode-plugin` with a Workspace Ingestion Key. Investigation uses the MCP server and does not record telemetry |

## Next

- [Quick start](/en/blackbox/getting-started): copy a Workspace Ingestion Key and verify capture
- [Concepts](/en/blackbox/concepts): Session and observation shape
- [Explorer](https://explorer.softprobe.ai)
