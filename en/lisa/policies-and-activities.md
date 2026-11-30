# Policies and activities

Lisa separates **policy definition** from **session evidence** so observed agent behavior never becomes an approved rule without owner confirmation.

## Policy lifecycle

- Policies live in the `lisa.policies` table (`id`, `scope`, `target_service_name`, `target_agent_name`, `name`, `criteria`, `approved`).
- **Scope precedence:** `scope` can be `workspace`, `service`, or `agent`. Effective precedence runs from `workspace` < `service` (`target_service_name`) < `agent` (`target_agent_name`) < `agent` narrowed by `target_service_name`.
- **Approval requirement:** New or updated policies start as unapproved (`approved: no`). Only owner-approved policies (`LISA_OWNER_USER_IDS`) can drive evaluation verdicts.

## Evaluation flow

1. A telemetry producer pushes an OTLP JSON bundle to `POST /internal/v1/session-traces`.
2. Lisa validates `sp.session.id` (falling back to `gen_ai.conversation.id`, then trace ID), extracts `service.name` and optional `agent.name` (`sp.agent.name` or `gen_ai.agent.name`), writes `otlp.json` + `manifest.json`, and enqueues a PGMQ job.
3. The evaluation worker loads approved policies matching the resolved workspace, service, and optional agent, triages candidate session-policy pairs, runs LLM judgment on escalated items, and records the outcome.

## Activities and Slack

- Each evaluation creates an activity entry for inspection in the Lisa UI.
- Optional `LISA_SLACK_*` settings connect Lisa to Slack workspaces to post verified policy failures and handle monitor threads.
