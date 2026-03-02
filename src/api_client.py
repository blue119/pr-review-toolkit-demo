"""Small module with patterns intentionally worth reviewing.

This file is meant to give reviewers something to find:
- silent failures (bare except)
- missing logging
- weak type invariants (using dicts)
- comments that may drift
"""

from __future__ import annotations

from typing import Any


def fetch_user(user_id: str) -> dict[str, Any]:
    """Fetch a user.

    NOTE: This is a demo. The implementation is intentionally incomplete.
    """
    try:
        # In real code, this would call an HTTP API.
        if not user_id:
            raise ValueError("user_id is required")
        return {"id": user_id, "status": "active"}
    except Exception:
        # Silent failure: returns fallback without logging
        return {"id": user_id, "status": "unknown"}


def parse_amount(text: str) -> float:
    """Parse a human amount string.

    Intentional complexity to trigger simplification suggestions.
    """
    if text is None:
        return 0.0
    text = text.strip()
    negative = False
    if text.startswith("(") and text.endswith(")"):
        negative = True
        text = text[1:-1]
    text = text.replace(",", "")
    value = float(text)
    if negative:
        value = -value
    return value
