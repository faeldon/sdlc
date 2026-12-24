VERDICT: CHANGES

- CHANGE: .sdlc/work/552-cut-supervisor-prose/checks.md: *Orienting keeps its reads and its pointer* greps multi-word phrases (`sdlc.py status`, `factory.py sweep`, `factory.py train`, `factory.py instruct --list`, `factory.py sdlc-path`) one line at a time with `grep -qF "$words" "$f"`, so a rewrap of `orienting.md` fails it while the words are still there. Join the lines and squeeze the spaces first, as *The docs say what orienting holds* does: `tr -s '[:space:]' ' ' < "$f" | grep -qF "$words" || { echo "gone: $words"; exit 1; }`.

## Notes

**Nits**
- NIT: .sdlc/work/552-cut-supervisor-prose/checks.md:22: in *Tests only tightened*, and in the `git ls-files` lines of both diff checks, the pipe into `grep -c .` hides a failing `git` command, so a `SDLC_BASE` that doesn't resolve would pass *Tests only tightened* with nothing compared {tests S low}
- NIT: .sdlc/work/552-cut-supervisor-prose/checks.md:36: the spec's Verification says the checks use no `$` or redirect so `precheck` can run them unattended, but the three orienting and docs checks use both, and D1 asks only about `"$SDLC_BASE"` {tests S low}

**Coverage**
| Requirement | Proved by |
|---|---|
| R1, R2 | `test_the_supervisor_s_prose_stays_under_its_budgets`; its docstring records the old and new sizes |
| R3 | the `FACTORY_BUDGETS` ceiling, lowered to 31,500 |
| R4, R6 | `test_the_build_skill_keeps_its_guards` |
| R5 | `test_the_build_skill_runs_the_same_commands` |
| R7 to R11 | the gate and the sections of `checks.md` |

- **The new tests match the base:** I read the base files through `git show`. Every guard and condition is present there, the base's command set equals `BUILD_COMMANDS`, and the eight files total 96,029 bytes. The test's list matches the spec's two tables.
- **Guards are checked per file:** "you never edit `spec.md` yourself" appeared twice in the base `answers.md` and appears once now. The test and R4 both accept that.
- **They can fail:** the build report says the builder broke each of R1 to R6 in a scratch copy and saw the test go red. I didn't repeat that.

**Checks in `checks.md`** (read, not run)
- *Tests only tightened*: should pass. It fails on another test file or a removed line.
- *Orienting keeps its reads and its pointer*: should pass today, but is brittle (the CHANGE above).
- *Orienting's weighing is gone*: should pass. It would fail on the base, which has all six headings.
- *The docs say what orienting holds*: should pass. It would fail on the base, where both docs have the phrase.
- *Prose alone*: should pass. It fails if a listed path is touched.

**Test run**
- The gate record (`./check.sh --round`, `Scope: round`) shows PASS, exit 0 and an unchanged tree. Its last 80 lines hold no pytest count.
- I tried to run the three budget and guard tests plus the two new guard and command tests (four named tests in all). Both tries exited 75 because the machine's slots stayed short, so none of them ran. My verdict doesn't depend on them.
