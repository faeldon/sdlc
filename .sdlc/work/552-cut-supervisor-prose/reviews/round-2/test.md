VERDICT: PASS

- NIT: .sdlc/work/552-cut-supervisor-prose/checks.md:22: in *Tests only tightened*, and in the `git ls-files` lines of both diff checks, the pipe into `grep -c .` hides a failing `git` command, so a `SDLC_BASE` that doesn't resolve would pass *Tests only tightened* with nothing compared {tests S low}
- NIT: .sdlc/work/552-cut-supervisor-prose/checks.md:36: the spec's Verification says the checks use no `$` or redirect so `precheck` can run them unattended, but the three orienting and docs checks use both, and D1 asks only about `"$SDLC_BASE"` {tests S low}

## Notes

**Kept changes, all three made:**
- **`seed.md` S4:** it shows the run again after the draft. When `preview` ends in "… more lines", it shows `details` and each role's model from `models_at`, which `factory.py` does print.
- **`checks.md`, *Orienting keeps its reads and its pointer*:** it now joins the lines and squeezes the spaces before each grep.
- **`plugins/factory/README.md`:** the `fresh` sentence now says it shows what moved and the undo, or how far behind a held run is.

**What I ran:** the four tests below, in the foreground and named; all passed (`4 passed in 77.78s`).

`uv run --group dev pytest -q` on these tests in `tests/test_skills.py`:
- `test_the_supervisor_s_prose_stays_under_its_budgets`
- `test_the_factory_build_and_land_skills_stay_under_their_budgets`
- `test_the_build_skill_keeps_its_guards`
- `test_the_build_skill_runs_the_same_commands`

**Gate:** `build/round-2.gate.md` shows `GATE: PASS`, `./check.sh --round`, `Scope: round`, exit 0, tree unchanged. The lines it keeps show no test count.

**Sizes:** `SKILL.md` is 31,466 bytes against a ceiling of 31,500. The build skill's eight files total 58,167 against 62,500, and `orienting.md` is 2,521 against 6,000. These match what the test comments record.

**Coverage:**
- **R1 and R2:** the supervisor prose budget test.
- **R3:** the lowered `FACTORY_BUDGETS` entry.
- **R4 and R6:** the guards test, which also fails if a side file is added or removed.
- **R5:** the commands test, which compares the command sets exactly.
- **R7 to R11:** the sections of `checks.md`. For R7, the only test file changed is `tests/test_skills.py`, and the only line replaced is `FACTORY_BUDGETS` (with a comment added above it).

**Checks, expected at landing (I ran none):**
- ***Tests only tightened*:** passes, given a base that resolves.
- ***Orienting keeps its reads and its pointer*:** passes, and fails if a read or pointer is dropped.
- ***Orienting's weighing is gone*:** passes, and fails if one of the six headings returns.
- ***The docs say what orienting holds*:** passes, and fails if the old phrase returns.
- ***Prose alone*:** passes, and fails if a script or the status or land skill is touched.
