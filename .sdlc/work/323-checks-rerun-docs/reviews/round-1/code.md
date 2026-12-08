VERDICT: CHANGES

- CHANGE: [correctness] guide/process.md:292: "the landing reruns it through `factory.py accept`, before its commit and again as stacked" is not always true. `_land_readiness()` (`plugins/factory/scripts/landing.py`, around line 1729) asks for `accept` before the commit only when `_accept_state() != "PASS"`. So checks the build's `precheck` already passed on the change as it stands run again only as stacked, as the land skill's Step 3, the factory README and REFERENCE.md all say. Qualify the clause, for example "the landing reruns it through `factory.py accept`, before its commit (unless the build already passed it on the change as it stands) and again as stacked on the changes landing ahead of it". That keeps the phrase `checks.md` greps for. Then run `sdlc.py record` again.
- CHANGE: [correctness] docs/FEATURES.md:166: the `checks.md` entry has the same unconditional "before its commit and again as stacked". Qualify it the same way: before its commit only when the build's `precheck` hasn't already passed it on the change as it stands, and always again as stacked.

- PREEXISTING: [correctness] templates/checks.md:4: "The landing reruns every one from the checkout root before it commits (… `factory.py accept` for a factory change)" also leaves out that a factory landing skips the pre-commit run for checks `precheck` already passed, and that it runs them again as stacked.

## Notes

- NIT: plugins/factory/skills/land/SKILL.md:146: the "fullest form" still says "its undone notes carried or dropped", but `land_question()` says "its undone notes carried, filed as bugs or dropped" when an undone note is a bug; use the longer wording {docs S med}

**Done well**
- The land skill's two edited clauses match `land_question()` word for word and sit in the script's order.
- The new `_run_check()` docstring agrees with `landing.py`'s header, and no code changed.
- The guide edit is not mirrored into `.sdlc/SDLC.md`, its heading is unchanged, and `.sdlc/setup.json` was recorded again.

**What I ran**
- I read the diff, `git status`, `checks.md`, the builder's report and the code paths named above.
- I ran no tests. The gate record `build/round-1.gate.md` is PASS (`./round-check.sh`, `Scope: round`).
