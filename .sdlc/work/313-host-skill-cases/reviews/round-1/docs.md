VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:108: it says `{out}` is "a fresh, empty folder", but `_run_host_cases()` writes `scope.json` into that folder before it starts `run`. A host runner that refuses a non-empty `{out}` as reused (exit 2) would skip every time. Say it is a fresh folder that already holds `run-cases`' own `scope.json`, which `run` must leave in place and not count as an earlier run.
- CHANGE: [context] skills/ship/SKILL.md:110: it says `cases` is filled "in this plugin's own repo" and is `available: false` everywhere else. A host whose base branch sets `[cases]` now gets `available: true`, with a `scope` or an `unread`. Say the cases are the ones this diff calls for from this plugin's `evals/` or a host's `[cases]`, which Step 1 runs when `branches` names `cases.md`, and that `available: false` means the repo has neither.
- CHANGE: [context] plugins/factory/skills/land/SKILL.md:102: it says to run `factory.py cases` for each change whose `cases` has a `scope` and isn't `noted`. A host scope that failed to read has an empty `scope` and an `unread`, yet is now due before the question (`_cases_due()`, and the factory README at line 205). Make the line "has a `scope` or an `unread`", add `unread` (why the host's scope didn't read) to the `cases` fields at line 69, and make line 175's "skills' cases in scope" cover it too.

## Notes

- NIT: docs/REFERENCE.md:111: the new `### Your own skills' cases` heading sits between the placeholder list and "The commands `sdlc.py` runs itself…", so the general `sh -c` rules for every host command now read as part of the `[cases]` subsection. Move the subsection after those paragraphs. {docs S med}

**Done well:**
- The REFERENCE and AGENTS.md text says plainly that `scope` runs code the change can edit, with no prompt, at ship and at the landing.
- The retrospective paragraph in REFERENCE and the comments in `retro.py` were updated to match `has_cases()`.
- `skills/ship/cases.md` now takes the cap from `cap_usd` instead of a fixed figure.

**Read:**
- The change's `intent.md`, `spec.md`, `plan.md` and `decisions.md`.
- The diffs of `AGENTS.md`, `docs/REFERENCE.md`, the factory README, `landing.py`, `retro.py`, `sdlc.py`, `skills/ship/cases.md` and `.sdlc/setup.json`.
- `AGENTS.md`, plus greps and the relevant sections of `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`; I did not read those three end to end.
- Parts of the ship and land `SKILL.md` files and `scripts/trackers/command.py`.

I ran only `git`, `grep`, `sed`, `cat` and `ls`, and not the gate.
