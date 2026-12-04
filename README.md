# AI 编程工具与客户端 API 接入配置模板

本仓库整理了常见 AI 编程工具（**Claude Code CLI、Cursor、Trae、WorkBuddy、Cline**）以及桌面客户端（**Cherry Studio**）自定义接口地址时的协议差异、环境变量模板与最小连通性测试脚本，示例接口以支持公开文档与检测的统一网关（[wanmoapi.top](https://wanmoapi.top/)）作为演示地址。

## 支持的工具与协议速查

| 客户端 / 工具 | 协议类型 | Base URL 示例 | 参考文档 |
|---|---|---|---|
| **Claude Code CLI** | Anthropic 原生 | `https://wanmoapi.top`（不带 `/v1`） | [接入文档](https://wanmoapi.top/docs/#claude-code) |
| **Cursor / Cline / Roo Code** | OpenAI 兼容 / Anthropic | `https://wanmoapi.top/v1` 或根域名 | [配置指南](https://wanmoapi.top/guides/cursor-cherry-studio-api.html) |
| **Trae / WorkBuddy** | OpenAI 兼容（自定义模型） | `https://wanmoapi.top/v1` | [模型列表](https://wanmoapi.top/pricing) |
| **Cherry Studio / ChatBox** | OpenAI 兼容 | `https://wanmoapi.top/v1` | [接入文档](https://wanmoapi.top/docs/) |

## 1. Claude Code CLI 环境变量

```bash
export ANTHROPIC_BASE_URL="https://wanmoapi.top"
export ANTHROPIC_AUTH_TOKEN="YOUR_API_KEY"
```

## 2. Python 连通性与流式输出最小验证

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://wanmoapi.top/v1",
)

resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Hello"}],
)
print(resp.choices[0].message.content)
```

## 3. 接入前自查建议

- 先核对实时模型可用性与协议说明：[模型广场](https://wanmoapi.top/pricing) · [公开模型检测](https://wanmoapi.top/model-tests)
- 建议为不同工具分配独立测试 Key，避免混淆调用日志与上下文缓存（Prompt Caching）统计。
