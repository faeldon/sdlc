# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## The `# fmt: skip` pragmas kept

Of 50 in `tests/test_train.py` and 67 in `tests/test_autopilot.py`, 47 and 64 were dropped and
the statements formatted by `ruff format`. Six stay, where the formatted form is plainly worse:

- `tests/test_train.py`, three `git diff --quiet <pre> <head> -- . ':(exclude).sdlc/work'` argv
  lists (in `test_a_stopped_train_puts_every_unlanded_change_back`,
  `test_a_red_tip_ejects_the_change_at_fault` and
  `test_a_move_mid_train_re_stacks_the_rest_and_counts_once`): formatted, each argument takes a
  line of its own, and one git command reads as twelve lines.
- `tests/test_autopilot.py`, `ITEMS` and `GOAL_ITEMS`: tables of register rows, one row to two
  lines; formatted, each row's every key takes a line, and the table no longer reads as rows.
- `tests/test_autopilot.py`, the `bad` dict in `test_the_planner_places_every_candidate`:
  formatted, its `"outside a group"` value's `+` and its `"empty reason"` value's chained
  `.replace()` calls hang at the keys' own indent, so a value reads as a key.

## Where the line wrap was checked

Each nit was checked against the file as it stands; none was stale, though most had moved lines.
Only the lines the nits name, and the factory agents, were rewrapped, word for word: other prose
lines past 100 columns remain in `docs/REFERENCE.md`, `plugins/factory/README.md`,
`docs/CONTRIBUTING.md` and the factory's build skill, outside this change's nits.

- [x] Rewrap the remaining prose lines past 100 columns in `docs/REFERENCE.md`, → seed: 2026-12-07-26
  `plugins/factory/README.md` and `plugins/factory/skills/build/SKILL.md` (none named by a nit).

## `cases` and `accept` are the land skill's

The intent asks for the background sentence "in the build skill … where `cases` and `accept`
run"; they run in `plugins/factory/skills/land/SKILL.md`, so the sentence went there.

- [x] pre-existing: [context] docs/CONTRIBUTING.md:65: it lists `ship`, `drop`, `base`, `sync`, `preflight` and `findings` as the commands that hand themselves to the change's own script. `OWN_SCRIPT_CMDS` in `scripts/sdlc.py` also holds `resolve`, `run-cases` and `gate`. → seed: 2026-12-07-27
