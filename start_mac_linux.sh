#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if command -v python3 >/dev/null 2>&1; then
  exec python3 "${SCRIPT_DIR}/setup.py"
elif command -v python >/dev/null 2>&1; then
  exec python "${SCRIPT_DIR}/setup.py"
else
  echo "未检测到 python3，请先安装 Python 3（macOS 可运行: brew install python3）。"
  exit 1
fi
