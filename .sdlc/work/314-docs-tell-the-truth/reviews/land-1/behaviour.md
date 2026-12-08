VERDICT: PASS

## Notes

The change is text only, so the spec names no runtime path to run. The closest ones are the tests that pin the edited texts, `drift` and `config`:

- The named tests passed (747).
- `drift` reports nothing breaking, to refresh or to report, so the new `checks.md` hash in `.sdlc/setup.json` matches the template.
- `config` reads `.sdlc/config.toml` with no warnings.
- The whole suite's result is this round's gate record, `build/land-1.gate.md`: PASS, exit 0.

I compared the corrected sentences with the code:

- **Host commands:** `_run_check()` runs with `child_env(jobs)`. `_run_setup()` and `shots()`, including its server start, run with `child_env()`, which leaves `SDLC_CPUS` as the factory process has it. The `landing.py` docstring, both factory README passages and REFERENCE.md agree with that.
- **`runs/unrecorded`:** `verdicts` reaches it through `evidence_problems()` and `unrecorded()`, as AGENTS.md now says.
- **Function heat:** `function-heat.py`'s `FILES` lists eight scripts, and the config comment no longer gives a count.

I did not run `checks.md`. This is what I expect of each check, from reading the files; all are read-only:

1. **`landing.py`'s docstring:** passes. No line ends in "the only", and the `_run_setup()` and `shots()` wording is there.
2. **The factory README names `shots`:** passes. The expected phrase is in the host-command sentence.
3. **REFERENCE.md and `SDLC_CPUS`:** passes. The old opening is gone and the new clause is there across a line break, which the check's whitespace squeeze handles.
4. **The `retro.indicators` comment:** passes. "the four scripts" is gone and "`function-heat.py`'s `FILES` lists" is on one line.
5. **AGENTS.md's `verdicts` list:** passes. The expected phrase is there across a line break.
6. **The checks template and the builder's quote:** passes. Both hold the factory-landing phrase.
7. **Ship's factory brief:** passes. The old wording is gone and `build/*.evidence.md` is named.

The stale wording left in `_run_check()`'s own docstring, `guide/process.md` and `docs/FEATURES.md` is already recorded in `notes.md` with dispositions, so I don't raise it again.

## Evidence

$ uv run --group dev pytest tests/test_defaults.py tests/test_skills.py tests/test_modules.py -q -p no:cacheprovider
$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --quiet --script scripts/sdlc.py config
$ grep -nE "def (_run_check|_run_setup|shots|child_env|_run_loop|unrecorded|evidence_problems)\b|child_env\(|_sh\(|\"sh\", \"-c\"" plugins/factory/scripts/*.py; grep -n "FILES" -A12 .sdlc/function-heat.py | head -30
$ grep -n -A14 "^def child_env" plugins/factory/scripts/factory.py; grep -n -A10 "^def evidence_problems" plugins/factory/scripts/evidence.py; grep -n -A16 "^def unrecorded" plugins/factory/scripts/evidence.py; grep -n "subprocess\.\(run\|Popen\)" plugins/factory/scripts/*.py
$ git status --short; grep -rn "evidence_problems(" plugins/factory/scripts/ | head -20; grep -n "def cmd_verdicts\|def verdicts" plugins/factory/scripts/*.py
$ grep -nw "only" plugins/factory/scripts/landing.py | grep -E "only.{0,2}$"; grep -n "Every host command\|four scripts\|with its output and" docs/REFERENCE.md .sdlc/config.toml skills/ship/factory.md plugins/factory/README.md
