"""Core mission models for CipherPilot."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Iterable, List, Sequence

from .utils import difficulty_score, random_passphrase


@dataclass
class CipherPlan:
    name: str
    difficulty: str = "medium"
    notes: str = ""
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)
    priority: int = field(init=False)
    mission_passphrase: str = field(default_factory=lambda: random_passphrase(14))

    def __post_init__(self) -> None:
        self.priority = difficulty_score(self.difficulty)

    def update_notes(self, extra: str) -> None:
        self.notes = (self.notes + "\n" + extra).strip()

    def to_dict(self) -> dict[str, object]:
        return {
            "name": self.name,
            "difficulty": self.difficulty,
            "notes": self.notes,
            "tags": list(self.tags),
            "priority": self.priority,
            "mission_passphrase": self.mission_passphrase,
            "created_at": self.created_at.isoformat(),
        }


class FlightCatalog:
    """Lightweight registry for CipherPlan instances."""

    def __init__(self, plans: Iterable[CipherPlan] | None = None) -> None:
        self._plans: List[CipherPlan] = list(plans or [])

    def add_plan(self, plan: CipherPlan) -> None:
        self._plans.append(plan)

    def list_plans(self) -> Sequence[CipherPlan]:
        return tuple(self._plans)

    def latest(self) -> CipherPlan | None:
        if not self._plans:
            return None
        return self._plans[-1]

    def summary(self) -> str:
        if not self._plans:
            return "No plans logged yet."
        total = len(self._plans)
        highest = max((plan.priority for plan in self._plans), default=0)
        return f"{total} plans · top priority {highest}"
