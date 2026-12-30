---
id: 739
slug: a-held-entry-whose-id-is-taken-lands-once
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 739 — An entry a change holds is filed once, under a free id, however the change lands · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What I checked in the code first, and take as given:

- Close plans the register from four places. Three are in `scripts/closing.py`: the check before the merge, which runs both under `--check` and in the real run (`_close_refusals()`, at `trunk`); the `Close` commit, which plans on `HEAD` (`_close_commit()`); and the plan for the working copy beside it (`_register_beside()`). All three go through `_branch_register_plan()`, which has no rename, so a held id that clashes is refused by `register_file._refusals()`. The fourth is in `scripts/land_change.py`, where `_pr_register()` renames, called from `_landing_refusals()`, `_pr_commit()` and `_step_register()`.
- `_pr_register()` picks each new id with `next_entry_ids()`. That function reads GitHub's markers, every checkout's register and git history, but not `sdlc-register-sends.json`. Once the first run has posted under the new id, a rerun sees that id as taken and picks the next one. That is the second copy the intent describes.
- `register_file.plan_text()` already reads a held entry as `skipped` in a landing when the register holds it word for word under the same id. So a rerun that plans the same new id files nothing again. Only the id needs remembering.
- `_finish_direct()` adds `("register", _step_register)` when the register is on issues. `_check_direct()` writes its own list of names without it. `_check_pr()` already builds its finish list from `_finish_steps(c)`.
- `_pr_commit()` writes `Filed <old> as <new>` into the `Close` commit's message. With the register on issues, the PR and direct landings make that commit before the entries are written, so the id it names can still change.
- No nits were offered with the prompt, and the intent names none.

All test files named below are in `tests/`.

1. R1. With the register on GitHub issues and `[git] land = "local"`, close a change whose held entry `X` the register already holds with other text. Close exits 0. The held entry is filed under its day's next free id `Y`, and what the change's other held entries say of `X` now says `Y`. The report's `renumbered` is `{X: Y}`. `test_a_local_close_files_a_taken_id_under_the_next` (`test_register_github.py`) fails today, because close refuses with `give the held entry a new id`.
2. R2. With the file register and a local close, a teammate's pushed entry takes `X`. The `Close` commit's register holds the held entry as `Y`, the working copy beside it gets the same `Y`, and `renumbered` is `{X: Y}`. `test_a_local_close_on_the_file_register_renames_a_taken_id` (`test_register_lands.py`) fails today. The docstring of `test_a_held_id_the_base_gives_away_is_filed_under_the_next` stops saying a local close refuses. Its assertion that `register_plan()` alone refuses stays, because the backend's plan still refuses a clash and the rename sits above it.
3. R3. With the register on issues, for each way of landing (`local`, `pr`, `direct`): a close stopped after each single GitHub write in turn and run again leaves the held entry on GitHub once, as one member comment under one id. That id is the one the clean run gave, and the finishing run's `renumbered` names it. `test_a_renamed_entry_is_filed_once_after_any_stop` (`test_register_github.py`) covers it, extending `_a_close()` with `direct` and comparing each stop with the clean run as `test_close_files_on_issues_once` does. It fails today for `pr` and `direct` (two ids) and for `local` (refused).
4. R4. The id given to a held entry is recorded in `sdlc-register-sends.json` as `given:<change>:<old id>` holding `{to: <new id>}`. It is written only by the step that writes the register: a local close's `Close` step on issues, or `_step_register()`. It is written before that step's first GitHub write. `--check`, a proposal, the check before the merge, and a run refused before its writes record nothing. `test_only_the_writing_step_records_a_given_id` (`test_register_github.py`) checks four things. A local `--check` and a `pr` proposal leave no `given:` key. A local close whose first GitHub write fails (`FAKE_GH_FAIL_AFTER`) leaves the key. A run whose GitHub reads fail leaves none.
5. R5. A rerun applies every `given:` record for the change before it plans. The held entry is planned under the recorded id even when the old id has been freed since. With the register on issues, a rerun with no record (another clone) finds an open member's entry whose text is the held entry's text as the rename would write it under that entry's id. It takes that id and files nothing again. `test_another_clone_finishes_a_renamed_entry_once` (`test_register_github.py`) stops a `pr` finish after the post, empties `sdlc-register-sends.json`, and runs again. It expects one comment and `renumbered` unchanged. Today a second id is filed.
6. R6. A recorded id that the register now holds with other text, which this clone's run didn't post, is refused, naming the held id, the recorded id and the issue that holds it. Nothing is written, and no third id is given. A rename that `register_github.write()` makes itself, when two clones post at the same moment, is never refused this way: that rename belongs to the backend. `test_a_given_id_taken_since_is_refused` (`test_register_github.py`) seeds the record and a foreign entry at `Y`, and checks the refusal and that the fake's `writes` didn't move.
7. R7. `register_github.ids_used()` counts each `to` id a `given:` record holds for that day, so `next-entry`, and any later rename in this clone, never gives that id again. `test_an_id_a_close_gave_is_never_given_again` (`test_register_github.py`) fails today.
8. R8. A held entry whose id nobody took, with no `given:` record, is planned once, as now. `next_entry_ids()` isn't called and GitHub isn't read again. `test_pr_register_plans_once_with_no_clash` (`test_register_lands.py`) runs for each of the four callers and asserts both. Today it covers `_pr_register()` alone, and asserts the plan count only.
9. R9. Close's report names each held entry filed under another id as `{old: new}`, whichever rename gave the new id. It may be close's own rename, the backend's same-moment rename (`plan["renamed"]`), or both, which are composed: `X→Y` then `Y→W` reports `X→W`. This holds in all three ways. `test_close_reports_a_same_moment_rename` (`test_register_github.py`) hides the teammate's comment from the first fresh read, as `test_a_teammates_id_at_the_same_moment_renames_mine` does. It runs once with a clash before the post and once without. It fails today, because `_step_register()` drops `plan["renamed"]`.
10. R10. A report that names `renumbered` before the run that writes the entries also carries `renumbered_note`, a fixed sentence: the new id is given when the change lands, and can still change if someone files another entry under it first. This covers a local close's `--check` and the check before its merge, and a `pr` or `direct` `--check` or proposal. The report of the run that wrote the entries has no note. `--check` changes nothing on GitHub: the fake's `writes` stays the same and `sdlc-register-sends.json` doesn't change. `test_a_check_shows_a_new_id_as_one_that_can_change` (`test_register_github.py`) covers it.
11. R11. A `Close` commit says `Filed <old> as <new>` only when the commit is made after the id is final. That is a local close with either backend, and a `pr` or `direct` landing with the file register. A `pr` or `direct` `Close` commit with the register on issues never says it. `test_a_close_commit_names_a_new_id_only_when_it_is_final` (`test_register_github.py` and `test_register_lands.py`, one case each) fails today, for the local close and for `pr` on issues.
12. R12. A direct landing's `--check` lists exactly the steps its finish runs, from one list (`_direct_steps(c)`), with `register` among them only when the register is on issues. Then come the deploy and cleanup the yes named, as now. `test_a_direct_check_lists_the_steps_its_finish_runs` (`test_direct_landing.py`), for each backend, compares `--check`'s `skipped` names with the steps `_run_close_steps()` is given in the finish. It fails today on issues.
13. R13. The skill tells the person. `skills/close/SKILL.md` Step 2 names each `renumbered` entry, old and new, with `renumbered_note`, before the local question, and Step 4 names each entry the run filed under another id. `skills/close/pull-request.md` Step 4 says the same for a finished change, not only a waiting one. `docs/REFERENCE.md`'s *Its limits* bullet on register ids, and its register paragraph, say a held entry whose id was taken is filed under the next free id however the change lands, and that a rerun keeps that id. Only a deliberate revert could break these lines, so their check is the change's `checks.md` section `## Close names a held entry filed under another id`. It exits 0 while `grep -q renumbered skills/close/SKILL.md`, `grep -q "however the change lands" docs/REFERENCE.md` and `grep -q "finished" skills/close/pull-request.md` all hold.
14. R14. Every existing test of close's register passes unchanged: `test_close_files_on_issues_once` (both ways), `test_two_clashes_take_two_ids`, 672's tests in `test_register_lands.py`, and `test_adoption.py`'s run from `new` to `close`. A register GitHub can't read still refuses before the merge, writing nothing (R4's last case). The check is `./check.sh`.

Nits taken in: none.

## Design

**One plan with the rename, for all three ways (`closing._branch_register_plan()`).** The rename moves out of `land_change._pr_register()` into `_branch_register_plan()`, which every close path already reaches. `_pr_register()` shrinks to reading its kept texts and calling it, or goes, with its 672 test following the function. The signature stays the same apart from one keyword, `given`. The renames ride in the plan dict as `renumbered` (`{old: final}`) and `fresh` (the part this run gave that no record held). That way `test_register_lands.py`'s stand-ins for it keep their shape. In order:

1. `given` is the change's `given:` records (`register_github.given(main, branch)`, a read of the local JSON) when the register is on issues. Otherwise it is empty, or what the caller passes. Each held id it names is rewritten in one pass, the held id and every mention in the change's other chunks, with the regex `_pr_register()` uses today. With `given` empty this step does nothing, so R8's single plan stands.
2. Plan once (`register_plan()`). With no `clash`, return it.
3. For each id in `clash`:
   - If the id is a recorded one (a value of `given`), refuse as R6 says.
   - Otherwise, with the register on issues, look in the plan's `before` for an open entry, other than the change's own held ids, whose chunk equals this held chunk rewritten under that entry's id. If there is one, take its id. That entry was filed by a run on another clone (R5).
   - Otherwise take the day's next free id. That is `next_entry_ids()` called with a count, as now, skipping every id `given` and this pass have already given.
4. Rewrite again and plan once more. The second plan finds the taken-by-text entry `skipped`, as `plan_text()` reads a landing's rerun.

**The record (`register_github.given()`, `register_github.give()`).** These are two small functions in `register_github.py` beside `adopting()`. They keep `given:<change>:<old id>` → `{"state": "done", "to": <new id>}` in `REGISTER_SENDS`, through `_record()`. The `given` kind isn't in `SETS`, so nothing forgets it. `ids_used()` adds each record's `to` for the day (R7). They aren't part of the four-call backend contract. Close calls them only where it already branches on `register is sdlc.register_github`, so neither the file backend nor `test_register_lands.py`'s `_Kept` stand-in needs anything new. The writing steps call `give(main, branch, plan["fresh"])` right before `register.write()`. Those steps are `_close_commit()`'s issues branch, under `_main_lock()`, and `_step_register()`, under the lock `_run_close_steps()` holds. No other caller writes a record (R4).

**The file register.** The local close gets the rename from the same function (R2). It needs no record, because the `Close` commit is the write: a rerun finds the folder untracked and stops (`_close_commit()`'s first check). `_register_beside()` passes the `HEAD` plan's `renumbered` as `given` and asks for no fresh renames. So the working copy gets the same ids, or, if they clash there, is left as it was, as `register_left` already handles.

**The report.** Each caller copies `plan["renumbered"]` to `c.report["renumbered"]` (or to `left` in `_close_commit()`). After `register.write()`, it composes in `plan["renamed"]`, the backend's same-moment rename: an old id whose new id was renamed again reports the last one, and an entry renamed only by the backend reports `{held: new}` (R9). Callers that report before the writing step also set `renumbered_note`: `_close_refusals()`, `_landing_refusals()` and the PR path's `--check`. The writing step clears the note (R10).

**The `Close` message.** `_pr_commit()` adds its `Filed … as …` lines only when the backend's `files(plan)` is non-empty, which means a file register. `_close_commit()` takes the final `renumbered` and adds the same lines under `said` (R11). `_close_message()` keeps one shape.

**The direct landing's steps.** `_direct_steps(c)`, written like `_finish_steps()`, returns the list `_finish_direct()` builds today. `_check_direct()` takes its names from it, as `_check_pr()` does from `_finish_steps()` (R12).

**With 737.** 737 changes `register_github.py` near this code. It records `rename:<id>:<comment>` with a `to`, and has `plan()` read a stopped rename's rerun as `renaming`, not as a clash. This design keeps the line between the two renames: close gives an id only to a held id that clashes before any post, and never to one its record says it gave (R6). The backend renames only what it posted itself. If 737 lands first, a stopped same-moment rename finishes there and close reports it through `plan["renamed"]`. If this change lands first, the same stop is refused by R6 rather than filed a third time, until 737 lands. The two changes touch different functions in the module. The second to land rebases its docstring paragraph.

## Contracts touched

- **A rerun after any stop writes nothing twice** (closing.py's and register_github.py's docstrings, REVIEW.md's "a rerun that posts a comment twice"). The design restores it for a renamed entry. The new id is recorded before the first write and applied before every later plan, and `plan_text()`'s landing rule then reads the posted entry as `skipped` (R3, R5).
- **Ids are handed out once** (AGENTS.md, *Numbering*; `next_entry_ids()`'s docstring). A given id is counted by `ids_used()` from the moment it is recorded (R7). A recorded id is never replaced (R6). Ids shown in `--check` or a proposal are never recorded, so nothing holds an id for a change that hasn't landed (R4, the intent's constraint).
- **The register is read and written only through its backend** (AGENTS.md, *The register*). The record lives in the backend's own state file and is reached only through the backend's functions. Close never opens `REGISTER_SENDS` itself.
- **Writes before a WAIT: the eleven, and the state writes** (AGENTS.md, *Updates*). There is no new write before a WAIT. The `given:` record is written only by a step behind close's yes, in a file that yes already covers.
- **Close's order and its `Close` commit** (AGENTS.md, *Closing*). The local close's register writes still come after the merge and before the `Close` commit, under `_main_lock()`. The commit's first parent is still the change's commit. A register GitHub can't read still refuses in `_close_refusals()` before the merge (R14).
- **`[review] sensitive`**: `scripts/closing.py`, `scripts/land_change.py` and `scripts/register_github.py` are all listed, so this change gets the deep review.
- **Skills** (`tests/test_skills.py`): the edits to `skills/close/` add no command, so no `allowed-tools` rule changes. The WAIT stays one heading.
- **Windows**: there is no new subprocess or text write. The record goes through `_save()`, as now.
- No invariant needs to change.

## Alternatives rejected

- **Find the entry again by its text alone, with no record.** It works from another clone, but not once someone edits or retires the entry between the stop and the rerun, and then it silently files a second copy. The record keeps the rerun's id whatever happened to the text. The text match stays only as the fallback for a clone with no record.
- **The record alone, with no text fallback.** A pull request or a direct landing can be finished from another clone (`sdlc.py checkout`), and there the rerun would file a second copy with nothing to show for it. The fallback costs no read: it searches the plan's own `before`.
- **Keep the record in close's `PROPOSALS`.** A local close has no proposal record, and `PROPOSALS` is close's, not the register's. Keeping it beside the register's other send records also lets `ids_used()` count it.
- **Record the id when it is first shown (in `--check` or the proposal).** That would hold an id for a change that may never land, against the intent's constraint. Recording only in the writing step means every id shown before that is only a preview (R10).
- **Replace a recorded id that has been taken since, when this clone never posted it.** This is the one case R6 refuses that could be fixed automatically. It needs a stop between the record and the first post, plus another clone filing that exact id on the held entry's day in between, and telling it apart needs the backend's post records. It is left as a refusal naming both entries rather than a third way to give an id.
- **Subtraction: drop the rename and refuse a clash in all three ways.** It would remove `_pr_register()`'s rename and the second fault with it. But it breaks 558 R11's promise for pull requests, where two proposals routinely hold the same id, and keeps the hand edit the intent wants gone.
- **Subtraction: drop the second list in `_check_direct()` by having `--check` run the finish dry.** The steps write as they go, so a dry run would need a mode in each one. One shared list, as `_check_pr()` already uses, is enough.
- **Leave the `Filed … as …` line in a PR or direct `Close` on issues.** It names an id chosen when the change was proposed, which the finish can change. That is the id the person is told and the entry doesn't have, which O2 rules out.

## Verification

- `uv run --group dev pytest tests/test_register_github.py tests/test_register_lands.py tests/test_pull_request.py tests/test_direct_landing.py -q -n auto --dist worksteal`: all pass, R1–R12's new tests included. Before the change, R1–R7, R9, R11 and R12's tests fail.
- `uv run --group dev pytest tests/test_adoption.py tests/test_archive.py -q -n auto`: they pass unchanged.
- `uv run --factory accept` (or `/sdlc:ship`) runs `checks.md`'s `## Close names a held entry filed under another id`, which exits 0.
- `./check.sh` exits 0: ruff, the format check, the static tests, the suite, and both validates.
- The person's, optional, and not a requirement's check: on a scratch repo with `[register] backend = "issues"`, use a second clone to file an entry under the id a shipped change holds. Close with `land = "local"`, then repeat with `"pr"`, interrupting the finish after the post. Each case should leave one comment, and close should name the new id. `sdlc.py run-cases` for the close skill is the person's, and paid.

**Boundaries.**
- *Always:* record a given id before the first register write. Apply the change's records before every plan. Rename only a clash seen before any post. Name every rename in the report.
- *Asks first:* nothing new. Every write stays behind close's existing yes.
- *Never:* record an id in `--check` or a proposal, replace a recorded id, give an id for a same-moment rename (that is the backend's, 737), read GitHub again when no held id clashes, or change a config key.

