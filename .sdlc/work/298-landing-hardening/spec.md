---
id: 298
slug: landing-hardening
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 298 — The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-04-7, 2026-12-05-3, 2026-12-07-17, 2026-11-20-44, 2026-11-21-26

1. R1. A `- RECOVER:` line in `decision.md` wrapped in one pair of backticks, in either shape `WRAPPED_RE` takes (`` `- RECOVER: a: b` `` or ``- `RECOVER: a: b` ``), reads as the same item as the bare line. `read_recover()` returns the same (subject, way back) for both. `land-check` doesn't exclude a change whose only recovery for its irreversible path is wrapped. The commit's `How to recover:` paragraph holds the item without the wrapping backticks. Test: `test_a_recover_line_in_backticks_counts_as_written` (`tests/test_land.py`) fails on today's code, which excludes the change with "proposes no How to recover".
2. R2. A wrapped `- RECOVER:` line ends the item above it, as a bare one does. A wrapped line that still doesn't read (no way back on it or under it) is in `recover_unread()` as it was written, backticks included, so the refusal quotes what the approver wrote. Test: `test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written` (`tests/test_land.py`).
3. R3. `land-fix --ask` vouches `build/land-<k>.untracked` in the records ledger (`factory._vouch()`) before writing it. A list that can't be vouched is never written. `land-fix --commit` reads a list the ledger doesn't vouch for as no list, so every untracked file outside the folder is a stray and is refused, naming it. `build/land-*.untracked` is in `RECORD_GLOBS`. Test: `test_a_fix_reads_an_untracked_list_it_didnt_write_as_none` (`tests/test_land.py`). It edits the list after `--ask` (drops `stray.txt`) and asserts `--commit` refuses `stray.txt` and `new.txt` and amends nothing. It also asserts the glob is in `factory.RECORD_GLOBS`.
4. R4. `_note_unrecorded()` vouches each version of `runs/unrecorded` before writing it. When the vouch fails, it still writes the note, unvouched. `unrecorded()` reads a note that is present and unvouched as a stop for every reply that owes evidence: "runs/unrecorded isn't a record the script wrote: remove it, then rerun". So a note with a line deleted is never read as "no failed write". `runs/unrecorded` is in `RECORD_GLOBS`. Test: `test_an_unrecorded_note_with_a_line_deleted_is_a_stop` (`tests/test_evidence_record.py`). Run 1 records, run 2's write fails, and the test deletes the run-2 line by hand. `evidence_problems()` must still be one problem, and today's code judges the reply on run 1's record.
5. R5. A vouched `runs/unrecorded` reads as it does today: a reply with no line is judged on its record, and one with a line is the stop that line says. A note the script wrote and then rewrote (a run written drops its reply's line) stays vouched. Test: the existing `tests/test_evidence_record.py` cases near line 380 pass unchanged, plus `test_a_note_the_script_rewrote_is_still_read`.
6. R6. `runs/unrecorded` is in `WATCHED`. A builder or resolver session that changes it in any way (a line deleted, the file removed, an older version put back) is `session_edits()`'s stop, with its `runs/unrecorded.<session>.before` copy to restore from. Test: `test_a_builder_that_deletes_an_unrecorded_line_is_stopped` (`tests/test_factory_edits.py`), which fails while `WATCHED` leaves the note out.
7. R7. `_ship_args()` gets its untracked list from `_untracked_outside()` and has no inline copy of it. `_untracked_outside()` names the change's folder by its resolved path (as `_ship_args()` did), so a worktree reached through a symlinked path still leaves the folder's files out. Test: `test_ship_args_and_the_fix_share_one_untracked_list` (`tests/test_land.py`). It asserts `_ship_args`'s source calls `_untracked_outside` and builds no `"??"` comprehension of its own, and that `_untracked_outside()` leaves out a folder file when `folder` is given through a symlink to `root` (not marked `portable`).
8. R8. In a train, `resolve --continue`'s conflict-marker refusal says to remove the markers, then `factory.py resolve <n> --continue`, or eject `<n>` from the train, as its sibling refusals do. It never names `sdlc.py resolve`. Outside a train its words are unchanged. Test: `tests/test_train.py`'s train-refusal test (line 1660 today) asserts `factory.py resolve 002 --continue` and `eject 002` are in the plain line and `sdlc.py resolve` is not.
9. R9. `recover_subjects()` returns None once a subject's brace lists would name more than `RECOVER_PATHS_MAX` (256) paths, before expanding past that, so the refusal quotes the subject (`covering_none()`). Test: `test_a_recover_subject_with_too_many_brace_paths_is_none` (`tests/test_land.py`). Eight `{a,b}` groups give 256 paths and are read. Nine are None, and so are twenty, which without the cap builds a million-path list. Marked `portable`.
10. R10. The `rm -- …` a sed-backup refusal suggests quotes each path with `shlex.join()`. Test: `test_a_sed_backup_refusal_quotes_each_path` (`tests/test_train.py`, unit-level on the plain line's builder, or a backup named with a space). It asserts `rm -- 'README md.bak'`. The existing `rm -- README.md{suffix}` assertion still holds, since `shlex.join` leaves those names bare.
11. R11. `_conflict_stages()` keeps each side's mode from `git ls-files -u`: each entry is `[ours, theirs, ours_mode, theirs_mode]` (`-` for a missing side). `_replay()` writes nothing and returns False when any kept path has mode `120000` on either side, or is a symlink in the worktree as it would write it, or its entry carries no modes (a train state written before this change). `_write_resolution()`'s record lines are unchanged. Tests: `test_conflict_stages_keep_each_sides_mode` and `test_a_replay_never_writes_through_a_symlink` (`tests/test_train.py`, not `portable`). The second fails on today's code: the file outside the worktree that the symlink points to is changed.
12. R12. `resolve --continue` reads `git status` (`_status_entries()`) once, before anything is staged. `staged_gone`, `_stray()` and `_sed_backups()` all take that one listing. A failed read refuses as `_stray()`'s None does today. Test: `test_resolve_continue_reads_status_once` (`tests/test_train.py`) wraps `factory.landing._status_entries` with a counter and asserts one call on a refusal path that reaches the sed-backup check, and one on a resolution that goes on.
13. R13. The read-only check's refusal of a `GREP_REFUSED_LONG` option or a `---…` word says what grep (as ugrep) would do, as "`<word>` makes grep (ugrep) run a program, write a file or read options from one". It never starts "makes ugrep". Test: `test_read_only_command` gains an assertion on that refusal's words for `--config` (`tests/test_train.py`, `portable`).
14. R14. Every other behaviour of the landing is unchanged: `./check.sh` passes, including every existing test in `tests/test_land.py`, `tests/test_train.py`, `tests/test_evidence_record.py`, `tests/test_factory_edits.py`, `tests/test_modules.py` and `tests/test_records_ledger.py`, but for the one assertion R8 rewrites.

## Design

**The wrapped recovery line (R1, R2).** `read_recover()` in `plugins/factory/scripts/landing.py` reads each line through `factory.unwrapped()` (factory.py:2648) before `RECOVER_START` and `factory.RECOVER_RE` match it. That is the reading `approver_weighing()` already gives an `- ESCALATED:` line. The look-ahead that ends an item (`RECOVER_START.match(nxt)`) unwraps `nxt` the same way. Continuation lines are left raw: `WRAPPED_RE` only takes a line starting `- `, and a step under an item isn't one. `unread` keeps `line.strip()` of the line as written, not the unwrapped text, so `land-check`'s refusal (landing.py:761) quotes the approver's own words. `RECOVER_RE` and `RECOVER_START` don't change. No core file reads `- RECOVER:` (`scripts/` holds no match), so the entry's "its `factory_records.py` copy too" has nothing to copy, and `factory_records.unwrapped()` stays as it is.

**The fix's untracked list (R3).** In `cmd_land_fix()`'s `--ask` branch, the list's text is built first. Then `factory._vouch(root, folder, listed, text)`, then the write, as `_write_resolution()` does. On OSError, `--ask` writes no list and goes on, which `--commit` already reads as "every untracked file outside is a stray": fail-closed, no new refusal. In `--commit`, `listed` is read only when `factory.vouched(root, folder, before)`, else None. `build/land-*.untracked` joins `RECORD_GLOBS` (factory.py:3956), so `forged_records()` names an unvouched one if `land` ever runs over it. The list is written once and never rewritten, so a single vouched version is all the ledger ever holds.

**The unrecorded note (R4–R6).** `evidence._note_unrecorded()` builds the note's new text and tries `factory._vouch()`. It writes the note either way, since an unvouched note is a stop and silence is not. `evidence.unrecorded()` takes `root` (its one caller, `evidence_problems()`, has it). When the note is present and `factory.vouched()` is False, it returns the "isn't a record the script wrote" reason for any reply. Otherwise it reads the note as today. `runs/unrecorded` joins `RECORD_GLOBS`.

Vouching alone doesn't close the gap the intent names. Deleting the newest line usually puts back the note's previous text, which the ledger vouched. So `runs/unrecorded` also joins `WATCHED` (factory.py:4048). The script writes the note only between sessions (`_record_evidence()` runs after `agent` has compared the watched files), so only an agent's change trips `session_edits()`. Only builder and resolver sessions can edit, and those are the ones `WATCHED` covers. An eject's `reset --keep` back to an older committed note reads fine under R4, because any vouched version reads. It isn't a session, so R6 doesn't see it.

**One untracked list (R7).** `_ship_args()` calls `_untracked_outside(entries, folder, root)`. `_untracked_outside()` takes `folder.resolve().relative_to(root.resolve())`, `_ship_args()`'s form, for its `own` prefix. That is the same answer for `land-fix` whenever both paths are already real.

**The train's way on (R8).** In `cmd_resolve()`'s marker refusal (landing.py:3633), the plain line is chosen by `named`. In a train: "…remove them in its worktree, then factory.py resolve {num} --continue, or eject {num} from the train", the siblings' wording. Outside a train: today's words.

**The five nits.**
- **Brace cap (R9).** `RECOVER_PATHS_MAX = 256` beside `recover_subjects()`. The expansion loop returns None as soon as `len(out) + len(todo)` passes it, counted across the subject's pieces.
- **Quoted paths (R10).** `rm -- {shlex.join(backups)}` (`shlex` is already imported).
- **No write through a symlink (R11).** `_conflict_stages()` keeps `parts[0]` (the mode) per side. `_replay()` compares `kept[path][:2]` with the record's ids and checks `len(kept[path]) == 4`, both modes `!= "120000"` and `not (root / path).is_symlink()` for every path before writing any. It stays all or nothing. `_write_resolution()` unpacks `ids[:2]`. The train state is JSON, so the longer lists need no migration, and a two-element list from an older state just never replays.
- **One status read (R12).** `entries = _status_entries(root)` once, next to `_replayed()`/`_staged()`. None refuses with the existing "git status failed" words. `staged_gone`, `_stray(root, records, entries)` and `_sed_backups(stray, files, entries)` take it. Nothing is staged between those reads today (`REVIEW.md`'s "git state read after the step that changed it"), so one read sees exactly what three did.
- **Grep wording (R13).** The one f-string at landing.py:1188.

**Docs.** Each sentence this diff makes false is updated in the same change:
- `evidence.py`'s module docstring on `runs/unrecorded`.
- The `RECORDS_LEDGER` comment's "gate, build or accept record" (now naming the two lists).
- `WATCHED`'s comment.
- The factory README's folder table: the `runs/edited.md` row ("EDITED: decisions.md or spec.md"), and rows for `build/land-<n>.untracked` and `runs/unrecorded`, each "read only while the records ledger vouches for it".
- AGENTS.md's factory paragraph, where "`runs/edited.md`, which `agent` writes when a builder or resolver session changed `decisions.md` or `spec.md`" gains `runs/unrecorded`.

**Boundaries.**
- Always: vouch before writing, fail closed on an unvouched list or note, and keep every refusal's raw `why` as it is but for the words R8 and R13 change.
- Asks first: nothing new. No WAIT, question or skill changes.
- Never:
  - change `RECOVER_RE`, `WRAPPED_RE` or `factory_records.py`;
  - touch `sdlc.py`'s own `resolve`;
  - refuse a symlinked conflicted path to the resolver (only the replay skips it);
  - add a ledger file, a state file or a command.

## Contracts touched

- **Records are verdicts only while the ledger vouches for them** (AGENTS.md, the factory). Two more records join, each vouched by its one writer before the write, through the same `_vouch()`/`vouched()`. The ledger's format and its "never rewritten" rule don't change.
- **Only the builder and the resolver edit; no agent edits what is the person's or the script's alone** (`WATCHED`, `session_edits()`). The design extends the watched set by one script-owned file and changes no role's tools.
- **Core reads the factory's files only through `factory_records.py`, its copies pinned** (`tests/test_modules.py`). Nothing core reads changes. `unwrapped`'s pinned copy stays byte-identical, and `RECORD_GLOBS` has no core copy.
- **`landing.py` is `[review] sensitive`** (`.sdlc/config.toml`). The change takes the deep review it calls for. It is no reason for a tier change, and none is asked.
- **The scripts run on Windows** (`tests/test_windows.py`). Every new write passes `newline="\n"`. No new subprocess call is made (R11 reads the mode from the `ls-files` call already there). The symlink tests aren't marked `portable`. R9's and R13's are.
- **`[review]` lists read from the base branch, and risk never changes a tier.** Untouched.
- No policy invariant needs to change.

## Alternatives rejected

- **Widen `RECOVER_RE` to allow backticks.** That would be a second reading of wrapping beside `unwrapped()`, which would drift from the `- ESCALATED:` rule and its pinned copy. One unwrap before the existing match keeps one rule.
- **Copy the RECOVER reading into `factory_records.py`.** No core file reads `decision.md`'s `- RECOVER:` lines, and a copy nobody calls is only another pin.
- **Read `runs/unrecorded` only as the ledger's latest version.** This catches a rolled-back note, but an eject's `reset --keep` can put back an older committed note, and every reply would then stop with no agent at fault. `WATCHED` catches an agent's rollback without that false stop.
- **Keep the unrecorded note in the git common dir.** That adds a state file outside the tree for the board and `status` to learn. Its failure case (the ledger's lock held) is the same one that makes the evidence record unwritable, so it gains nothing over a fail-closed note.
- **Read an unvouched `runs/unrecorded` as no note** (the intent's "read as none"). For this note that is fail-open, the very gap. It is read as a stop instead (see the questions).
- **Cap brace groups instead of paths.** Ten one-way groups are harmless and three ten-way groups are not. The path count is what grows.
- **A separate train-state key for symlinked paths.** It splits one path's facts over two keys. Two more elements in the entry keep `_replay()`'s single comparison.
- **Refuse a symlinked conflicted path everywhere.** The intent asks only that the replay never writes through one. A resolver's edit of such a path is the fence's business already.

## Verification

- `./check.sh`: ruff check and format clean, pytest all green, `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py tests/test_modules.py tests/test_records_ledger.py`: all pass, including the new tests named in R1–R13.
- `uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py`: R9's and R13's tests run and pass (CI's Windows job runs these).
- The person's, after landing (no paid run is needed for any requirement): on the next train whose approver wraps a `- RECOVER:` line, `land-check` lists the change instead of excluding it, and its `How to recover:` lines show no wrapping backticks.

Questions resolved:
- Does `factory_records.py` need its own wrapped RECOVER reading, as the bug entry asks? No. No file under `scripts/` reads `- RECOVER:`. Only `landing.py`'s `read_recover()` does, and `factory_records.unwrapped()` stays the pinned copy it is.
- What should "read as none" mean for each record? For `build/land-<k>.untracked`, no list, which is fail-closed: every untracked file is a stray (`cmd_land_fix()`'s existing rule). For `runs/unrecorded`, no note would be fail-open, so an unvouched note is read as a stop for every reply owing evidence (R4).
- Does vouching `runs/unrecorded` close the deleted-line gap on its own? No. Deleting the newest line usually puts back a version the ledger vouched. R6 adds the note to `WATCHED`, the existing in-session edit guard.
- Does `_ship_args()` → `_untracked_outside()` change any result? Only in how the folder's prefix is taken. `_ship_args()` resolves both paths and `_untracked_outside()` doesn't, so `_untracked_outside()` takes the resolved form (R7).
- Where does the cmd_resolve refusal need `factory.py`? Only in a train. Outside a train the words stay. `tests/test_train.py:1660` pins today's train wording and is rewritten by R8.
- Is one `git status` read safe in `--continue`? Yes. Nothing is staged between `staged_gone`, `_stray()` and `_sed_backups()`.

Left for the person:
- R6 goes a step past the intent's Outcome by adding `runs/unrecorded` to `WATCHED`. Yes closes the gap the Problem names, and the README row and AGENTS.md sentence on `runs/edited.md` grow by one file. No leaves vouching alone: an edited note is caught, but a builder that deletes the newest line still gets the reply judged on the earlier record.
- The brace cap is 256 paths (R9). A lower cap refuses sooner, and a subject naming more than 256 paths would need splitting into several `- RECOVER:` lines. A higher one costs only memory.
- A change already in flight with an unvouched `runs/unrecorded` or `build/land-<k>.untracked` from before this lands gets refused at `land`, or stops. The way on is removing the file and rerunning, the same as for `runs/edited.md`. Either file exists only after a failed write or a fix at landing, so it should be rare. Say if you'd rather have a one-time pass that vouches what's there.
