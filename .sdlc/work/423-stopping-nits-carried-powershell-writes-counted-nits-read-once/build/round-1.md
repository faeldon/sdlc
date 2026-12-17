I built all three fixes, test first, and left them uncommitted. The full gate passed through the factory's `check` (6433 passed, 76 skipped; ruff and plugin validation green).

## Slices built

1. **A nit that predicts a stop is carried.** The approver and arbiter briefs now share one sentence: "A nit that says a later run would stop on it (a reply a mend can't fix, or a refusal a later step would hit) is never minor: it is carried to `notes.md`, at least as a seed."
   - **Approver:** such a nit's `- UNDONE:` line must be `→ seed:` (or `→ bug:`), never `→ nit:` or `→ dropped:`. If it is missing from `notes.md`, the approver escalates it as a look.
   - **Arbiter:** it may not drop such a change as style or taste. It keeps it, so the builder fixes it or carries it to `notes.md`.
   - **Test:** `test_a_nit_that_predicts_a_stop_is_never_minor` in `tests/test_skills.py` pins the sentence in both briefs and the approver's "never" clause. It failed before the edit and passes now.
2. **PowerShell's file writes are counted.** `scripts/metrics.py` has a new `PS_WRITES` list: `Set-Content`, `Out-File`, `Add-Content`/`ac` and `New-Item`/`ni`, matched in any case. `New-Item -ItemType Directory` (or `-ItemType:Directory`) doesn't count as a write. The `sc` alias is left out because it means `sc.exe` in PowerShell 7. The docstring no longer says these cmdlets are missed.
   - **Test:** 12 new cases in `test_a_shell_edit_is_known_by_its_command`, including directory creation and read-only calls (`Get-Content | Select-String`, `Test-Path`) that count as no write. 8 failed before the change; all 32 pass now.
   - `tests/test_guard.py` passes unchanged (114).
3. **`open-seed` reads the nits once.** A new `_nits_reader(main)` reads `sdlc.py nits` at its first call and returns that result to every later one. `_seed_nits()`, `_group_closed()` and `beyond_refusals()` now take it as an optional `read=`, and `cmd_open_seed()` hands the same reader to both checks. Other callers still do their own read, as before.
   - **Test:** the existing 412 test (`test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start`) now also checks that `nits` is read once. It was red at `['status', 'nits', 'nits']` and passes now with the same refusal. All 72 tests in `test_factory_seed.py` pass.

## `plan.md`
I wrote it because the Approach touches more than a couple of files. After building, I corrected it to say `sc` is not treated as an alias. `notes.md` has nothing left in it.

- DECISION: [default] An approver who finds a stop-predicting nit missing from `notes.md` escalates it as a look. Going ahead with that unless told otherwise.
  - OPTION: escalate as a look — fits the existing READY rule ("minor and written down in `notes.md`"); costs one person's look at the landing
  - OPTION: READY anyway, naming it under *For the person at ship* — no escalation; the nit can still be lost, which is the gap this change closes
  - WHY: the approver can't write `notes.md`, and its `- UNDONE:` lines cover only items already there, so escalating is the only way it can make sure the nit is carried
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py::test_a_nit_that_predicts_a_stop_is_never_minor
$ uv run --group dev pytest -q tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command
$ uv run --group dev pytest -q -n 4 tests/test_guard.py
$ uv run --group dev pytest -q tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
$ uv run --group dev pytest -q -n 4 tests/test_factory_seed.py
$ uv run --group dev ruff check scripts/metrics.py plugins/factory/scripts/factory.py tests/test_metrics.py tests/test_skills.py tests/test_factory_seed.py && uv run --group dev ruff format --check scripts/metrics.py plugins/factory/scripts/factory.py tests/test_metrics.py tests/test_skills.py tests/test_factory_seed.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 423
```
