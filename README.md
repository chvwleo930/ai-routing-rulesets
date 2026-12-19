# AI Routing Rulesets (Surge / Shadowrocket / Stash / Clash-Mihomo)

[中文](#中文说明) | [English](#english)

---

## 中文说明

面向 AI 工具重度用户（ChatGPT、Claude、Gemini、Grok、Cursor、Codex 等）的**跨客户端纯净分流规则集**，同时内置国内银行/常用服务/国产 AI 平台直连与 WebRTC 防泄漏规则。

**只包含公开域名、IP 段与进程名规则，不包含任何代理节点、订阅链接或个人私有域名。**

### 规则集清单

| 规则集 | Surge / Shadowrocket / Stash | Clash / Mihomo (classical) | 说明 |
| :--- | :--- | :--- | :--- |
| 海外 AI 服务与客户端 | `rules/surge/ai-overseas.list` | `rules/clash/ai-overseas.yaml` | OpenAI / Claude / Gemini / Grok / Cursor / LiveKit Voice 等（697 条） |
| 国内 AI 平台直连 | `rules/surge/ai-cn-direct.list` | `rules/clash/ai-cn-direct.yaml` | 国产大模型与国内专属端点直连（78 条） |
| WebRTC / STUN 防泄漏 | `rules/surge/webrtc-block.list` | `rules/clash/webrtc-block.yaml` | 拦截 STUN/WebRTC UDP 泄漏（8 条） |
| 中国大陆银行直连 | `rules/surge/cn-banks-direct.list` | `rules/clash/cn-banks-direct.yaml` | 避免网银/支付风控（198 条） |
| 国内常用服务直连 | `rules/surge/cn-common-direct.list` | `rules/clash/cn-common-direct.yaml` | 国内高频站点与云服务直连（643 条） |
| Cloudflared 隧道直连 | `rules/surge/cloudflared-direct.list` | `rules/clash/cloudflared-direct.yaml` | Cloudflare Tunnel 进程与边缘段直连（6 条） |
| 局域网与私有地址 | `rules/surge/lan-direct.list` | `rules/clash/lan-direct.yaml` | RFC1918 / CGNAT / 本地保留段直连（14 条） |

### 本地构建与校验

```bash
python3 scripts/build_rulesets.py
python3 -m unittest discover -s tests -v
```

---

## English

Clean, cross-client routing rulesets tailored for AI developer tools (OpenAI/Codex, Claude, Gemini, Grok, Cursor), paired with WebRTC/STUN leak blocking and CN direct-bypass lists.

Contains **only public domain/IP/process rules** — zero proxy nodes, subscriptions, or private domains.

### Supported Clients
- **Surge / Shadowrocket / Stash**: use `rules/surge/*.list` as `RULE-SET`
- **Clash / Mihomo**: use `rules/clash/*.yaml` with `behavior: classical`

### License
MIT License — see [LICENSE](./LICENSE).
