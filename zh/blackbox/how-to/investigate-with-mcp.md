---
title: 用编码 Agent 排查会话
---

# 用编码 Agent 排查会话

如果只知道问题发生的时间，可以先[通过 MCP 查找会话](/zh/blackbox/query/mcp)。

1. 将编码 Agent 连接到 Blackbox MCP。本机用户可[选择对应的客户端](/zh/blackbox/getting-started#connect-local-mcp)。托管云端用户可[在 Agent 中连接并登录](/zh/blackbox/coding-agent-skills)。
2. 把 Explorer 中的会话链接或会话 ID 发给 Agent，并询问需要核实的结果。

   ```text
   用 Blackbox 排查这个会话。用户报告问题时实际发生了什么？找出相关工具调用和后端响应，给出 Explorer 中对应 span 的链接，并说明消息体显示了什么。
   ```

3. 打开链接并查看选中的 span。用服务、操作和响应核对 Agent 的解释。如果 Agent 返回的是 ID，先打开对应的 trace，再选择它引用的 span。

如果 Agent 找不到会话，请在 Explorer 中核对工作区和会话 ID。如果缺少某个服务或消息体，请先确认对应的采集，再判断这部分请求发生了什么。
