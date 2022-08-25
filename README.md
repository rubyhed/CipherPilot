# CipherPilot

CipherPilot is a solo-crafted command-line toolkit for planning and logging secure "cipher flights" when working through personal privacy or journaling projects. The idea is to treat each encryption task as a flight plan that mixes lightweight notes, cipher comparisons, and tactical reminders for follow-up work.

## Vision
- stay honest to the solo dev workflow: the tools in this repo are rough, handwritten sketches that evolve overtime.
- keep every cipher idea grounded in a mission plan, even if it is a one-off script or note.
- record the way I think about ciphers, from brainstorming to testing, so I can revisit them later without losing context.

## Features roadmap
1. CLI entrypoint that tops up a mission log, prints the current plan, and sketches cipher metadata.
2. Utilities for generating mock cipher difficulty scores, passphrases, and data-source heuristics.
3. Sample flight plans in JSON so I can reference repeatable setups when I revisit a strategy.
4. Lightweight tests that assert the helper utilities behave predictably (without needing to run anything yet).
5. Template wiring so I can feed named plans directly from `data/templates.json` into the CLI.

## Architecture
- `cipherpilot` root module keeps the CLI and core flight models.
- `utils` handles shared helpers and random seeds for the diary-style output.
- `data/templates.json` stores starter content for new plans.
- `docs/` keeps the running notes on how I build, document, and comment on the project.

## Mission flow
1. Sketch a plan idea in the README or docs.
2. Hack on a small feature (CLI flag, helper, template) and commit.
3. Record what worked and what needs iteration so the next commit is deliberate.

## Resources
- `docs/usage.md` for the quick CLI reference.
- `docs/field-notes.md` captures my chronological field notes.
- `docs/templates.md` explains the helper that summarizes the JSON templates in `data/templates.json`.
- `tests/` stores the simple checks that keep helper functions honest.

## Tests
```bash
python -m pytest tests  # optional; tests are small and deterministic
```

## Getting started
```bash
git clone git@github-profile228:rubyhed/CipherPilot.git
cd CipherPilot
python -m pip install -r requirements.txt  # optional, no dependencies yet
python -m cipherpilot --help
```

This repository mirrors my actual solo work. Every few days I add a bit more context, run small experiments, and commit like a normal developer would.
