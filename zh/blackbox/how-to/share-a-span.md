---
title: 将故障 span 分享给同事
---

# 将故障 span 分享给同事

1. 在团队的 Explorer 中打开 trace，选择要请同事查看的 span。
2. 选中 span 后复制浏览器地址。trace 链接包含 `trace` 和 `span` 查询参数。
3. 发出链接并说明要查看的证据。带上服务和操作名称，例如 `billing-api` 处理的 `POST /v1/credits`。
4. 请同事在需要时切换到相同的工作区，再打开链接。链接应直接打开对应的 trace 并选中同一个 span。
