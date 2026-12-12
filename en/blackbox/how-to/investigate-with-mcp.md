---
title: Investigate a session with your coding agent
---

# Investigate a session with your coding agent

If you only know when the issue happened, [find the session with MCP](/en/blackbox/query/mcp) first.

1. Connect your coding agent to Blackbox MCP. For a local instance, [choose your client](/en/blackbox/getting-started#connect-local-mcp). For Managed Cloud, [connect and sign in from your agent](/en/blackbox/coding-agent-skills).
2. Give your agent the session link from Explorer or its session ID. Ask a question that names the outcome you want to check.

   ```text
   Use Blackbox to investigate this session. What happened at the point the user reported? Find the relevant tool call and backend response. Link to the exact span in Explorer and state what the payload shows.
   ```

3. Open the link and inspect the selected span. Check the service, operation, and response against the agent's explanation. If the agent returns IDs, open the trace and select the span with the cited ID.

If the agent finds no matching session, check the workspace and session ID in Explorer. If a service or payload is missing, verify its capture before drawing a conclusion about that part of the request.
