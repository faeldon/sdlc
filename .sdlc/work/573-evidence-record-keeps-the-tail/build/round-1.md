I rewrote the evidence paragraph in `builder.md` and `resolver.md`, both copies word for word. It now gives the two facts the intent asked for, and nothing the judge checks has changed. The full `check` passed after the last edit (9905 passed, 89 skipped, validation passed), and nothing has been edited since. The work is uncommitted.

**The new paragraph:** "The script reads each exit from your session, and its record keeps each command's exit and the last 20 lines of its output, so a `| tail` or `| head` adds nothing to your evidence and hides the exit: behind a pipe the exit is the last stage's, unless `set -o pipefail` is on earlier in the same call, and before a `;` it can't be read."

I checked the wording against `evidence.py` as it stands:
- **The tail:** `EVIDENCE_TAIL = 20`, and the record keeps that many lines (`_lines(...)[-EVIDENCE_TAIL:]`).
- **The pipe:** `_pipefail()` honours `set -o pipefail` only when an earlier part of the same call sets it and no `+o pipefail` turns it off since.
- **The `;`:** `_part_exit()` reads no exit for a command before a `;`.

**Plan.** The Approach touches three files, so `plan.md` has two slices: the test first, then the prompts. The build follows it with no changes.

**Test.** In `tests/test_evidence_record.py`, `CITES_GREEN` now holds the new paragraph. `test_the_evidence_prompts_ask_for_citations` also asserts that the paragraph says "the last {EVIDENCE_TAIL} lines", so if the constant changes, this test fails until the prompts are updated.

**Proof it can fail** (the Approach is the requirement):
- **Red first:** with only the test changed, it failed with `AssertionError: builder.md`.
- **Resolver copy:** I deleted "and before a `;` it can't be read" from `resolver.md` and the test failed with `AssertionError: resolver.md`. I put it back with Edit and it passed.
- **Tail link:** I set `EVIDENCE_TAIL = 30` in `evidence.py` and the test failed with `assert 'the last 30 lines of its output' in ...`. I put it back with Edit, and `git diff --stat` shows `evidence.py` unchanged.

**Docs.** `git grep -n "behind a pipe"` finds the paragraph only in the two prompts and the test, so no other doc needed updating. Nothing is left in `notes.md`. The change folder is still untracked in this worktree, as it was when I started.

**What I reran.** The script refused two citations, so I ran each again on its own: `ruff check` on the test file and `git grep -n "behind a pipe"`. Both exited 0.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
$ uv run --group dev ruff format --check tests/test_evidence_record.py && uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
$ uv run --group dev ruff check tests/test_evidence_record.py
$ git grep -n "behind a pipe"
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 573
```
