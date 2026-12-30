I've built 737 and left it uncommitted. A write recorded as sent is now skipped only when its issue shows it landed. All the new tests failed on today's code, apart from four that only guard, and the full gate passes.

**What I built**, all in `scripts/register_github.py` unless named:

1. **The check against the issue (R1–R4, R7, R12–R14).** Each kind of write has a small check of whether an issue shows it, counting only members' comments. `once()` now checks a recorded write (`done` or `sending`) against the listing first. If the listing doesn't show it, it reads that one issue directly, at most once between the run's writes to it. If that read fails, the write fails and its record stays as it was. Every write that has an issue number passes it in. Only the "blocked by" link keeps the old skip, because the tracker checks that link itself.
2. **Stopped moves (R5).** `view()` now lists every member's copy of an id (`copies`). A move finds its new holder, records where it came `from`, posts, then marks the old comment. When a rerun finds the entry already on a pending move's new holder, it marks the comment that record names, if that comment is still a copy of the id.
3. **Retiring an entry held twice (R6).** `_retire()` also marks every other copy with the same text, each under its own key. The label-and-close step moved into a helper, `_shut()`.
4. **Renames (R8–R10).**
   - The new id is recorded before the comment is edited, and every rerun reuses it.
   - An idea's or a bug's own issue then gets the new id's body, so later titles reach it.
   - `plan()` reads a stopped rename as one to finish, so the rerun isn't refused as already in the register. The rename goes in `skipped`, so the report still says `File <old id>` with `renamed` beside it, and `sdlc.py` is untouched.
5. **Notes and verdicts (R11).** `_post_once()` skips only when the issue's newest member comment under its mark is this text. `_notes_posted()` is gone.
6. **Docs (R16).** The module docstring and the register paragraphs in `docs/REFERENCE.md` say the new rule. `checks.md` has the one check, which passes by hand.

The fake `gh` also gained `FAKE_GH_FAIL=comment-edit`, which refuses a comment edit, so a move's mark can fail without landing.

**Tests** (`tests/test_register_github.py`):
- **New:** `test_an_edit_another_clone_made_between_is_written_over` (6 cases), `test_a_hand_edit_on_github_is_put_back`, `test_two_clones_moving_a_nit_keep_it`, `test_a_stopped_move_finishes_on_one_issue` (8 cases), `test_retiring_an_entry_held_twice_clears_it` (2), `test_a_strangers_copy_never_stands_for_a_post` (2), `test_a_renamed_entrys_issue_follows_it`, `test_a_stopped_rename_finishes_under_one_id` (3), `test_a_renamed_entry_on_a_filed_issue_keeps_its_words`, `test_notes_and_verdicts_set_back_are_posted` (2), `test_a_run_with_nothing_in_dispute_reads_no_issue`, `test_an_unreadable_issue_stops_the_write`, `test_a_send_record_from_before_still_reads`.
- **Tightened (R4):** the two lag tests now compare against `landed[:k]`; the k-th write is exempt only when it opened an issue.
- **Unchanged (R11):** the four 610/621 tests.

**Proof that each test can fail.** Each break was an Edit, run by name, red on its assertion, then put back and green:
- R1: `_comment_holds` always shows → the `[text]` case is red; the entry stays A.
- R2: `_labelled` always shows → red; the priority label isn't put back.
- R3: `_holds_seed` stops checking whether the issue is closed → red: "2026-12-01-3 left the register".
- R4: `_shown` never reads the issue → both lag tests and the lagging set-back case are red with duplicate writes.
- R5:
  - `_finish_move` does nothing → the "below" cases are red with copies on `[3, 4]`.
  - `_posted` never finds a copy → the "above, answer lost" cases are red with `[4, 4]`.
- R6: other copies are never marked → the `[same]` case is red with one copy left.
- R7: `_posted` counts a stranger as a member → both cases are red; no member's comment is posted.
- R8: the rename's body rewrite is skipped → red on the issue body.
- R9:
  - `_renaming` finds nothing → every stop case is red, refused as "already in the register".
  - The recorded `to` isn't reused → red: `2026-12-01-3` is taken.
- R10: `retitle()`'s guard is turned off → red; the filer's title is rewritten.
- R11: `_post_once` treats every recorded post as shown → red for notes ("Second.") and for a verdict.
- R12: `once()` checks even an unrecorded write → red on the read count. Turning off the listing check alone left it green. These flows never reach a recorded write the listing shows, because callers compare the listing before they write.
- R13: a failed read is taken as "not shown" → red; exit 0 and the write is sent.
- R14: `resumed` requires a `done` record → red; refused as "already in the register".
- R15 is proved by the full gate, R16 by the `checks.md` check.

While proving them I made the R3 and R5 tests assert plainly where they had raised a KeyError or an unpack error.

**Runs:**
- `uv run --group dev pytest -q tests/test_register_github.py` (one core): 125 passed.
- With `tests/test_register_move.py tests/test_groom.py tests/test_fake_gh.py tests/test_modules.py`: 420 passed.
- `factory.py check 737`: green. The rerun printed "this code already passed an earlier check (2026-12-30T16:00:11Z) … nothing ran", exit 0.

**Docs lists:** `git grep` for `_notes_posted`, `there()`, ``one `done` ``, `FAKE_GH_FAIL=` and the old skip wording over `README.md`, `docs/`, `AGENTS.md`, `plugins/` and the scripts found nothing stale. `docs/CONTRIBUTING.md`'s row for the module is still true.

**Left in `notes.md`:**
- The tracker's `issue()` docstring still names only its 585 use. The spec keeps the tracker untouched.
- `_newest()` orders comments by id, while `view()` orders them by creation time. The 621 notes test seeds an "older" comment dated after the fake's clock, and R11 requires that test to pass unchanged. GitHub's ids rise as comments are made, so the two orders agree there.

No review skip: `scripts/register_github.py` is a sensitive path.

- DECISION: [default: spec] Should a copy with the same text, on an idea's or a bug's own issue other than the retired one's, have that issue unlabelled and closed too? Going ahead with yes.
  - OPTION: close it as the retired entry's own is — no open seed issue is left holding only a retired comment; it is one more write the spec doesn't name
  - OPTION: mark the comment alone — the narrowest reading of R6; the issue stays open with a seed label and nothing in it
  - WHY: R6 clears the entry, and an open seed issue with nothing in it is what a stop leaves behind
- DECISION: [default: spec] Should a rename's rerun need this edit's `file:` key on record in both of `plan()`'s cases, not only the first? Going ahead with yes.
  - OPTION: need it in both — no fresh filing of an id ever turns into a rename; a stop always records that key before any write, so no rerun is missed
  - OPTION: need it only in the first, as the spec words it — any copy holding this text renames, even on a filing never sent before
  - WHY: only a stopped run's own filing should be renamed, and the key is always recorded before the post

## Evidence

- Before the code, the new tests on today's code: 14 failed and 3 passed in the first set, then 4 "below" move cases, the same-text retire case, 4 rename tests and both R11 cases failed. Four tests only guard and passed: `test_a_strangers_copy_never_stands_for_a_post[sending]`, `test_a_send_record_from_before_still_reads`, `test_a_run_with_nothing_in_dispute_reads_no_issue` (once its id clash was fixed) and `test_a_renamed_entry_on_a_filed_issue_keeps_its_words`.
- After the code:
  - `uv run --group dev pytest -q tests/test_register_github.py -n 1`: 125 passed.
  - With the four other suites: 420 passed.
  - `uv run --group dev ruff check …` and `ruff format --check scripts/register_github.py tests/`: clean; 227 files already formatted.
- The check by hand, `sh -ec` running both of `checks.md`'s greps: CHECK-OK.
- `factory.py check 737`: its output ended "✔ Validation passed". The rerun said the code had already passed and ran nothing, exit 0.
