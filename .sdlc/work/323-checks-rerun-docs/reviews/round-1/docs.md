VERDICT: CHANGES

- CHANGE: [context] guide/process.md:292: the new text says that for a factory change "the landing reruns it through `factory.py accept`, before its commit and again as stacked". The run before the commit happens only for checks the build's `precheck` hasn't already passed on the build as it stands (`plugins/factory/skills/land/SKILL.md` Step 3; `plugins/factory/README.md:166`; `docs/REFERENCE.md:1012`). A precheck pass is run again only as stacked. Edit to: "and for a factory change the landing reruns it through `factory.py accept`, before its commit (unless the build's `precheck` already passed it on the build as it stands) and again as stacked on the changes landing ahead of it". This keeps the phrase the change's own acceptance check greps for. Then run `sdlc.py record` again.
- CHANGE: [context] docs/FEATURES.md:166: the `checks.md` entry says "the factory landing reruns through `factory.py accept`, before its commit and again as stacked", with the same omission. Edit to: "and the factory landing reruns through `factory.py accept`, before its commit (unless the build's `precheck` already passed it on the build as it stands) and again as stacked".
- PREEXISTING: [context] templates/checks.md:4: the note says the landing reruns every check before it commits, including through `factory.py accept` for a factory change. A factory landing doesn't rerun, before the commit, a check that `precheck` already passed on the build as it stands.
- PREEXISTING: [context] plugins/factory/skills/land/SKILL.md:146: the "fullest form" of the question says "its undone notes carried or dropped". When a batch has a proposed bug, `land_question()` says "its undone notes carried, filed as bugs or dropped". This also falls short of the intent's outcome that the copy reads as `land_question()` words it, and it is a few words in a line this change already edits.

## Notes

- NIT: plugins/factory/scripts/factory.py:5671: the new sentence about `_run_setup()` and `shots()` now comes just before "Its environment is `child_env(jobs)`", so "Its" can read as referring to `shots()`. "A check's environment is" would avoid that. {docs S low}

**Done well**
- The `_run_check()` docstring now matches `landing.py`'s header word for word on who runs a host's command. It also agrees with `AGENTS.md:332` and `plugins/factory/README.md:961`.
- The two clauses added to the land skill's question, "slow gate" and the approval of failed or skipped cases, match `land_question()` in wording and order.
- The guide edit stays in `guide/`, and `.sdlc/setup.json` was recorded again.

**Read**
- The change's `intent.md`, `plan.md`, `checks.md`, `build/round-1.md`, the start of `build/round-1.gate.md`, and the diff. The folder has no `spec.md` or `decisions.md`.
- `AGENTS.md`, plus targeted searches and excerpts of `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `docs/FEATURES.md` and `plugins/factory/README.md`. I did not read these end to end, apart from `AGENTS.md`.
- `land_question()` and the related parts of `landing.py`, and the land skill's Steps 2 and 3.
- I ran only `git status`, `git diff`, `grep`, `sed`, `cat` and `ls`.
