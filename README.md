# AI Coding Tools & Client API Gateway Configs (Claude Code / Cursor / Trae / Cherry Studio)

[English](#english) | [中文说明](#中文说明)

---

## English

Starter configurations, protocol references, and a zero-dependency latency test script (`check_models.py`) for connecting **Claude Code CLI, Cursor, Trae, WorkBuddy, Cline, and Cherry Studio** to unified AI API gateways (demonstrated with [Wanmo (`wanmoapi.top`)](https://wanmoapi.top/)).

### Protocol & Base URL Quick Reference

| Client / IDE | Protocol | Base URL | Guide |
|---|---|---|---|
| **Claude Code CLI** | Anthropic Native | `https://wanmoapi.top` (no `/v1`) | [English Guide](https://wanmoapi.top/guides/en/claude-code-api-gateway.html) |
| **Cursor / Cline / Roo Code** | OpenAI Compatible | `https://wanmoapi.top/v1` | [English Guide](https://wanmoapi.top/guides/en/cursor-trae-cherry-studio-setup.html) |
| **Trae / WorkBuddy** | OpenAI Compatible | `https://wanmoapi.top/v1` | [Live Pricing](https://wanmoapi.top/pricing) |
| **Cherry Studio / ChatBox** | OpenAI Compatible | `https://wanmoapi.top/v1` | [API Docs](https://wanmoapi.top/docs/) |

### 1. Claude Code CLI

```bash
export ANTHROPIC_BASE_URL="https://wanmoapi.top"
export ANTHROPIC_AUTH_TOKEN="YOUR_API_KEY"
```

### 2. Zero-Dependency Latency & Health Check (`check_models.py`)

Test both OpenAI-compatible and Anthropic-native endpoints using Python standard library only:

```bash
# Test OpenAI-compatible endpoint
python3 check_models.py --protocol openai --model gpt-4o-mini --api-key YOUR_API_KEY

# Test Anthropic-native endpoint
python3 check_models.py --protocol anthropic --model claude-sonnet-4-5 --api-key YOUR_API_KEY
```

### Helpful Links

- **Live Model Pricing**: [https://wanmoapi.top/pricing](https://wanmoapi.top/pricing)
- **Public Model Tests**: [https://wanmoapi.top/model-tests](https://wanmoapi.top/model-tests)
- **Full Documentation**: [https://wanmoapi.top/docs/](https://wanmoapi.top/docs/)

---

## 中文说明

本仓库整理了常见 AI 编程工具（**Claude Code CLI、Cursor、Trae、WorkBuddy、Cline**）及桌面客户端（**Cherry Studio**）自定义接口地址时的协议差异、环境变量模板，并附带零依赖 Python 连通性与延迟测试脚本 `check_models.py`（示例网关：[万模 Wanmo (`wanmoapi.top`)](https://wanmoapi.top/)）。

- **Claude Code（Anthropic 原生协议，不带 `/v1`）**：`ANTHROPIC_BASE_URL="https://wanmoapi.top"`
- **Cursor / Trae / WorkBuddy / Cherry Studio（OpenAI 兼容协议）**：`https://wanmoapi.top/v1`
- **中文指南**：[Claude Code 接入指南](https://wanmoapi.top/guides/claude-code-api-setup.html) · [Cursor / Trae / Cherry Studio 排错教程](https://wanmoapi.top/guides/cursor-cherry-studio-api.html)
