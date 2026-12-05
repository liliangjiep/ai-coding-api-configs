#!/usr/bin/env python3
"""
跨平台 AI 编程工具一键配置脚本（支持 Windows / macOS / Linux）
支持：Claude Code CLI、OpenAI Codex CLI，并生成 WorkBuddy / Cursor / Trae / Cherry Studio 配置参数。
通用适配所有 OpenAI / Anthropic 兼容中转站（默认示例：https://wanmoapi.top）。
"""

import json
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_BASE_URL = "https://wanmoapi.top"


def backup_file(path: Path) -> None:
    if path.exists():
        ts = time.strftime("%Y%m%d-%H%M%S")
        backup = path.with_name(f"{path.name}.bak-{ts}")
        shutil.copy2(path, backup)
        print(f"  [备份] 已备份原配置 -> {backup}")


def normalize_root_url(url: str) -> str:
    url = url.strip().rstrip("/")
    if url.endswith("/v1"):
        url = url[:-3]
    return url


def normalize_v1_url(url: str) -> str:
    root = normalize_root_url(url)
    return f"{root}/v1"


def configure_claude_code(root_url: str, api_key: str) -> None:
    claude_dir = Path.home() / ".claude"
    claude_dir.mkdir(parents=True, exist_ok=True)
    settings_path = claude_dir / "settings.json"
    backup_file(settings_path)

    data: dict = {}
    if settings_path.exists():
        try:
            data = json.loads(settings_path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                data = {}
        except Exception:
            data = {}

    env = data.get("env")
    if not isinstance(env, dict):
        env = {}
    env["ANTHROPIC_BASE_URL"] = root_url
    env["ANTHROPIC_AUTH_TOKEN"] = api_key
    data["env"] = env

    settings_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"  [完成] Claude Code 已写入: {settings_path}")
    print(f"         ANTHROPIC_BASE_URL = {root_url}")
    print("         现在可在终端直接运行: claude")


def configure_codex_cli(v1_url: str, api_key: str) -> None:
    codex_dir = Path.home() / ".codex"
    codex_dir.mkdir(parents=True, exist_ok=True)

    auth_path = codex_dir / "auth.json"
    backup_file(auth_path)
    auth_data: dict = {}
    if auth_path.exists():
        try:
            auth_data = json.loads(auth_path.read_text(encoding="utf-8"))
            if not isinstance(auth_data, dict):
                auth_data = {}
        except Exception:
            auth_data = {}
    auth_data["OPENAI_API_KEY"] = api_key
    auth_path.write_text(json.dumps(auth_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    config_path = codex_dir / "config.toml"
    backup_file(config_path)
    toml_content = (
        'model_provider = "custom_gateway"\n'
        'model = "gpt-5.3-codex"\n'
        'model_reasoning_effort = "high"\n'
        "\n"
        "[model_providers.custom_gateway]\n"
        'name = "custom_gateway"\n'
        f'base_url = "{v1_url}"\n'
        'wire_api = "responses"\n'
        "requires_openai_auth = true\n"
    )
    config_path.write_text(toml_content, encoding="utf-8")
    print(f"  [完成] Codex CLI 已写入: {config_path} 与 {auth_path}")
    print(f"         base_url = {v1_url}")
    print("         现在可在终端直接运行: codex")


def print_ide_guide(root_url: str, v1_url: str, api_key: str) -> None:
    masked = api_key[:6] + "..." + api_key[-4:] if len(api_key) > 12 else "***"
    print("\n" + "=" * 60)
    print("WorkBuddy / Cursor / Trae / Cherry Studio 填写参数")
    print("=" * 60)
    print(f"  1. WorkBuddy / Cursor / Trae / Cline (OpenAI 兼容模式):")
    print(f"     - Base URL : {v1_url}")
    print(f"     - API Key  : {masked} (使用你刚才输入的 Key)")
    print(f"  2. Cursor / Cline (Anthropic 原生模式):")
    print(f"     - Base URL : {root_url}  (注意不要加 /v1)")
    print(f"  3. Cherry Studio / ChatBox:")
    print(f"     - 接口地址 : {v1_url}")
    print("=" * 60)


def test_connectivity(v1_url: str, api_key: str) -> None:
    url = f"{v1_url}/models"
    req = urllib.request.Request(
        url,
        headers={"Authorization": f"Bearer {api_key}"},
        method="GET",
    )
    print(f"\n正在测试连通性: GET {url} ...")
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            elapsed = (time.perf_counter() - start) * 1000
            print(f"  [成功] HTTP {resp.status} | 响应耗时: {elapsed:.1f} ms")
    except urllib.error.HTTPError as e:
        elapsed = (time.perf_counter() - start) * 1000
        print(f"  [提示] HTTP {e.code} | 耗时: {elapsed:.1f} ms（请检查 Key 权限或分组）")
    except Exception as exc:
        print(f"  [失败] 无法连接网关: {exc}")


def main() -> None:
    print("=" * 60)
    print("AI 编程工具一键配置向导 (Windows / macOS / Linux 通用)")
    print("支持任何 OpenAI / Anthropic 兼容中转站（示例默认: https://wanmoapi.top）")
    print("=" * 60)

    raw_url = input(f"\n1. 请输入中转站地址 [直接回车使用示例 {DEFAULT_BASE_URL}]: ").strip()
    if not raw_url:
        raw_url = DEFAULT_BASE_URL
    root_url = normalize_root_url(raw_url)
    v1_url = normalize_v1_url(raw_url)

    api_key = input("2. 请输入你的 API Key（仅保存在本地配置文件，不会上传）: ").strip()
    if not api_key:
        print("错误：API Key 不能为空。")
        sys.exit(1)

    print("\n3. 请选择要配置的工具：")
    print("   [1] 仅配置 Claude Code CLI (~/.claude/settings.json)")
    print("   [2] 仅配置 OpenAI Codex CLI (~/.codex/config.toml)")
    print("   [3] 同时配置 Claude Code CLI + Codex CLI + 显示 WorkBuddy/IDE 参数 (推荐)")
    choice = input("请输入选项 [默认 3]: ").strip() or "3"

    if choice in ("1", "3"):
        configure_claude_code(root_url, api_key)
    if choice in ("2", "3"):
        configure_codex_cli(v1_url, api_key)
    if choice not in ("1", "2", "3"):
        print("无效选项，已跳过文件写入。")

    print_ide_guide(root_url, v1_url, api_key)

    do_test = input("\n是否立即测试网关连通性？[Y/n]: ").strip().lower()
    if do_test in ("", "y", "yes"):
        test_connectivity(v1_url, api_key)

    print("\n全部完成！若终端已打开，请重启终端或 IDE 使新配置生效。")


if __name__ == "__main__":
    main()
