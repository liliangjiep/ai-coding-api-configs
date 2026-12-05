# AI Coding Tools One-Click Configurator (Claude Code / Codex CLI / WorkBuddy / Cursor / Trae)

[English](#english) | [中文一键配置教程](#中文一键配置教程)

Universal open-source configuration starter & latency checker for **Claude Code CLI, OpenAI Codex CLI, WorkBuddy, Cursor, Trae, Cline, and Cherry Studio** on **Windows and macOS/Linux**. Works with any OpenAI/Anthropic-compatible API gateway (demonstrated with [Wanmo (`wanmoapi.top`)](https://wanmoapi.top/)).

---

## English

### One-Click Setup (Windows / macOS / Linux)

1. Clone or download this repo:
   ```bash
   git clone https://github.com/liliangjiep/ai-coding-api-configs.git
   cd ai-coding-api-configs
   ```
2. Run the interactive configurator:
   - **Windows**: Double-click `start_windows.bat` (or run `python setup.py`)
   - **macOS / Linux**: Run `bash start_mac_linux.sh` (or `python3 setup.py`)
3. Enter your gateway base URL (press Enter to use the demo gateway `https://wanmoapi.top`) and your API Key. The script automatically backs up existing configs and writes:
   - **Claude Code CLI**: `~/.claude/settings.json` (`ANTHROPIC_BASE_URL` without `/v1` + `ANTHROPIC_AUTH_TOKEN`)
   - **OpenAI Codex CLI**: `~/.codex/config.toml` + `~/.codex/auth.json` (`base_url` ending with `/v1`)
   - Prints ready-to-copy settings for **WorkBuddy, Cursor, Trae, Cline, and Cherry Studio** and runs a connectivity test.

### Manual Base URL Quick Reference

| Client / CLI | Protocol | Base URL (Demo: Wanmo) | Guide |
|---|---|---|---|
| **Claude Code CLI** | Anthropic Native | `https://wanmoapi.top` (no `/v1`) | [English Guide](https://wanmoapi.top/guides/en/claude-code-api-gateway.html) |
| **OpenAI Codex CLI** | OpenAI Responses | `https://wanmoapi.top/v1` | [API Docs](https://wanmoapi.top/docs/) |
| **WorkBuddy / Cursor / Trae** | OpenAI Compatible | `https://wanmoapi.top/v1` | [English Guide](https://wanmoapi.top/guides/en/cursor-trae-cherry-studio-setup.html) |
| **Cherry Studio / ChatBox** | OpenAI Compatible | `https://wanmoapi.top/v1` | [Live Pricing](https://wanmoapi.top/pricing) |

### Latency & Health Check (`check_models.py`)

```bash
python3 check_models.py --protocol openai --model gpt-4o-mini --api-key YOUR_API_KEY
python3 check_models.py --protocol anthropic --model claude-sonnet-4-5 --api-key YOUR_API_KEY
```

---

## 中文一键配置教程

本工具完全开源免费、零第三方依赖，支持**任意兼容 OpenAI / Anthropic 协议的中转站**（脚本内默认以支持公开检测与实时计价的 [万模 Wanmo (`wanmoapi.top`)](https://wanmoapi.top/) 作为演示地址，可自行替换）。

### 一、小白一键启动脚本（Windows & Mac 通用）

1. 下载本仓库 ZIP 解压，或终端克隆：
   ```bash
   git clone https://github.com/liliangjiep/ai-coding-api-configs.git
   cd ai-coding-api-configs
   ```
2. 运行一键向导：
   - **Windows 用户**：直接双击 `start_windows.bat`（无需懂命令行，自动备份旧配置）
   - **macOS / Linux 用户**：在终端运行 `bash start_mac_linux.sh`
3. 按提示输入你的中转站地址（直接回车默认使用 `https://wanmoapi.top`）与 API Key，脚本会自动完成：
   - 写入 **Claude Code CLI** 永久配置 `~/.claude/settings.json`（运行 `claude` 即可使用）
   - 写入 **OpenAI Codex CLI** 永久配置 `~/.codex/config.toml` 与 `~/.codex/auth.json`（运行 `codex` 即可使用）
   - 打印 **WorkBuddy / Cursor / Trae / Cherry Studio** 填写参数，并自动测速。

### 二、手动配置要点（Windows / Mac 通用）

- **Claude Code CLI**（注意地址**不要加 `/v1`**）：
  - macOS / Linux：`export ANTHROPIC_BASE_URL="https://wanmoapi.top"` 与 `export ANTHROPIC_AUTH_TOKEN="你的Key"`
  - Windows PowerShell：`$env:ANTHROPIC_BASE_URL="https://wanmoapi.top"` 与 `$env:ANTHROPIC_AUTH_TOKEN="你的Key"`
- **OpenAI Codex CLI**（`~/.codex/config.toml` 中 `base_url` 填写 `https://wanmoapi.top/v1`，`wire_api = "responses"`）。
- **WorkBuddy / Cursor / Trae / Cherry Studio**：自定义 OpenAI 接口地址统一填 `https://wanmoapi.top/v1`；若切换到 Anthropic 原生模式则填根域名 `https://wanmoapi.top`。

### 三、相关文档与排错参考

- **实时模型广场与分组价格**：[https://wanmoapi.top/pricing](https://wanmoapi.top/pricing)
- **公开模型检测样本**：[https://wanmoapi.top/model-tests](https://wanmoapi.top/model-tests)
- **中文教程**：[Claude Code 接入指南](https://wanmoapi.top/guides/claude-code-api-setup.html) · [Cursor / Trae / Cherry Studio 排错指南](https://wanmoapi.top/guides/cursor-cherry-studio-api.html)
