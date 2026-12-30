---
id: 737
slug: register-writes-check-the-issue-before-they-skip
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 737 — A register write is skipped only when its GitHub issue already shows it · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What I checked in the code before writing these:
- The tracker already has a direct read. `trackers/github.py`'s `issue()` returns one issue as `_holder()` shapes it: state, title, body, label names, and each comment's id, author association, body and creation time. Nothing needs adding to the tracker.
- The test suite's fake `gh` lags `issue list` under `FAKE_GH_LAG` but answers `issue view` from the live state (`tests/fake_gh.py`). That is the premise this design relies on: GitHub's listing can lag, and the direct read of one issue doesn't.
- A second clone is a second scratch repo with its own git common dir, so it has its own `sdlc-register-sends.json`, pointed at the same `FAKE_GH_STATE`.

All tests named below are in `tests/test_register_github.py`.

1. R1. An entry set to B by one clone, then to A by a second clone, then to B again by the first, ends as B on GitHub. The comment's text, the holder's mirrored labels, and an idea's or a bug's own issue title and body all match B, and `entries` reads B. The test covers each of 715's cases (text, title, priority, theme, and a kind change across the nit line). `test_an_edit_another_clone_made_between_is_written_over` fails today, because the first clone's third run sends nothing and reports an `Update`.
2. R2. When someone changes an entry's comment by hand on GitHub, or removes a label it mirrors, the next write that sets the entry to what this clone sent before puts both back. `test_a_hand_edit_on_github_is_put_back` fails today.
3. R3. Take the only nit of a theme. One clone moves it from theme T1 to T2, a second clone moves it back, and the first moves it to T2 again. The nit is still in the register, held by one member comment on one open `Nits: T2` issue. Every comment it left is marked moved, and no closed holder carries its unmarked entry. `test_two_clones_moving_a_nit_keep_it` fails today, because the entry leaves the register.
4. R4. A run stops at any write and is run again while GitHub's listing lags. The rerun sends none of the writes that landed, and now that includes the stopped write itself, unless that write opened an issue and its answer was lost (the record then has no number to read). The two lag tests are tightened to this: `test_a_lagging_listing_reruns_no_landed_write` and `test_a_stopped_return_to_an_earlier_value_reruns_once` now compare against `landed[:k]` instead of `landed[:k - 1]`. The k-th write is exempt only when it is an `issue create`. Both fail today.
5. R5. A move is stopped and run again: a nit changing theme, or an entry retagged into or out of `[nit]`. The stop comes either after the post landed and its answer was lost, or after the post landed and the mark on the old comment failed. The new holder may be numbered above or below the old one. Every case ends the same way: one member comment holds the entry, on the issue it belongs on; the old comment is marked moved; and an idea's or a bug's own issue that the entry left is closed. `test_a_stopped_move_finishes_on_one_issue`, run over (above, below) × (post's answer lost, mark fails), fails today: the rerun either posts a second copy or never marks the old comment.
6. R6. Retiring an entry held twice with the same text marks both copies. An entry held twice with different texts (left by an earlier stop) comes back as its other copy after the first retire. Retiring it again with the same reason then marks that copy, so a retire never reports success while changing nothing. `test_retiring_an_entry_held_twice_clears_it` fails today.
7. R7. A non-member's comment holding an entry's marker and text, on the issue a post goes to, never counts as the post having landed. The post is still made, and only a member's comment is ever read as an entry's copy. `test_a_strangers_copy_never_stands_for_a_post` guards this.
8. R8. An idea or a bug renamed because a teammate filed under the same id at the same moment gets its own issue's body rewritten to carry the new id's seed marker (`seed_body(<new id>, entry)`). After that, a later change to its title or kind rewrites the issue's title. `test_a_renamed_entrys_issue_follows_it` fails today.
9. R9. A rename is stopped and the same edit is run again. The stop can come after the post but before the rename began, after the comment's rename landed and its answer was lost, or when the body's rewrite fails. The rerun finishes the rename under the same new id. It is never refused as already in the register, and it never takes a second id: the fake's state holds one comment and one marker for the new id, and `renamed` names it. `test_a_stopped_rename_finishes_under_one_id`, run at each stop, fails today.
10. R10. A renamed entry whose issue someone filed, or one a change has taken, has only its comment renamed: the issue's title and body are as they were. `test_a_renamed_entry_on_a_filed_issue_keeps_its_words` guards this.
11. R11. A seed's design notes set to A, then B, then A again are posted the third time, and `notes_of()` reads A. A triage verdict set back the same way is posted again, and `verdicts()` reads it. `test_notes_and_verdicts_set_back_are_posted`, run for notes and for a verdict, fails today. The tests for 610 and 621 (`test_a_stopped_verdict_posts_once`, `test_a_stopped_verdict_is_posted_over_an_older_one`, `test_a_stopped_verdict_with_spaced_words_posts_once`, `test_stopped_notes_are_posted_over_older_ones`) pass unchanged.
12. R12. A run with nothing in dispute makes no extra call. Filing, an update, a retirement, a move, notes and a verdict, each run clean, and a rerun whose listing already shows every landed write, call `gh issue view` with the holder fields no more often than today (adopting a filed issue's own reads included). `test_a_run_with_nothing_in_dispute_reads_no_issue` counts those calls in the fake's `calls`.
13. R13. When a write needs the direct read and it fails, the write fails. Its message names the issue and why. Nothing is sent in its place, and the record's state for that write is left as it was. Once GitHub answers, a rerun finishes. `test_an_unreadable_issue_stops_the_write` (with `FAKE_GH_FAIL=view`) checks this.
14. R14. An `sdlc-register-sends.json` written by today's code (its records `{state, number, comment, url}`, with no `from` or `to` field) still reads. A run stopped under today's code finishes under the new code, with nothing migrated. `test_a_send_record_from_before_still_reads` guards this.
15. R15. Every existing test of the register on issues passes unchanged, apart from the two R4 tightens: 587, 610, 621, 715, 585's adoption, R9's rename, and close's `test_close_files_on_issues_once`. `./check.sh` is the check.
16. R16. The docs say what the code now does. `docs/REFERENCE.md`'s register paragraph says a write recorded as sent is skipped only when its issue shows it (read directly when the listing disagrees), and that a renamed entry's issue carries its new id. The module docstring no longer says one `done` is skipped for good. Only a deliberate revert could break this, so its check is the change's `checks.md` section `## The register's docs say a write is checked against its issue`. It exits 0 while `grep -q "read directly" docs/REFERENCE.md` holds and ``grep -q "one `done` is skipped" scripts/register_github.py`` doesn't.

## Design

All of it is in `scripts/register_github.py`. The tracker, `scripts/closing.py`, the callers and the config are untouched. The send record stays where it is, keyed as today. What changes is how a recorded write is believed.

**What the listing holds of every copy.** `view()` gains one more output, `copies`. For each id it lists every member's entry comment holding that id, in reading order, each as `{issue, comment, text}`. That includes the copies that `entries` passes over today with a "holds … again" problem. `entries`, `render()` and `problems` are unchanged, so no reader moves. `copies` is how a move or a retire finds an entry's own copies.

**What an issue shows.** A set of small pure functions, one per kind of write, each taking an issue as `_holder()` gives it. Each returns the fields to record (for a post, the comment id it found) when the issue shows the write, or None when it doesn't. Every one counts only comments by `TRUSTED` authors:
- A comment edit (`edit`, `retire`, `move`, `rename`): the comment with that id holds that body, after CRLF normalisation.
- A post: a member comment whose first line is the id's entry marker and whose text is the post's text. This is the entry's own copy, recognised by its text as well as its id.
- `labels:` and `unlabel:`: the mirrored labels are the wanted ones.
- `title:`: the issue's title and body are the wanted ones.
- `body:`: the issue's body is the wanted one.
- `close:`: the issue isn't open.
- `open:` and `open-nits:`: the issue is open and carries the kind's label. A theme's holder must also have its `nits:` marker for that theme, and an idea's or a bug's must have its `seed:` marker for that id.
- `adopt:`: the issue carries the kind's label.
- Notes and verdicts: the issue's newest member comment under that mark holds this text, with verdicts compared word by word as 621 does.

**`_Run.once(key, call, number=None, shows=None)`.** A write with no record is sent as today, with no read. A write recorded `done` or `sending` that has a `shows` function is checked against issue `number`:
1. The listing's copy of the issue (`self.view["issues"]`) is checked first, at no cost.
2. If the listing doesn't show the write, the issue is read once with `tracker.issue(number)`. If the issue shows it, the write is recorded `done` with the fields `shows` returned and skipped. That covers a listing that lags.
3. If the issue doesn't show it, the write is recorded `sending` and sent again.
4. If the direct read fails, `once` returns why (R13).

Each direct read is kept for the rest of the run and dropped as soon as the run writes to that issue, so an issue is read at most once between writes. A `done` record with no `shows` is skipped as today. Only `block:` stays that way, because `tracker.block()` already checks the link itself. The record's states, keys and `SETS`/`_supersede()` are unchanged. 715's forgetting still spares a direct read when one clone sets an entry back.

In practice every caller already compares the listing before it writes, so a recorded write reaches the direct read only when the record and the listing disagree. That is R12's bound.

**A move (`_update()`'s move branch).** The order becomes:
1. Find the new holder (`run.holder()`).
2. Write `move:<id>:<new>`'s record with `from` (the old comment, issue and kind) and no state. A record with no state counts as no record, so a clean run reads nothing extra.
3. Post the entry. Its `once` sees the target's own copy if a stopped run's post landed, and records its comment id.
4. Mark the old comment moved, `shows` checking the old comment's body.

A rerun whose `entries` shows the entry already on a holder that a pending `move:<id>:<that holder>` record names as `new` is the case where the new holder has the lower number. If that record's `from` comment is still one of the id's `copies`, the rerun finishes the move: it marks that comment moved from the copy's own text, then settles the old issue (a theme's) or closes it (a seed's own) as the move branch does. A move is never finished from an id alone: only from the record's comment id, or from a copy with the post's own text. Posting before marking is kept, because the other order would leave the entry nowhere if it stopped in between.

**A retire (`_retire()`).** After marking the comment `entries` names, `_retire()` marks every other copy that holds the id and the same text, each under its own key, `retire:<id>:<digest>:<comment>`. A copy with other text is left alone, since it may be a teammate's entry. It reads as the entry next time, and a second retire marks it through `once`'s check, because its comment doesn't show the retired body (R6).

**A rename (`plan()`, `_renames()`, `_Run.retitle()`).**
- `_renames()` writes `rename:<id>:<comment>`'s record with `to` (the new id) before it edits the comment, and reuses a recorded `to` instead of calling `next_entry_ids()` again. That is what keeps a rerun from taking a second id (R9).
- After the comment, it calls `run.retitle()` for an idea or a bug, which now accepts an issue body marked with either the entry's id or its `renamed_from` id. `retitle()`'s other guards are unchanged: never a change's issue, an `adopt:` one, or one filed from itself. So the body becomes `seed_body(new, entry)`, and from then on the marker matches and titles follow (R8, R10). A nit's theme summary still lists the old id until that holder's next write, since it is a summary never read back.
- `plan()` reads an id the edit files as a rename's rerun (`renaming`, keeping the id out of `plan_text()`'s `file`) in two cases. The first is when the edit's `file:` key is held and a `rename:` record for one of this edit's posts names a `to`. The second is when a copy holds the id with this edit's text and isn't the copy `entries` reads, meaning the post landed and the rename didn't begin. `write()` passes `renaming` to `_renames()` with the run's own files, and `renamed` reports both.
- With `keep_ids` (a register move), there is no `renaming`, and `_renames()` refuses as today.

**Notes and verdicts (`_post_once()`).** `_post_once()` takes the issue and a newest-comment check instead of `there()`:
1. A held record of either state is checked against the caller's listing first: `fresh()`'s holders for notes, `verdicts()` for a verdict.
2. If the listing doesn't show it, `tracker.issue(number)` is read.
3. The post is skipped only if the newest member comment of that mark is this text.

So text set back to an earlier value is posted again (R11), and a stopped post that landed is still found (610, 621). `_notes_posted()`'s match against any earlier notes, which is the fault behind 2026-12-30-48, goes.

**Docs.**
- The module docstring's `write()` paragraph and `once()`'s docstring say the rule above, and the line "a label edited by hand is put back at the next write" becomes true.
- `docs/REFERENCE.md`'s "Every write is recorded first…" paragraph says a recorded write is skipped only when its issue shows it, read directly when the listing disagrees.
- The paragraph about renamed ids says the renamed entry's own issue carries the new id.
- `docs/CONTRIBUTING.md`'s row for the module stays true as it is.

## Contracts touched

- **A write is recorded before it is sent and never made twice** (the module's docstring, REFERENCE.md, and REVIEW.md's "a rerun that posts a comment twice"). The design stays inside it. Every write is still recorded `sending` before its call. A recorded write is sent again only when the issue, read directly, doesn't show it, so nothing GitHub shows is written a second time, and R4 closes the one duplicate the lag tests allowed until now. The wording changes from "one `done` is skipped" to "skipped when the issue shows it", which is what the contract was for. One case is no better than today: opening an issue whose answer was lost while the listing lags.
- **Issue text is untrusted, and an entry is read only from a member's comment** (the module's docstring and `view()`). Every check that counts comments counts only `TRUSTED` authors (R7). A comment-body check goes by the comment id that this clone's record or the listing gives. `copies` follows `view()`'s rules and adds nothing it doesn't already read.
- **A tracker decides nothing** (AGENTS.md, *Trackers*). The tracker only answers `issue()`, which it already has. Every check is core's.
- **Ids are never handed out twice** (AGENTS.md, *Numbering*). A rename's new id is recorded before it is sent and reused by every rerun (R9).
- **An issue someone filed, or one a change has taken, keeps its own title and body** (585, the intent's Constraints). A rename's body rewrite goes through `retitle()`, whose guards don't change (R10).
- **No write before a WAIT beyond the eleven** (AGENTS.md). There is no new write. The `from` and `to` fields go in `REGISTER_SENDS`, which is written only behind the register write's existing yes. The direct read writes nothing.
- **`[review] sensitive`**: `scripts/register_github.py` is on the list, so the change gets the deep review.
- **The scripts run on Windows**: no new subprocess or file write. The CRLF normalisation in the checks keeps comparisons platform-blind.
- **Nothing about a project**: test data uses the suite's neutral entries (`Reopen drafts`, `Saving a draft loses its title`).
- No invariant needs to change.

## Alternatives rejected

- **Trust a `done` record for a few minutes** (2026-12-30-60's own suggestion, and the intent's alternative). It needs a clock, still drops an edit that another clone or a person makes inside the window, and leaves the move and the notes faults alone. The direct read costs one call only where there is a dispute.
- **Read every issue directly before every write and drop the record.** That costs one call per write on every run, against R12. The record is still needed to tell a stopped run's write from a new one, and to hold a new id before it is sent.
- **Trust the listing alone and drop the record** (the subtraction). It brings back 587's duplicates whenever GitHub's listing lags.
- **Remove `SETS` and `_supersede()`** (the subtraction of 715's fix). With the direct read they are no longer needed for correctness, and removing them would save about thirty lines. They stay because they spare a direct read on every set-back in one clone, and removing them would reword 715's records and tests for no gain in behaviour.
- **Key every comment edit by its comment id.** That would change the keys of records already on disk, so a run stopped before the upgrade couldn't be resumed (the intent's no-migration constraint). Only the extra copies a retire marks get new keys, and nothing older holds those.
- **Mark the old comment before posting in a move.** A stop between the two would leave the entry on no issue.
- **Recognise a move's old copy, or a duplicate to retire, by its id alone.** A teammate's entry can carry the same id. A copy is recognised by its text, or by the comment id this clone recorded.
- **Read `updatedAt` to tell when another clone edited something.** `_holder()` doesn't carry it, a hand edit wouldn't show differently, and comparing the content is what decides anyway.
- **Rewrite a renamed nit's theme summary at the rename.** The intent doesn't ask for it, and the summary is never read back: the holder's next write rewrites it.

## Verification

- `uv run --group dev pytest tests/test_register_github.py -q`: every test passes, the new ones from R1–R14 included. Before the change, R1–R6, R8, R9 and R11's new tests and R4's two tightened tests fail.
- `uv run --group dev pytest tests/test_register_move.py tests/test_archive.py tests/test_groom.py -q -n auto`: the other suites that write through the module pass unchanged.
- `uv run --factory accept` (or `/sdlc:ship`) runs `checks.md`'s `## The register's docs say a write is checked against its issue`, which exits 0.
- `./check.sh` exits 0: ruff, the format check, the static tests, the suite and both validates.
- The person's, optional, and not a requirement's check: on a scratch repo with `[register] backend = "issues"`, set one entry from two clones in turn, B, A, B, and check that the issue's comment reads B. Nothing here needs a paid run or the real mirror.

**Boundaries.**
- *Always:* the record is written before each send, as today; only a member's comment counts; one direct read per issue between writes, and only when a record and the listing disagree; a failed read fails the write.
- *Asks first:* nothing new. Every write stays behind the register write's existing yes.
- *Never:* touch `scripts/closing.py`, add a config key, time window or state file, rewrite an issue someone filed or one a change has taken, or hand out an id that a rerun has already recorded.

