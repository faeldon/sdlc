VERDICT: PASS

I read the diff and the gate record, and I ran no tests myself. The intent is Tier 1 with no `spec.md`, so I took its Outcome bullets as R1–R4. The gate passed on both attempts, but its record carries no test count.

## Notes
- **R1 (option-shaped or invalid `git.base` is refused):** `test_a_base_git_would_misread_is_refused` covers `--output=<path>`, `bad..name` and `@{-1}`.
  - Each case checks four things: `git.base` is None, `trunk_refusal` names `git.base` with the reason, `config` lists the refusal as a warning, and the refusal reaches `status` output. It also asserts the `--output` file is never written.
  - The test fails on today's code, which resolves any set value.
  - `@{-1}` is a good case. It only fails because the code compares the name `check-ref-format --branch` returns with the original.
- **R2 (a spike `base` that isn't a full hex object id reads as no state):** `test_a_spike_state_whose_base_isnt_an_object_id_reads_as_none` covers `--output=x`, a short id, an uppercase id, an id plus a newline, `main` and an empty string. It also checks the id `--begin` wrote still reads back.
- **R3 (the spike's resume and drop never hand git an edited base):**
  - `test_a_spike_resumes_on_its_tip_not_an_edited_base` shows `--begin` starting afresh at the base branch's tip with no file written.
  - `test_a_spike_end_never_hands_git_an_edited_base` makes `--end` run `git log <base>..<branch>`, which would write a file. The `written..<branch>` directory is the planted target. The end is refused and the file is never written.
- **Once per name:** `test_a_base_name_is_checked_once` counts the `check-ref-format` calls across three resolutions of the same name. `_BASE_NAMES` is added to the `RESET` tuple in `tests/in_process.py`, so tests stay independent.
- **Callers:** every `trunk_refusal(..., None)` caller I grepped in `sdlc.py`, `closing.py` and `retro.py` now passes `base_source`, so the refusal reason isn't lost.
- **Checks:** there is no `checks.md`. None is needed, since the tests fail without the change.
- **Gate:** `./check.sh --round --remote` passed on attempt 1 and attempt 2 (`GATE: PASS`, exit 0).

- NIT: tests/test_config_resolution.py:600: no test pins that a valid `git.base` still resolves to `("trunk", "config")` after the new check, except the once-only test's incidental assertion {tests S low}
