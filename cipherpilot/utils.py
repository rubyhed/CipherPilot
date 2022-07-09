"""Shared helper utilities for CipherPilot."""
from __future__ import annotations

import random
import string
from typing import Iterable, Sequence

ALPHABET = string.ascii_letters + string.digits + "-_"


def random_passphrase(length: int = 12, alphabet: str | None = None, seed: int | None = None) -> str:
    """Return a quick passphrase for mission notes."""
    alphabet = alphabet or ALPHABET
    rng = random.Random(seed) if seed is not None else random.SystemRandom()
    return "".join(rng.choice(alphabet) for _ in range(length))


def difficulty_score(level: str | None = None) -> int:
    """Blink at the difficulty level to produce a rough score for sorting."""
    level = (level or "medium").lower()
    mapping = {"easy": 1, "medium": 2, "hard": 3, "experimental": 4}
    return mapping.get(level, 2)


def difficulty_hint(level: str | None = None) -> str:
    """Human-friendly hint for the requested difficulty level."""
    level = (level or "medium").lower()
    hints = {
        "easy": "Turn on the kettle and walk through each step.",
        "medium": "Keep a few quick notes, but this should feel steady.",
        "hard": "Expect at least one rewrite and a lot of test notes.",
        "experimental": "Treat this like a mental sketch and revisit later.",
    }
    return hints.get(level, hints["medium"])


def merge_tags(primary: Sequence[str], extra: Iterable[str]) -> list[str]:
    """Merge tags without duplicates while keeping the original order."""
    result: list[str] = []
    seen = set()
    for tag in (*primary, *extra):
        if tag not in seen:
            seen.add(tag)
            result.append(tag)
    return result


def format_plan(plan: object) -> str:
    """Render a plan for a quick terminal dump."""
    name = getattr(plan, "name", "unnamed")
    diff = getattr(plan, "difficulty", "medium")
    priority = getattr(plan, "priority", 5)
    tags = getattr(plan, "tags", [])
    notes = getattr(plan, "notes", "No notes yet.")
    passphrase = getattr(plan, "mission_passphrase", "<none>")
    return (
        f"Plan: {name} [{diff}]\n"
        f"Priority {priority} · Tags: {', '.join(tags) or 'none'}\n"
        f"Passphrase: {passphrase}\n"
        f"Notes: {notes}"
    )
