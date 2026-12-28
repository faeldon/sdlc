I built both fixes, and the full gate passes. The work is uncommitted for the landing.

## Report — 648, round 1

### Slices built
1. **Acceptance checks run under errexit.** `cmd_accept()` (`scripts/sdlc.py`) now runs each check as `_sh(ERREXIT + check["command"])`, where `ERREXIT = "set -e; "`. I put the prefix on the command's first line, so the shell's error messages still give the check's own line numbers. `_sh()` itself is unchanged: it stays pinned to the copy in `trackers/command.py`, and a host's other commands still run without errexit. A check's reported `command` is still what the check says. Because the call is still `_sh(...)`, the test that every host command gets `host_env()` still sees `cmd_accept`. The precheck, the landing and the train all run checks through this same `accept`, so they get errexit too.
2. **A "none" reason is no skip.** In `skipped_reviews()` (`scripts/run_records.py`), a new `_says_none()` looks at the first word, lower-cased with any `().,;:` stripped. If it is `none`, `n/a` or `na`, the line is no skip. This works for the whole body (`- SKIP REVIEW: none (…)`) and for the reason after the reviewer (627's line). Every other skip line reads as before.
3. **Docs updated:**
   - `templates/checks.md`, and the identical copy in `plugins/factory/agents/builder.md`, now say a check runs under `set -e`. Builder.md's checks paragraph says the landing reruns a check under `set -e`.
   - `docs/REFERENCE.md`'s *acceptance checks* paragraph says errexit applies, which forms it leaves alone, and that only checks run this way.
   - Builder.md's skip rule and `plugins/factory/README.md`'s *The builder lays out the panel* say a reason starting with `none` or `n/a` skips nothing.

### Tests added
- `tests/test_acceptance.py::test_accept_fails_a_check_any_of_whose_commands_fails`: a two-line `false` / `true` check fails, and its reported command is unchanged.
- `tests/test_acceptance.py::test_accept_keeps_the_forms_errexit_leaves_alone`: these all still pass: `if ! grep …; then exit 1; fi`, `grep -q x f || exit 1`, `! grep -q y f`, `false | true`, and a multi-line `for` loop.
- `tests/test_run_records.py::test_a_skip_whose_reason_is_none_keeps_the_reviewer`, four cases: 627's exact line, `None.`, `n/a, …` and a bare `none (…)` with words after it. Each reads as no skip, while a real `ux` skip beside it still reads.

### Prove it can fail
- **errexit:** I took `ERREXIT +` out of the `_sh(...)` call in `cmd_accept`. `test_accept_fails_a_check_any_of_whose_commands_fails` failed on its assertion: the check reported `exit 0, passed: True`. I restored the line and the test went green.
- **none reason:** I removed the `if sep and _says_none(why): continue` line. Three cases of `test_a_skip_whose_reason_is_none_keeps_the_reviewer` failed on their assertions: 627-kept-review read as `('behaviour', 'none (left out on purpose…)')`, none-stop as `('behaviour', 'None.')`, and n/a-comma as `('ui', 'n/a, …')`. The fourth case, `- SKIP REVIEW: none (…)`, is covered by the other `_says_none(body)` call, and it was red before I wrote any of the fix: it was read as naming a reviewer `none`. I restored the line and all four went green.

### Named runs
- `uv run --group dev pytest -q tests/test_acceptance.py tests/test_run_records.py`: 83 passed.
- `pytest` on test_skills, test_prompts, test_defaults, test_acceptance, test_run_records, test_modules and test_windows (`-n 4`): 1628 passed.

### Notes
No `plan.md`, nothing left in `notes.md`, and no `checks.md`, since every requirement has a suite test.

- DECISION: [default: policy] Ship 648 as `impact: patch`? Going ahead with patch, as the intent recommends, unless told otherwise.
  - OPTION: patch — a check now fails only where it should already have failed, and REFERENCE.md now says so
  - OPTION: minor — a host's existing checks can start failing, which a minor flags as a visible change
  - WHY: no open change here has a `checks.md`, and closed changes' checks are never run again

- UNTESTABLE: none
- SKIP REVIEW: behaviour: none (left out on purpose: the diff changes how every acceptance check runs and how skip lines read, so behaviour review stays)

## Evidence

- `uv run --group dev pytest -q tests/test_acceptance.py -k … tests/test_run_records.py -k …` before the fix: 5 failed, 1 passed. The failures were the hollow check and the four none-reason cases, on their assertions.
- The same files after the fix: 83 passed. The two broken runs above failed on their assertions, and both went green again once restored.
- The seven-file related-test run (`-n 4`): 1628 passed.
- `uv run --quiet --script scripts/sdlc.py drift`: `breaking`, `refresh` and `report` all empty.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 516 files already formatted. Two earlier runs of `factory.py check 648` were red on lint: two overlong docstring lines, then one test string the formatter wanted in single quotes. I fixed both, and the last `factory.py check 648` ran to the end, finishing with `✔ Validation passed`. It warned that the remote gate mirror's Actions budget is spent, so remote gates run on this machine until 2027-01-01.
- I searched with `git grep -n "SKIP REVIEW"` and `git grep -n "set -e\|errexit"` over `docs`, `README.md`, `plugins/factory/README.md` and `skills`. The only places that restate either rule are the ones I updated: REFERENCE.md and the factory README's panel paragraph, plus the template and builder.md.
