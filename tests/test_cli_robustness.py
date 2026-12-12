"""Hồi quy cho lỗi CLI học viên có thể gặp khi chạy trên Windows hoặc điền tài liệu."""

from __future__ import annotations

import os
import subprocess
import sys

from voice_agent.cli import count_todos, ping_provider
from voice_agent.config import load_config

from .conftest import ROOT


def test_count_todos_counts_unfilled_cells_only():
    text = "Fail nếu còn chữ `TODO`.\n| STT | TODO | TODO |\nTODO: viết phần này"
    assert count_todos(text) == 3


def test_count_todos_ignores_explanation_in_backticks():
    assert count_todos("`voice-agent submission-check` fail nếu còn chữ `TODO`.") == 0


def test_templates_only_have_unfilled_cells_not_instruction_todo():
    """Sau khi điền hết ô bảng, câu hướng dẫn không được làm submission-check fail."""
    for rel in ("ARCHITECTURE.md", "docs/EVALUATION.md"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        head = text.split("\n## ", 1)[0]
        assert count_todos(head) == 0, rel


def test_cli_output_survives_non_utf8_console(tmp_path):
    """Redirect/pipe trên Windows (cp1252) không được làm CLI crash vì ký tự ✓ ✗."""
    env = {**os.environ, "PYTHONIOENCODING": "cp1252", "OPENAI_API_KEY": "sk-test-not-a-real-key"}
    env.pop("PYTHONUTF8", None)
    proc = subprocess.run(
        [sys.executable, "-m", "voice_agent.cli", "eval"],
        cwd=ROOT,
        env=env,
        capture_output=True,
    )
    assert b"UnicodeEncodeError" not in proc.stderr, proc.stderr.decode("utf-8", "replace")
    assert proc.returncode == 0


def test_ping_provider_gemini_handles_responses(base_env, monkeypatch):
    import httpx

    cfg = load_config(
        {**base_env, "PIPELINE_MODE": "gemini-live", "GEMINI_API_KEY": "gm-test-key"}
    )
    seen: list[tuple[str, dict[str, str]]] = []
    statuses = [200, 401, 429]

    class FakeResp:
        def __init__(self, status_code: int):
            self.status_code = status_code

    def fake_get(url, headers=None, timeout=None):
        seen.append((url, headers))
        return FakeResp(statuses.pop(0))

    monkeypatch.setattr(httpx, "get", fake_get)

    ok, detail = ping_provider(cfg, "gemini")
    assert ok is True and "hợp lệ" in detail

    ok, detail = ping_provider(cfg, "gemini")
    assert ok is False and "401" in detail

    ok, detail = ping_provider(cfg, "gemini")
    assert ok is False and "429" in detail

    def fake_connect_error(url, headers=None, timeout=None):
        seen.append((url, headers))
        raise httpx.ConnectError("offline")

    monkeypatch.setattr(httpx, "get", fake_connect_error)
    ok, detail = ping_provider(cfg, "gemini")
    assert ok is False and "ConnectError" in detail

    assert seen
    for url, headers in seen:
        assert url == "https://generativelanguage.googleapis.com/v1beta/models"
        assert headers == {"x-goog-api-key": "gm-test-key"}
