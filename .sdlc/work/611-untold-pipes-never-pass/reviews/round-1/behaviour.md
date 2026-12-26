VERDICT: PASS

## Notes

- **`checks.md`, "The judge's docstrings say the new rules":** I read it and also ran its three `grep` commands as a read-only check. All three found nothing, so the block exits 0. The old phrases are gone from `evidence.py`. I expect it to pass at landing.
- **Not run:** the full suite, as the gate's record covers it. I ran only the named tests below.

## Evidence

- **Gate record:** `build/round-1.gate.md` shows GATE: PASS. It has two attempts, both `./check.sh --round --remote` with scope round and exit 0. I did not rerun the gate.
- **Named tests:**
  - I ran 14 tests from `tests/test_evidence_record.py` and `tests/test_machine.py` with `-n 2`, selected by name with `-k`. All 14 passed in 1.57s.
  - They cover the spec's R1 to R8 pins, among them `later_untold`, `later_told_green`, `pipe_before_the_final`, `shlex_cant`, `every_captured_run`, `no_stage_line_never`, `hook_refused_call_leaves` and `set_v_keeps`. They also include `no_stage_file_is_left` and `stage_lines_go`.
  - I did not check that these tests fail on the base branch.
- **Verbose capture rule (R8):** I read `READING_RE` at `evidence.py:496`. It matches the spec's text.
  - `set` and `shopt` stop at a separator (`;`, `&`, `|` or a newline).
  - `alias` needs a word boundary, so `alias_x` is not matched.
  - By reading the pattern, `set -e -v`, `set -x -v`, `set -euo pipefail -o verbose` and `shopt -o -s verbose` match, so they get no capture.
  - `set -e -x; a | b`, `git reset -v | cat` and `grep -v x f | wc -l` do not match, so they keep theirs.
- **The spec's own end-to-end path:** the spec names no command a person would run. The closest are the tests above, and they pass.
