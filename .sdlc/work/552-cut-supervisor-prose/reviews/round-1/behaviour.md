VERDICT: PASS

The end-to-end path a script can reach does what the spec says. The person's trial of `/sdlc-factory:build` up to its question, and the check after a context summary inside a live session, are still theirs to run.

- **Context-summary hook:** run with the agent-session variable unset, it printed the new `orienting.md` whole, then the open instructions.
- **Tests:** the three new tests, the budget test and `tests/test_supervisor.py` passed (69 tests).
- **Sizes:** `orienting.md` is 2,521 bytes. The build skill's eight files total 57,870, and `SKILL.md` alone is 31,387. All are under their ceilings.
- **Suite:** the gate record (`build/round-1.gate.md`, `Scope: round`) is green, and I did not rerun it.

- FINDING: Step 1 no longer tells the supervisor to show the permission mode or `[ui]`'s `serve` and `paths`, and `start`'s `preview` (`build_preview()`) prints neither. They now appear only in `details`, which the person sees on choosing `show the details`, so a yes can approve starting the dev server without it having been on screen. The spec's Design allows this cut because `details` carries these terms, but the person may want to know before landing.

## Notes

I read the `checks.md` sections and did not run them.

- **Tests only tightened:** expected to pass. The diff under `tests/` is `tests/test_skills.py` alone, its one removed line is `FACTORY_BUDGETS`, and I saw no new untracked test file. This assumes `SDLC_BASE` is the change's own base (`c94c4dee`); `main` has since moved past it.
- **Orienting keeps its reads and its pointer:** expected to pass. All seven strings are in the file, each unbroken on one line.
- **Orienting's weighing is gone:** expected to pass. None of the six headings is in the file.
- **The docs say what orienting holds:** expected to pass. The diff removes "one change or several" from the README paragraph and the `docs/FEATURES.md` entry, and both still name `prompts/orienting.md`.
- **Prose alone:** expected to pass. The diff touches no script, `skills/status` or land skill file.

The land skill still says that whether to land now or wait is in `orienting.md`. That now holds only indirectly: `orienting.md` points to `skills/status/factory.md`, which has *Landing now, or waiting*.

One command exited 75 because the machine's slots stayed short. It ran on the second try.

## Evidence

$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets" "tests/test_skills.py::test_the_build_skill_keeps_its_guards" "tests/test_skills.py::test_the_build_skill_runs_the_same_commands" "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets" tests/test_supervisor.py 2>&1 | tail -15

$ env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook

$ wc -c plugins/factory/prompts/orienting.md plugins/factory/skills/build/*.md

$ git diff HEAD -- docs plugins/factory/README.md tests | cut -c1-900

$ sed -n 2163,2420p plugins/factory/scripts/factory.py
