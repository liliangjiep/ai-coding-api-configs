#!/usr/bin/env python3
"""
Zero-dependency connectivity & latency check for OpenAI-compatible (/v1/chat/completions)
and Anthropic-native (/v1/messages) API gateways.
"""

import argparse
import json
import os
import time
import urllib.error
import urllib.request


def post_json(url: str, headers: dict[str, str], payload: dict) -> tuple[int, float, str]:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers=headers, method="POST")
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            elapsed_ms = (time.perf_counter() - start) * 1000
            return resp.status, elapsed_ms, body
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        elapsed_ms = (time.perf_counter() - start) * 1000
        return e.code, elapsed_ms, body


def main() -> None:
    parser = argparse.ArgumentParser(description="Check AI API gateway connectivity and latency.")
    parser.add_argument("--base-url", default=os.getenv("API_BASE_URL", "https://wanmoapi.top"))
    parser.add_argument("--api-key", default=os.getenv("API_KEY", ""))
    parser.add_argument("--protocol", choices=["openai", "anthropic"], default="openai")
    parser.add_argument("--model", default="gpt-4o-mini")
    args = parser.parse_args()

    if not args.api_key:
        raise SystemExit("Please provide --api-key or set API_KEY environment variable.")

    base = args.base_url.rstrip("/")
    if args.protocol == "anthropic":
        if base.endswith("/v1"):
            base = base[:-3]
        url = f"{base}/v1/messages"
        headers = {
            "Content-Type": "application/json",
            "x-api-key": args.api_key,
            "anthropic-version": "2023-06-01",
        }
        payload = {
            "model": args.model,
            "max_tokens": 32,
            "messages": [{"role": "user", "content": "Reply with OK"}],
        }
    else:
        if not base.endswith("/v1"):
            base = f"{base}/v1"
        url = f"{base}/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {args.api_key}",
        }
        payload = {
            "model": args.model,
            "max_tokens": 32,
            "messages": [{"role": "user", "content": "Reply with OK"}],
        }

    status, elapsed_ms, body = post_json(url, headers, payload)
    print(f"URL: {url}")
    print(f"HTTP {status} | Latency: {elapsed_ms:.1f} ms")
    print(body[:400])


if __name__ == "__main__":
    main()
