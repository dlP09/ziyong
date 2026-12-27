个人自用规则

Loon 分流规则集（rule/*.lsr），由 Kai 维护：域名全面覆盖，IP 段只保留服务自有核心网络。

## 规则顺序（重要）

多个规则集之间存在重叠条目，Loon 按顺序匹配，先命中先生效。建议顺序：

1. **LAN** 最前
2. **MetaAI 排在 Facebook 前面**（两者有 56 条相同规则：facebook.com、fbcdn.net、messenger.com 等域名 + 整段 AS32934 IP；MetaAI 在前，Muse 登录/媒体流量才走 MetaAI 策略）
3. **YouTube 排在 Google 前面**（两者有 405 条相同规则，YouTube IP 段即 Google 核心段；YouTube 在前，视频流量才走 YouTube 策略）

其余规则集顺序不限，但注意以下真冲突（共享域名无法同时满足两边，排前面的一方会带走对方的对应流量，按自己的策略需求选一个优先）：

- **CapCut 与 DouYin**：21 条相同的字节系 CDN 域名（ibyteimg.com、snssdk.com、bytedance.com 等）
- **AI 与 GitHub**：githubcopilot.com（Copilot 跟 AI 还是跟 GitHub 走，二选一）
