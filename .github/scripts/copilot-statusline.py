#!/usr/bin/env python3
"""Render Copilot session and usage details in the custom status line."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any


def session_state_file(session_id: str) -> Path | None:
    if not re.fullmatch(r"[A-Za-z0-9-]+", session_id):
        return None
    copilot_home = Path(os.environ.get("COPILOT_HOME", Path.home() / ".copilot"))
    return copilot_home / "session-state" / session_id / "files" / "copilot-setup-status.json"


def session_token_counts(session_id: str) -> tuple[int | None, int | None]:
    if not re.fullmatch(r"[A-Za-z0-9-]+", session_id):
        return None, None
    copilot_home = Path(os.environ.get("COPILOT_HOME", Path.home() / ".copilot"))
    events_file = copilot_home / "session-state" / session_id / "events.jsonl"
    if not events_file.is_file():
        return None, None

    total = 0
    found = False
    latest_input: int | None = None
    with events_file.open(encoding="utf-8") as events:
        for line in events:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(event, dict) or event.get("type") != "session.usage_record":
                continue
            data = event.get("data")
            usage = data.get("usage") if isinstance(data, dict) else None
            if not isinstance(usage, dict):
                continue
            input_tokens = usage.get("inputTokens")
            if isinstance(input_tokens, int) and not isinstance(input_tokens, bool):
                latest_input = input_tokens
            for key in ("inputTokens", "outputTokens"):
                value = usage.get(key)
                if isinstance(value, int) and not isinstance(value, bool):
                    total += value
                    found = True
    return latest_input, total if found else None


def first_number(data: dict[str, Any], names: tuple[str, ...]) -> int | float | None:
    for name in names:
        value = data.get(name)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return value
    return None


def compact_tokens(value: int | float) -> str:
    absolute = abs(value)
    if absolute >= 1_000_000:
        scaled, suffix = value / 1_000_000, "m"
    elif absolute >= 1_000:
        scaled, suffix = value / 1_000, "k"
    else:
        return str(round(value))

    compact = f"{scaled:.1f}".rstrip("0").rstrip(".")
    return f"{compact}{suffix}"


def format_cost(value: Any) -> str | None:
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return f"Reported cost: {value:g}"
    if isinstance(value, str) and value.strip():
        return f"Reported cost: {value.strip()}"
    if isinstance(value, dict):
        amount = value.get("amount", value.get("value"))
        currency = value.get("currency")
        if isinstance(amount, (int, float)) and not isinstance(amount, bool):
            suffix = f" {currency}" if isinstance(currency, str) and currency else ""
            return f"Reported cost: {amount:g}{suffix}"
    return None


def main() -> int:
    status = json.load(sys.stdin)
    if not isinstance(status, dict):
        raise ValueError("status input must be a JSON object")

    session_name = status.get("session_name")
    if not isinstance(session_name, str) or not session_name.strip():
        session_id = status.get("session_id")
        state_file = session_state_file(session_id) if isinstance(session_id, str) else None
        state: dict[str, Any] = {}
        if state_file and state_file.is_file():
            loaded = json.loads(state_file.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                state = loaded
        session_name = state.get("firstPromptTitle")
        if isinstance(session_name, str) and session_name.strip():
            session_name = f"{session_name.strip()} (suggested; /rename to save)"
        else:
            session_name = "Unnamed — use /rename"

    session_id = status.get("session_id")
    latest_input, session_tokens = session_token_counts(session_id) if isinstance(session_id, str) else (None, None)
    if latest_input is not None:
        session_name = f"{session_name} · {compact_tokens(latest_input)} last prompt"
    if session_tokens is not None:
        session_name = f"{session_name} · {compact_tokens(session_tokens)} across calls"
    print(f"Session: {session_name}")

    usage: list[str] = []
    cost = format_cost(status.get("cost"))
    if cost:
        usage.append(cost)
    print(" | ".join(usage))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"copilot status line: {error}", file=sys.stderr)
        raise SystemExit(1)
