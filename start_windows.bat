@echo off
chcp 65001 >nul
setlocal

echo ============================================================
echo AI 编程工具一键配置 (Windows)
echo 支持任意 OpenAI / Anthropic 兼容中转站（示例: https://wanmoapi.top）
echo ============================================================
echo.

where py >nul 2>nul
if %errorlevel%==0 (
    py -3 "%~dp0setup.py"
    pause
    exit /b 0
)

where python >nul 2>nul
if %errorlevel%==0 (
    python "%~dp0setup.py"
    pause
    exit /b 0
)

echo [提示] 未检测到 Python，正在使用 Windows 自带 PowerShell 进行基础配置...
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$url = Read-Host '1. 请输入中转站地址 [直接回车使用 https://wanmoapi.top]'; if ([string]::IsNullOrWhiteSpace($url)) { $url = 'https://wanmoapi.top' }; $url = $url.TrimEnd('/'); if ($url.EndsWith('/v1')) { $root = $url.Substring(0, $url.Length - 3) } else { $root = $url }; $v1 = $root + '/v1'; $key = Read-Host '2. 请输入你的 API Key'; if ([string]::IsNullOrWhiteSpace($key)) { Write-Host 'API Key 不能为空'; exit 1 }; $claudeDir = Join-Path $HOME '.claude'; New-Item -ItemType Directory -Force -Path $claudeDir | Out-Null; $settings = @{ env = @{ ANTHROPIC_BASE_URL = $root; ANTHROPIC_AUTH_TOKEN = $key } } | ConvertTo-Json -Depth 4; Set-Content -Path (Join-Path $claudeDir 'settings.json') -Value $settings -Encoding UTF8; Write-Host '[完成] 已写入 Claude Code 配置:' (Join-Path $claudeDir 'settings.json'); Write-Host 'WorkBuddy / Cursor / Trae OpenAI Base URL:' $v1"
pause
