The bisect of a red landing gate can now name the failed tests when the gate ran remotely, so each step reruns only those tests, not the whole suite. The full `factory.py check 645` ran last, with nothing edited after. The remote gate's budget is spent, so the check fell back to this machine. Its scrolled output didn't show pytest's last line, but the run record names `check` as its source. Nothing is committed.

## Slices built

1. **The new reading** (`tests/failed_gate.py`). When the gate's output ends with the remote gate's own list of failures, `named()` reads that list. The list starts at `The remote gate's failures:` and runs to the `Remote gate red (` line, or to the end of the output if that line is missing. It returns each `FAILED` id once, in order, whatever the single shard's summary in the output says. It names nothing, so the whole check runs, when the list is cut short (`... and <k> more`), names an `ERROR`, a ruff finding or a `Would reformat:` line, or holds no `FAILED` line. Each case gives its own reason. Output without that list is read exactly as before.
2. **One shared header.** `tests/failed_gate.py` now holds the list's header and end line as constants (`REMOTE_FAILURES`, `REMOTE_RED`). `tests/remote_gate.py` prints from them (`summary()` and `report_red()`), so the reader and the printer can't drift apart.
3. **Docs.** Updated the module docstring, the comment in `check.sh` and `docs/CONTRIBUTING.md`, the places that restate when the ids are named.

## Tests added (`tests/test_failed_gate.py`)

- `test_a_remote_failures_block_names_its_ids_whatever_the_shard_summary_says`: output shaped like 599's land-1. One shard's summary says `1 failed`; the list below it holds 20 ids plus a repeat. All 20 are named, in order, once each.
- `test_a_remote_block_it_cannot_trust_names_none` (5 cases): a cut list, `ERROR `, `ERROR: `, a ruff finding, `Would reformat:`. Each names none and gives its reason.
- `test_a_remote_block_with_no_failed_line_names_none`.
- `test_the_remote_block_s_lines_are_the_ones_remote_gate_prints`: `remote_gate.summary()` opens with the header `named()` looks for.

All the earlier local cases still pass unchanged. Before the code existed, the 8 new tests failed for the expected reason: the single-shard count refused the output. The one exception, the header test, failed on the missing constant.

## Proving each test can fail

Each break was made with Edit, its test run by name, then put back:
- I disabled the new reading (`if False and REMOTE_FAILURES in tail`). The naming test failed with `names 20 test ids for 1 failed`, and all 5 refusal tests failed on their reason.
- I turned off the refusal patterns. All 5 refusal cases failed: `['…test_0', '…test_1'] is None`.
- I removed the `if not ids` refusal. The no-`FAILED` test failed: 0 ids were named, not None.
- I dropped the de-duplication. The naming test failed: 21 ids named.
- I misspelled the header in `remote_gate.summary()`. The header test failed with `"The remote gate's failure:" == "The remote gate's failures:"`.

The tree is back to what I built.

## Runs

- `uv run --group dev pytest -q -n 2 tests/test_failed_gate.py tests/test_remote_gate.py`: 149 passed.
- `ruff check tests/` and `ruff format --check tests/`: clean.
- Full `factory.py check 645`, run last. Its output ended `✔ Validation passed`, then a warning that the mirror's Actions budget is spent, so remote gates run here until 2027-01-01.

No `plan.md`, nothing in `notes.md`.

- FINDING: The remote list only shows what the remote gate itself catches. If a shard's pytest step fails without printing any `FAILED` line (killed by a timeout, a crash at exit, a coverage failure), the list misses that shard's failures. `named()` would then name too few ids, and a bisect step could pass when it shouldn't. Today's single-shard count check had the same blind spot for other shards. Catching it would mean comparing the red shards named in the `Remote gate red (…)` line against the ids, which the list can't map back to shards.

- UNTESTABLE: none

## Evidence

`uv run --group dev pytest -q tests/test_failed_gate.py` before the code: 8 failed, 19 passed; after: 27 passed. Each broken run above was a `-k`-named run of `tests/test_failed_gate.py`, red on its assertion, and green again once restored. `uv run --group dev pytest -q -n 2 tests/test_failed_gate.py tests/test_remote_gate.py`: 149 passed. `uv run --group dev ruff check tests/`: All checks passed. `uv run --group dev ruff format --check tests/`: 213 files already formatted. Docs search: `git grep -n "failed_gate\|N failed\|names the failed\|bisect_remote" -- docs README.md AGENTS.md .sdlc/SDLC.md conftest.py check.sh` found `docs/CONTRIBUTING.md:156-161` and `check.sh:15-18`, both updated. `.sdlc/SDLC.md:80` says only "the tests the tip's red record names", still true, so I left it. `git grep "The remote gate's failures"` found the existing literals in `tests/test_remote_gate.py`, left as they are since they pin the printed text. `factory.py check 645`: ran after the last edit, its output ending `✔ Validation passed` and the warning that remote gates fall back here.
