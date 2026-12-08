I built both slices of 315 and left them uncommitted. The named tests, lint and format check pass. The full gate run I started through `factory.py check 315` hit the background time limit and was stopped without a result, so I didn't restart it. The script's own gate will run the whole suite on this build. Whether CI's Windows job on `main` goes green can only be seen after this lands.

I wrote `plan.md` even though this is Tier 1, because the change touches more than a couple of files.

**Slice 1: the Windows check now covers the helpers portable tests call** (`tests/test_windows.py`)
- New `_helper_findings()`. For each portable test it follows the module-level functions the test uses, in its own file and in `tests/conftest.py`, and the ones those call in turn.
- In each of those helpers it flags three things: a text read or write with no encoding, a text-mode `run`/`check_output`/`Popen` with no `encoding=`, and a text write with no `newline=`. It reuses the existing `_unencoded` and `_unlf_writes` rules.
- New tests:
  - `test_every_portable_test_s_helpers_name_their_encoding[*]`, one per test file, proves the second Outcome.
  - `test_an_unencoded_helper_of_a_portable_test_is_caught` uses a planted example to show it catches a helper reached directly, one reached through another helper, and one in conftest, and leaves an unreached helper alone.
- Both failed first because `_helper_findings` didn't exist yet. Once it did, the check found about 120 places in 20 test files and conftest's `gh` fixture.
  - Most were `write_text(..., encoding="utf-8")` with no `newline=`. The rest were a few git helpers with `text=True` alone, and two reads with no encoding.
  - I added each missing keyword with a throwaway script that used the same AST walk, then ran `ruff format` and read through the diff.
- Per the Approach, `_git()` in `tests/test_sdlc.py` now uses `encoding="utf-8", errors="replace"`, and the write at line 3256 now passes `newline="\n"`.

**Slice 2: one file-or-empty read** (`scripts/factory_records.py`)
- New `_text_or_empty(path)` reads UTF-8 with `errors="replace"`, or returns `""` when there's no file. It lets `OSError` through so each caller keeps its own error handling.
- I named it differently from the intent's `_read_text` because `sdlc.py` already has a `_read_text` that returns `None`; `plan.md` says so.
- These readers now go through it:
  - `specifying()` (its local `text_of` is gone)
  - `reading()`'s decision and ledger reads
  - `confirmed_defaults()`
  - `card_reading()`'s ledger read. This one was strict with no `try`, so a stray byte in `decisions.md` used to crash a board card.
- Three readers keep their own strict read, each saying why next to it:
  - `open_ledger()`: ship ticks defaults in this file, so a byte that won't decode should be reported as a problem, not read past.
  - `vouched_in()`: it must agree with `factory.py`'s strict `vouched()`.
  - `_terms()`: it is a pinned copy of `factory.py`'s.
- Tests, both in `tests/test_modules.py`, both seen failing first (one with `UnicodeDecodeError`, the other because the helper didn't exist):
  - `test_a_stray_byte_in_the_ledger_reads_past_it`: a ledger with byte 0x97 reads past it in `card_reading`, `confirmed_defaults` and `reading`.
  - `test_factory_records_reads_file_or_empty_through_one_helper`: an AST check that no other reader keeps its own `read_text(…) if … is_file() else …`, except the two strict readers it names.

**Test runs**
- The record readers' consumers plus the Windows checks: 968 passed, 29 skipped.
- The full portable set: 1535 passed, 30 skipped.
- `ruff check` and `ruff format --check` are clean.

**`plan.md`** now records what the check found and how the kept-apart readers say why.

**`notes.md`** has two unticked items:
- `cost()` still reads `runs/costs.jsonl` strictly with no `try`. It returns `None` rather than `""` when there's no file, and it is pinned to `factory.py`'s `run_cost()`, so I left it out.
- The helper check doesn't follow helpers imported from other modules; that's the reach the Approach set.

No decisions raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_board.py tests/test_factory_decisions.py tests/test_evidence_record.py tests/test_hand_gate.py tests/test_windows.py
$ uv run --group dev pytest -q -m portable -n 4
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
