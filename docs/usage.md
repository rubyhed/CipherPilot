# Usage notes

`cipherpilot` is intentionally tiny. The CLI is a wrapper over the mission models in `cipherpilot.core`, and it is meant to keep a quick log of the plans that I thought about during the week.

## What I use it for
1. List everything that was scanned in the catalog so I can see the notes side by side.
2. Draft small plans with `--plan` and expand the notes later in a notebook.
3. Use `--sample` to inject an experimental plan and check how the priorities behave.

## Commands at a glance
| Command | Description |
| --- | --- |
| `cipherpilot --list` | Print the seeded catalog with priorities. |
| `cipherpilot --plan "night watch" --difficulty hard --notes "Check the AES proof"` | Draft a new plan and see the formatted note in the terminal. |
| `cipherpilot --sample` | Add a mocked experimental plan and see the full summary. |
| `cipherpilot --template "daybreak sweep"` | Build the plan straight from `data/templates.json` with the stored notes and tags. |

## Why the CLI exists
It scratches the itch of sketching things at the command line before migrating them into a more formal notebook. I just run it the same way I would run `python -m cipherpilot` so the tools stay available across machines.
