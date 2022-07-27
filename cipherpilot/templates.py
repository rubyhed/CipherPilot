"""Helpers for loading mission templates from the data directory."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable

MODULE_ROOT = Path(__file__).resolve().parent
TEMPLATE_FILE = MODULE_ROOT.parent / "data" / "templates.json"


def load_templates(path: Path | None = None) -> list[dict[str, str]]:
    """Load template payloads from the JSON store."""
    target = path or TEMPLATE_FILE
    payload = json.loads(target.read_text())
    return payload.get("templates", [])


def summarize_templates(templates: Iterable[dict[str, str]]) -> str:
    """Return a quick summary line for a set of templates."""
    found = [item.get("name", "unknown") for item in templates]
    return ", ".join(found)

__all__ = ["load_templates", "summarize_templates"]
