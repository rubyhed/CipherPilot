"""Command line interface glue for CipherPilot."""
from __future__ import annotations

import argparse
import itertools
import sys
from typing import Iterable, Sequence

from .core import CipherPlan, FlightCatalog
from .templates import load_templates
from .utils import difficulty_hint, format_plan, merge_tags, random_passphrase


SAMPLE_NOTES = [
    "Compare postcard cipher to journal layout.",
    "Lock files before annotating metadata.",
    "Track whether I used the same key across two experiments.",
]


def build_catalog(samples: Sequence[CipherPlan] | None = None) -> FlightCatalog:
    start_plans = samples or []
    catalog = FlightCatalog(start_plans)
    catalog.add_plan(CipherPlan("bootstrap review", "easy", tags=["scouting"], notes=SAMPLE_NOTES[0]))
    catalog.add_plan(CipherPlan("night patrol", "medium", tags=["journal", "notes"], notes=SAMPLE_NOTES[1]))
    return catalog


def print_catalog(catalog: FlightCatalog) -> None:
    header = catalog.summary()
    print(header)
    for index, plan in enumerate(catalog.list_plans(), start=1):
        print(f"{index}. {plan.name} · {plan.priority}")


def _draft_plan(name: str, difficulty: str, tags: Iterable[str], notes: str, pretty: bool) -> CipherPlan:
    seed = random_passphrase(8)
    plan = CipherPlan(
        name,
        difficulty=difficulty,
        notes=notes,
        tags=list(tags),
    )
    plan.update_notes(f"Draft engine voted passphrase {seed}")
    if pretty:
        print(difficulty_hint(difficulty))
    return plan


def _plan_from_template(template_name: str, pretty: bool) -> CipherPlan | None:
    templates = load_templates()
    candidate = next(
        (entry for entry in templates if entry.get("name", "").lower() == template_name.lower()), None
    )
    if not candidate:
        print(f"No template named {template_name!r} found.")
        return None

    plan = CipherPlan(
        candidate.get("name", template_name),
        difficulty=candidate.get("difficulty", "medium"),
        notes=candidate.get("notes", ""),
        tags=list(candidate.get("tags", [])),
    )
    plan.update_notes("Template imported from data store.")
    if pretty:
        print(f"Loaded template {plan.name!r} with priority {plan.priority}.")
    return plan


def run_cli(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="cipherpilot", description="Manage cipher mission notes.")
    parser.add_argument("--list", action="store_true", help="List the seeded mission roster.")
    parser.add_argument("--plan", metavar="NAME", help="Name a new plan to append.")
    parser.add_argument("--difficulty", default="medium", help="Set the difficulty for the drafted plan.")
    parser.add_argument("--notes", default="", help="Add briefing notes for this plan.")
    parser.add_argument("--tag", action="append", default=[], help="Add a contextual tag.")
    parser.add_argument("--template", help="Draft a plan from the JSON template store.")
    parser.add_argument("--pretty", action="store_true", help="Show a quick human hint alongside the draft.")
    parser.add_argument(
        "--sample", action="store_true", help="Append a templated plan, then print the catalog for reference."
    )
    args = parser.parse_args(argv)

    catalog = build_catalog()

    if args.sample:
        sample_plan = CipherPlan("sample horizon", "experimental", tags=["archive"], notes=SAMPLE_NOTES[2])
        catalog.add_plan(sample_plan)
        print_catalog(catalog)
        return 0

    if args.template:
        plan = _plan_from_template(args.template, args.pretty)
        if plan is None:
            return 1
        catalog.add_plan(plan)
        print(format_plan(plan))
        return 0

    if args.plan:
        plan = _draft_plan(args.plan, args.difficulty, merge_tags([], args.tag), args.notes, args.pretty)
        catalog.add_plan(plan)
        print(format_plan(plan))
        return 0

    if args.list:
        print_catalog(catalog)
        return 0

    print(catalog.summary())
    return 0


def main() -> None:
    sys.exit(run_cli())
