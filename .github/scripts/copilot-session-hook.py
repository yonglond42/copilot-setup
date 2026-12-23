#!/usr/bin/env python3
"""Maintain a short status-line title for each Copilot CLI session."""

from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def session_state_file(session_id: str) -> Path:
    if not re.fullmatch(r"[A-Za-z0-9-]+", session_id):
        raise ValueError("unexpected session ID format")
    copilot_home = Path(os.environ.get("COPILOT_HOME", Path.home() / ".copilot"))
    return copilot_home / "session-state" / session_id / "files" / "copilot-setup-status.json"


def short_title(prompt: str) -> str:
    normalized = re.sub(r"\s+", " ", prompt).strip()
    if not normalized:
        return "New Copilot session"
    if len(normalized) > 72:
        normalized = normalized[:69].rstrip() + "..."
    return normalized


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in {"sessionStart", "userPromptSubmitted"}:
        raise ValueError("expected sessionStart or userPromptSubmitted")

    payload: dict[str, Any] = json.load(sys.stdin)
    session_id = payload.get("sessionId")
    if not isinstance(session_id, str) or not session_id:
        raise ValueError("hook payload did not include sessionId")

    state_file = session_state_file(session_id)
    state_file.parent.mkdir(parents=True, exist_ok=True)
    state: dict[str, Any] = {}
    if state_file.exists():
        loaded = json.loads(state_file.read_text(encoding="utf-8"))
        if isinstance(loaded, dict):
            state = loaded

    if sys.argv[1] == "sessionStart":
        state.setdefault("startedAt", payload.get("timestamp") or datetime.now(timezone.utc).isoformat())
    elif "firstPromptTitle" not in state:
        prompt = payload.get("prompt")
        if isinstance(prompt, str):
            state["firstPromptTitle"] = short_title(prompt)

    state_file.write_text(json.dumps(state, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"copilot session hook: {error}", file=sys.stderr)
        raise SystemExit(1)
