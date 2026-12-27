个人自用规则

Loon 分流规则集（rule/*.lsr），由 Kai 维护：域名全面覆盖，IP 段只保留服务自有核心网络。

## 重叠已篩減（2026-12-27）

各規則集之間已無精確重疊條目，每條規則只歸屬一個文件，按實際用途分配：

- Meta 共享域名（facebook.com、messenger.com、fbcdn 等）與 AS32934 核心 IP 段歸 **MetaAI**，Facebook 只留其專屬條目
- YouTube 專屬域名歸 **YouTube**，Google 核心 IP 段歸 **Google**（YouTube 只留其 ASN 獨有前綴）
- 字節海外基礎設施域名（byteoversea.com、byteintl.com 等）歸 **CapCut**，國內共享 CDN 域名歸 **DouYin**
- githubcopilot.com 歸 **GitHub**

因此規則順序不再影響命中結果（LAN 仍建議靠前）。注意後綴覆蓋關係仍存在（例如 AI 裡的 gemini.google.com 會被 Google 的 google.com 後綴覆蓋），這類跨集覆蓋按策略需求排順序即可。
