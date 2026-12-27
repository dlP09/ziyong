个人自用规则

Loon 分流规则集（rule/*.lsr），由 Kai 维护：域名全面覆盖，IP 段只保留服务自有核心网络。

## 重叠已篩減（2026-12-27）

各規則集之間已無精確重疊條目，每條規則只歸屬一個文件，按實際用途分配：

- Meta 共享域名（facebook.com、messenger.com、fbcdn 等）與 AS32934 核心 IP 段歸 **MetaAI**，Facebook 只留其專屬條目
- YouTube 專屬域名歸 **YouTube**，Google 核心 IP 段歸 **Google**（YouTube 只留其 ASN 獨有前綴）
- 字節海外基礎設施域名（byteoversea.com、byteintl.com 等）歸 **CapCut**，國內共享 CDN 域名歸 **DouYin**
- githubcopilot.com 歸 **GitHub**

因此規則順序不再影響命中結果（LAN 仍建議靠前）。注意後綴覆蓋關係仍存在（例如 AI 裡的 gemini.google.com 會被 Google 的 google.com 後綴覆蓋），這類跨集覆蓋按策略需求排順序即可。

## 建議順序（Loon 中從上到下）

精確重疊已篩減，但後綴覆蓋仍在：專屬規則集要排在大而全的規則集前面，否則專屬域名會被對方的後綴截走。

1. LAN
2. AI（15 個 Google AI 域名如 gemini.google.com 會被 Google 的 google.com 後綴覆蓋，AI 在前才跟 AI 策略）
3. YouTube（8 個域名如 youtubei.googleapis.com 會被 Google 後綴覆蓋）
4. Facebook（5 個專屬子域名如 developers.facebook.com 會被 MetaAI 的 facebook.com 後綴覆蓋；Facebook 在前，專屬子域名跟 Facebook 策略，其餘 facebook.com 流量落到 MetaAI）
5. MetaAI
6. Apple
7. BiliBili
8. DouYin
9. GaoDe
10. GitHub
11. Spotify
12. Telegram
13. CapCut
14. Jable
15. Google（IP 段覆蓋面大，靠後）
16. Cloudflare（官方 IP 段匹配一切 CF 託管站點，必須靠後、FINAL 之前）
17. FINAL（兜底）

順序依據 Loon 官方文檔（nsloon.app/docs/Rule）：域名規則先匹配，未命中才解析 DNS 匹配 IP 規則；同類規則按配置順序，越靠前優先級越高；規則來源優先級為本地規則 > 插件規則 > 訂閱規則；全部未命中才用 FINAL。因此 LAN 和直連規則排最上面，FINAL 排最下面。
