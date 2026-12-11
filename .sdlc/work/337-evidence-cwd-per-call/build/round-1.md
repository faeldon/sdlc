Round 1 is half done. The copied-reply half (R6–R10, and its part of R11) is built and its tests pass. I stopped before R1–R5, the `cd` fix, because the committed records contradict R1 as the spec wrote it. The spec says to raise a blocking decision in that case, so I did (D1 below). Nothing is committed and the tree works.

**What the survey found.** I read every committed evidence record in history (377 of them, git reads only). In 140 of their calls the last `cd` goes into a folder inside the session's checkout, not the checkout root.
- **The `cd` call failed: the next call always ran from the root (12 of 12).** 327's three stops are this case: `cd <own>/.sdlc/work/327-… && cat …; ls checks.md spec.md` exits 1 because `spec.md` is missing.
- **The `cd` call succeeded: the move often carried.** Builders in 250, 271, 273, 274, 293, 301, 308 round 3, 319 and 321 round 2 moved into `plugins/factory` or the change folder, and their next calls (`sed -n … scripts/factory.py`, `cat spec.md plan.md`, output like `../../../tests/…`) only work from there. 326's behaviour check also carried a relative `cd`.
- **Sometimes a successful move didn't carry.** Behaviour checks in 315 land 3, 332, 333 and 335 land 1 moved into the change folder and then still read root paths.

So R1 as written ("a move inside the checkout never moves the calls after it") would accept a builder's `cd <own> && X` citation even when X actually ran in `plugins/factory`. The one rule no record contradicts is narrower: a call that exits non-zero moves nothing. That rule also explains 327.

**Built this round:**
- **R6:** `agent` reads the earlier reply's citations as a 16-character digest before a mend or reask writes over it, at the point where it already reads the stop's causes, before the session starts. The record gets a `Replaced: <digest>` line after `Task:`, which the existing reader skips. New `record_runs()` reads each run's header.
- **R7–R9:** `evidence_problems()` names a reply copied when the latest run's `Replaced:` matches the reply's own citations and no run of that session ran any of them. Each never-ran problem then reads `CITED_COPIED`. Every other problem is worded as before.
- **R10:** a `copied` mend cause, in both copies of the cause names and in the markers. `_stop()` builds it from the real judge.
- **R11 (copied half):** the evidence module's docstring has a new *A copied reply* paragraph, and the factory README and REFERENCE now name a copied reply. The in-checkout paragraph waits on D1.

**Tests added:**
- `test_a_replaced_line_changes_no_call_read` and `test_a_mending_session_records_what_it_replaced` (R6). Both failed before the code, on the missing names.
- `test_a_copied_reply_is_named_copied` (R7) and `test_a_copied_reply_keeps_every_problem` (R9). Both failed on the missing `CITED_COPIED`.
- `test_a_reply_is_copied_only_when_its_session_ran_none_of_it` (R8). It passes on today's code, which is correct: it guards that today's wording survives the change.
- `test_each_mend_cause_comes_from_its_own_stop[copied]` (R10). It returned `other` until the marker was added.
- `EVIDENCE_NAMES` in `tests/test_modules.py` now lists the new names.

The last run of the six test files passed 672 tests, and ruff check and format are clean. I didn't run the full gate; the script runs it next.

**`plan.md`** is written, and its notes hold the survey. The R4 fixture (327's record and reply) and the sort of the 41 never-ran stops wait on D1. The window's `runs/mend-causes` hold 50 never-run lines, but each stopped reply was overwritten by its mend, so sorting them means re-judging records. That is better counted against whichever rule lands. I added nothing to `notes.md`.

- DECISION: [blocking] The committed records contradict R1 (≥10 in-checkout moves carried into the next call). Which `cd` rule should R1–R4 build? Recommend: a call that exited non-zero moves nothing.
  - OPTION: a non-zero call moves nothing; every other `cd` keeps today's 305/322 rule — all 12 records with a non-zero `cd` call agree, and it fixes 327 and R4's fixture; a successful move into a subfolder still counts as away, so the 315/332/333/335 shapes can still stop
  - OPTION: R1 as written (no in-checkout move carries) — fixes the most stops; ≥10 records show it is false, so a citation of a command run in a subfolder could pass as run at the root
  - OPTION: drop R1–R5 and land only the copied-reply half — no loosening at all; 327's own `cd` stop stays
  - WHY: the spec's Design says to escalate if any record shows an in-checkout move carrying, and the non-zero rule is the only one every record agrees with

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read
$ uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py tests/test_feature_map.py tests/test_nothing_local.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
$ grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py

The `cd` fix is built as D1 decided: a failed call's move inside the checkout no longer takes the session away. 327's committed behaviour check now reads as run. It fixes only 4 of the window's 50 never-ran stops, though; most of the rest are citations of commands that ran nowhere. The full gate ran once this round and was red on one existing test in `tests/test_land.py`; I changed what that test expects and reran it green, but haven't rerun the whole gate since.

**What changed:**
- **R1–R3:** a call that exits non-zero, made at the checkout root, whose every `cd` stays at the root or goes plainly inside the checkout, now leaves the session at the root. A new `_inside()` decides "plainly inside": a path under the checkout, or a relative one with no `..`, `~`, `-`, `$`, backtick or another checkout's `.claude/worktrees/`. The same move in a call that exited 0, or had no exit, still counts as away, as before (305, 322). The moving call itself still doesn't count as run at the root (R2).
- **R4:** 327's reply and record are copied unchanged from `c8015fc5` into `tests/fixtures/evidence-327-behaviour.md` and `evidence-327-behaviour.evidence.md`.
- **R11:** the evidence module's docstring has a new paragraph, *A move inside the checkout*, and the factory README's list of rules now names "a failed call's move inside the checkout".

**Tests added:**
- `test_a_failed_call_s_move_inside_the_checkout_moves_nothing` (R1, R2): failed with "the session never ran it" before the code. It covers a worktree session and a main-checkout session, and shows the same move exiting 0 is still refused.
- `test_327_s_behaviour_check_reads_as_run` (R4): failed before the code.
- `test_a_failed_call_s_move_away_still_leaves` (R3): passes before and after, as a guard. It covers `..`, `~`, `-`, `$`, a backtick, a bare `cd` or `popd`, the main checkout from a worktree, a worktree from the main checkout, and a relative move made while already away.

**The gate's one red test.** `test_a_landing_mend_records_its_cause_beside_its_line` in `tests/test_land.py` expected the landing reask's cause to be `never-run`. In that test the landing mend is a fresh session that runs nothing and returns the same `## Evidence` it replaced, which is exactly R7's copied case. So I changed the expected cause to `copied` and added a comment naming R7. That test passes now. No existing test in `tests/test_evidence_record.py` was edited (its diff only adds lines).

**Test runs:** the last run of the six files this change touches passed 848 tests. Ruff check and format are clean, and the R11 grep finds a line in each of the three files.

**The 50 never-ran stops**, sorted from each record (the table is in `plan.md`'s notes):

| What came before the stopped reply | Stops |
|---|---|
| A failed call's move inside the checkout (what this change fixes) | 4 |
| A successful move inside the checkout (D1 leaves these alone) | 7 |
| A move outside the checkout with no reset line | 10 |
| No move at all: the cited command ran nowhere | 29 |

None of the window's five reasks looks copied from its record: each ran 7 to 12 calls of its own. That includes 327's, which ran 8, not the one call the intent describes. The replaced replies are gone, so this can't be settled for past runs; from this change on, the `Replaced:` line records it.

**`plan.md`** now lists the files and tests for R1–R4, the reading of D1 below, and the stop table. I added nothing to `notes.md`.

- DECISION: [default] Apply D1 ("a non-zero call moves nothing") only to moves inside the checkout. A failed move outside it is read as before. Going ahead with this unless told otherwise.
  - OPTION: inside the checkout only — the survey checked only these moves, and the spec says to ask before loosening how a move outside is read; a failed trip outside with no reset line can still stop a run
  - OPTION: any failed call — follows D1's words literally and likely matches the harness; no record shows a failed move outside the checkout either way
  - WHY: the spec's "ask first" boundary on moves outside the checkout, and the survey covered only moves inside

- UNTESTABLE: none

## Evidence

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 337
$ uv run --group dev pytest -q tests/test_land.py::test_a_landing_mend_records_its_cause_beside_its_line
$ uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py tests/test_land.py tests/test_nothing_local.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
