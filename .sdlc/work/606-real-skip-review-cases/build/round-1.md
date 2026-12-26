I added the two real `- SKIP REVIEW:` replies from history to `skipped_reviews()`'s tests. The cases pass, but my full gate run came back red on one autopilot test this diff doesn't touch. I've rerun the two commands you flagged without a pipe; the results are below.

**Gate result:** the gate ran remotely and failed `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` with "runs/session-start.jsonl isn't a record the script wrote". That test passes locally (1 passed). The diff only changes `tests/test_run_records.py`, so the failure looks like the remote runner's environment, not this change. The gate will run again on this round.

No `plan.md`: the intent is Tier 1, not Tier 2 as the prompt said, and the change touches one file. `skipped_reviews()` itself is unchanged, because both real replies read correctly.

**What's in history:** two real replies, as the intent found on 2026-12-26.
- 586's skip line, in `build/round-1.md` at `d048a465^`.
- 590's prose mention, in its `build/round-1.md` in the open worktrees.

No open change's `build/` folder holds any other skip line, in any letter case. 569's matches are its own reports on designing the reader, not a builder's skip.

**The change, all in `tests/test_run_records.py`:**
- **New test `test_a_real_builder_report_reads_as_its_builder_meant`**, with two cases:
  - `586-skip-line`: the line copied exactly, backticks and closing full stop included. It must read as `("behaviour", <the full reason>)` with no problem.
  - `590-prose-mention`: the sentence that names the tag inside backticks. It must read as no skip and no problem.
  - A comment on each case names the change and commit it came from.
- **One invented case removed:** the line with a bare `behaviour` and `:` in the shapes test. 586's real line now tests that shape, as the intent's Approach allows. The backtick, dash, mixed-case and `none` cases stay, and so do the bad-line cases (no reason, blank reason, unknown reviewer, named twice). Those are edges no real reply has shown yet.

**Proving each case can fail** (the Outcome bullets count as requirements; the shape tests were not re-proved this round):
- **586's case:** I changed the reader so the reason stops at the first `;`. `586-skip-line` went red, its reason ending at "pins are updated". After putting the code back it passed.
- **590's case:** I let the reader find the tag anywhere in a line instead of only at its start. `590-prose-mention` went red with "is no reviewer". After putting the code back it passed.
- `scripts/run_records.py` is back as it was: `git diff --stat` shows only the test file changed.

**Tests run:** `tests/test_run_records.py` 9 passed; the autopilot test alone 1 passed. ruff format and ruff check are clean on the test file. No count, list or enumeration in the docs changed, so there was nothing to bring in line. `notes.md` holds nothing.

- FINDING: The remote gate fails `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` with "held: runs/session-start.jsonl isn't a record the script wrote", while the same test passes locally. So the remote runner may turn any change's round red whatever its diff.
- SKIP REVIEW: behaviour: the diff only adds and trims test cases in `tests/test_run_records.py`; no code under `scripts/` or `plugins/` changes, so no behaviour changes.
- UNTESTABLE: none

No decisions raised.

## Evidence

```
$ git log --all --format='%h %s' -i -G'skip review' -- '.sdlc/work/*/build/*.md'
$ uv run --group dev pytest -q tests/test_run_records.py
$ uv run --group dev ruff format --check tests/test_run_records.py
$ uv run --group dev ruff check tests/test_run_records.py
$ uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses
```
