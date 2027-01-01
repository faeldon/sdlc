# Round 1 report: 839, gate and acceptance-check records hide credentials and the repo's listed patterns

Built all six steps of the Approach. It is left uncommitted on the change's branch. The full gate (`factory.py check 839`) is green, with no code edited after it.

## Slices

1. **One cleaner, in `scripts/run_records.py`.** `REDACTED`, `SECRET_NAME` and `SECRET_SHAPES` moved there from `evidence.py`, along with a new `redacted()`. The checking and compiling of the `[evidence]` patterns moved there too, as `evidence_table()` and `redact_shapes()`.
   - `evidence.py`'s `redacted_calls()` and `factory.py`'s `_evidence()` and `evidence_redact()` now call these.
   - Both faults are fixed: `==` is read as one separator, so `assert token == 'abc'` now ends `== <redacted>`. `::` is never a separator, so `TestSecret::test_y` keeps its name.
   - Text that starts inside a private key is hidden up to the key's end.
   - A listed pattern never matches inside a `<redacted>` already written, so cleaning twice gives the same text as cleaning once.
   - `cleaned_record()` cleans only what a command printed: each block of indented lines as one text, plus the text after `Fallback:` and `- problem:`. The record's own lines are untouched.
   - `output_record()` names the six records that hold command output.
2. **Every writer cleans the output before cutting it to 80 lines:**
   - the gate's output and the `Fallback:` reason (`_gate_step()`, with the patterns taken from the config it already holds);
   - each acceptance check's output and `- problem:` lines (`_accept_attempt()`);
   - what a busy gate reports as held, by whom and until when (`parking.busy_of()`);
   - the hand gate's output (`sdlc.py cmd_gate()`). A new `_redact_at()` reads the patterns from the base branch's `factory.toml`, whether or not the factory is enabled.
3. **Older records.**
   - `forbidden_lines()` now names a line of an output record when cleaning would change it, by file and line only, never the text.
   - `defuse` runs those records through `cleaned_record()`. It vouches for a rewritten file only if the ledger vouched for it before; this also applies to evidence records, which it used to leave unvouched.
   - A person's own files are not searched for credentials.
4. **The bisect.** `tests/failed_gate.py` has a `HIDDEN` mark. A failing test id holding it names nothing, in pytest's own lines or in a remote block, so the whole check runs.
5. **Docs.** What `[evidence] redact` covers, in the factory README (its config comment, a new paragraph, and the bisect passage for a host's own `bisect_check`) and in REFERENCE.md's hand-gate passage.

## Tests added, and what they prove

- `tests/test_record_redaction.py` (new):
  - the two corrected shapes;
  - cleaning twice gives the same text;
  - a key whose start was cut off is hidden;
  - the pattern table is checked as before;
  - a record is cleaned in its output only;
  - which records hold output;
  - `test_every_writer_of_command_output_cleans_it`: parses the scripts for every function that cuts output to the 80-line tail and checks each one, and `busy_of`, calls `redacted()`;
  - an older record is refused, then cleaned, then accepted, still vouched;
  - a person's file is not searched;
  - the bisect's mark matches the records' mark.
- One test each for the gate (a fail and a pass), the `Fallback:` reason, the park's busy fields, the accept record (a fail and a pass) and the hand gate (a fail and a pass, with the change's own `factory.toml` ignored). Each checks that no token, listed pattern or line of a 100-line key is left, that the test name survives, and that the record is still vouched for and reads back the same.
- `test_a_test_id_its_record_hides_part_of_names_none`, in `tests/test_failed_gate.py`.

## Proving each test can fail

Each break was a small edit, run by test name, seen red on its assertion, then put back with Edit and run green.

- **Step 1, `==` and `::`:** I put the separator back to `[=:]`. `test_a_comparison_hides_the_value_after_it` failed on `token =<redacted> 'abc'`, and `test_a_test_id_keeps_its_name` failed on the mangled test name.
- **Step 1, a key whose start was cut off:** I removed the leading-key shape. `test_a_key_whose_start_was_cut_is_hidden_to_its_end` failed.
- **Constraint, cleaning twice:** I made listed patterns match inside a mark. `test_cleaning_twice_is_cleaning_once` failed, on `<<redacted>…`.
- **Step 2, the gate:** I dropped `redacted()` from `_gate_step()`'s output. `test_a_gate_record_hides_what_the_repo_never_commits` failed: the record held the key's last 80 lines, which is the cut-inside-a-key case.
- **Step 2, `Fallback:`:** I dropped `redacted()` from the reason. `test_a_fallbacks_reason_hides_a_credential` failed with the token in the line.
- **Step 2, acceptance checks:** I dropped `redacted()` from `_accept_attempt()`. `test_the_accept_record_hides_what_the_repo_never_commits` failed.
- **Step 2, the hand gate:** I passed no patterns in place of `_redact_at()`. `test_the_hand_gate_record_hides_what_the_repo_never_commits` failed on `widget-42`, which also shows the base branch's list is read.
- **Step 2, the park:** I dropped `redacted()` from `busy_of()`. `test_busy_payload_hides_what_the_repo_never_commits` failed.
- **Step 3, `forbidden_lines()`:** I removed `or n in cleaned`. The older-record test failed with nothing named.
- **Step 3, `defuse` cleaning:** I made it skip `cleaned_record()`. The older-record test failed with every line left.
- **Step 3, `defuse` vouching:** I turned the vouch off. The older-record test failed on "still the script's record".
- **Step 4, the bisect:** I removed each `HIDDEN` check in turn, from pytest's lines and from the remote block. `test_a_test_id_its_record_hides_part_of_names_none` failed each time, naming the half-hidden id.
- **Step 5:** `test_every_writer_of_command_output_cleans_it` failed before the writers were built, on `cmd_gate` not calling `redacted()`.

## Along the way

- `test_modules.py` updated for the names that moved and for evidence.py reaching `run_records`. `test_evidence_record.py` and `test_factory_loop.py` now point at the new homes.
- The shared noisy-output helpers live in `tests/factory_helpers.py`. Importing them from the new test file broke `test_round_gate::test_every_load_of_a_left_out_file_is_named`.
- The first full check was red on that test, and on `test_train::test_the_step_memos_change_no_step` (487 git processes, over its bound of 485). `_gate_step()` now takes the patterns from the `cfg` it already holds, which brought the count back within the bound.
- The lists the docs restate are brought in line:
  - the leak scan's list of what it refuses, in the factory README, `train.leak_scan()`'s docstring and the landing gate's message in `_leak_output()`;
  - the row for `run_records.py` in CONTRIBUTING.md's *Layout* and its module docstring;
  - the docstrings of `evidence.py` and `parking.py`.

No `plan.md`. `notes.md` holds two unticked follow-ups:
- The red attempt a pull request's checks leave isn't cleaned as it is written; `forbidden_lines()` and `defuse` still catch it.
- `_accept_attempt()` still makes one extra `git show` per run.

- DECISION: [default: spec] Leave `runs/parked.md` out of what the landing searches in records filed before this change? Going ahead with leaving it out unless told otherwise.
  - OPTION: leave it out — the next gate attempt that isn't busy removes a park, so an old one seldom lands; a park written from now on is already cleaned
  - OPTION: search and clean it too — covers an old park still there at landing; adds a seventh record type to the scan
  - WHY: the intent names only the gate, acceptance-check and hand-gate records for older text

## Evidence

- `uv run --group dev pytest -q -n 1 tests/test_record_redaction.py tests/test_evidence_record.py tests/test_modules.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_failed_gate.py tests/test_hand_gate.py tests/test_land_checks.py tests/test_evidence.py`: 922 passed.
- `tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_record_redaction.py tests/test_failed_gate.py`: 827 passed and 1 failed (a phrase the docs have retired, in my README paragraph). After the fix, `tests/test_feature_map.py`: 16 passed.
- Each break above was run by test name and seen red on its assertion, then green once put back.
- The first `factory.py check 839` ran on the remote and was red on `test_round_gate::test_every_load_of_a_left_out_file_is_named` and `test_train::test_the_step_memos_change_no_step` (487 > 485).
- After the fixes, those two tests plus the eleven new or moved writer and cleaner tests: 17 passed. `test_train.py::test_the_step_memos_change_no_step`: 1 passed. The gate's three redaction and fallback tests: 3 passed.
- `ruff check .`: all checks passed. `ruff format --check .`: 558 files already formatted.
- The second `factory.py check 839` passed, ending with `claude plugin validate --strict`'s "✔ Validation passed". Run again, it said this code had already passed a check and ran nothing.
- `git grep` of README.md, docs/, the factory README, AGENTS.md and the scripts for the moved names, `forbidden_lines`, `defuse` and `[evidence] redact` found the leak-scan lists and the layout row updated above.
