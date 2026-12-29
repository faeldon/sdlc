---
id: 672
slug: close-and-retro-read-committed-text-once
kind: spec
created: 2026-12-29
updated: 2026-12-29
---

# 672 — Close and the retrospective read committed text once · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

The requirements fall into four parts, A to D, in the order the design notes recommend: close's mechanical reads, the batch reader with the retrospective's records, the history walk, then close's kept folder reads. Each part stands alone, so if the change is split, each part's requirements become one change's spec as they are. Within a part, the tests that compare today's answers are written before the code they pin.

**A. Close's mechanical reads**

R1. With the file backend, `register_plan()` reads the register once. It hands the text it read to `register_file.plan_text()` instead of calling `plan()`, which would read the same text again. A new test in `tests/test_register_lands.py` counts `register_file.read` calls made through one `register_plan()`, at a commit and in the working copy, and fails on a second one. The plan it returns equals the plan `plan()` gave for the same register.

R2. Every other backend is reached as today. The test stand-in backend in `tests/test_register_lands.py` still receives `read` and then `plan`, and the issues backend's `plan()` still reads GitHub itself. Its lag and rerun tests in `tests/test_register_github.py` pass unchanged, and the backend interface gains no parameter.

R3. `_pr_register()` plans once when no held entry was renamed, and returns that plan. It plans a second time only after renaming one. A new test spies on `register_plan()` and asserts one call with no clash and two calls with one clash, with the same plan returned in both cases as today.

R4. `_step_delete_branch()` lists the change's start ref and its four `RESOLVE_REFS` with one `git for-each-ref`, naming each full ref. Today it runs five `rev-parse --verify` calls. It deletes each listed ref as today, and says why a ref it couldn't delete is kept, under `base_ref` or `resolve_refs`, as today. A new test runs the step with the start ref and two resolve refs present, plus a sibling branch whose name extends this one's and holds refs of its own. It asserts:
- the three refs are gone and the sibling's refs remain;
- the step's git runs hold one `for-each-ref` and no `rev-parse`;
- the step's report keys are unchanged.

**B. The batch reader and the retrospective's records**

R5. `scripts/sdlc.py` gains `_blobs(root, specs)`, which takes a list of `<rev>:<path>` specs and returns a dict of each spec's text, or None. It reads them all in one `git cat-file --batch` started through `subprocess.run`, in bytes mode, with `git_env()`. It frames each answer by the byte size in its header, then decodes each blob strictly as UTF-8. It gives the text `_git(root, "show", spec)` gives:
- `\r\n` and a lone `\r` read as `\n`;
- the text stripped at both ends;
- None for a missing path, a missing revision or an ambiguous name.

A spec naming a tree, or holding a newline, is read through `_git(root, "show", spec)` as today. A blob that isn't UTF-8 raises `UnicodeDecodeError`, as `_git()` does, and an empty list starts no process.

A new test in `tests/test_retro.py` compares `_blobs` with `_git` show spec by spec. It covers:
- a CRLF file and a lone-CR file;
- an empty file and a whitespace-only file;
- a missing path and a missing revision;
- a directory;
- a blob larger than 64 KiB;
- a blob holding a line shaped like a batch header;
- a non-UTF-8 blob, which must raise.

R6. While `git_memo()` is open, `_blobs` keeps each answer under a memo key of its own per spec, and asks git only for the specs not kept yet. A write empties those answers with the rest of the memo. With no memo open, it keeps nothing. A new test asserts that two identical `_blobs` calls start one process inside a memo and two outside it, and that `_git_class()` is unchanged (its pin in `tests/test_factory_eval.py` passes).

R7. `retro._records_at()` returns the same `(show, listing)` pair. On a change's first `show`, it reads every fixed record path in one `_blobs` call. A path outside that list is read alone, through `_blobs`. `listing` stays one `ls-tree` per call, and a change with no commit reads nothing, as today. A new test runs a retrospective over `_memo_window` and asserts that no `git show <sha>:<folder>/<path>` runs for any fixed path. It also asserts there is at most one `cat-file --batch` per change and record commit.

R8. The fixed record paths are one tuple. It holds every path constant `run_records.py` passes to `show(...)`, plus retro's own `FINDINGS`. `_review_at()` reads `findings.md` through `_records_at()`. A new test in `tests/test_retro.py` reads `run_records.py` with `ast` and fails on a `show(<NAME>)` call whose constant isn't in the tuple.

R9. `_rules()` gathers every ref and path it will read, for every kind, at the base branch and at `start`. It reads them in one `_blobs` call, and `_rule_items()` takes its texts from that answer. The comparison test in R10 covers its output, and a new count test asserts one `cat-file --batch` and no `git show` from `_rules()`.

R10. A twin of `test_the_memo_changes_no_figure` reads the same windows with the batch reader and with `sdlc._blobs` stood in by a per-spec `_git(root, "show", spec)`. It asserts an equal `retro()` dict and a byte-identical `retro_report()`. It runs on four windows:
- `_memo_window`;
- a window with a dropped change;
- a window with a Tier 2 spec written by hand;
- a window with a previous retrospective's window before it.

R11. `_git_runs` in `tests/test_retro.py` also records what a run is given on stdin, so a stdin-fed read is counted by its argv and its input together. `test_a_retrospective_repeats_no_kept_read` keeps its name and its assertion that no read the memo keeps runs twice, now counting `cat-file --batch` by argv and stdin. A new control in the same file asserts the recorder sees a repeated identical batch when it is run with the memo off.

R12. `GIT_PER_CHANGE` in `tests/test_retro.py` is lowered from 42 to the per-change count this change measures on that test's windows, so `test_git_reads_grow_by_at_most_the_bound_per_change` fails if the reads come back. It is never raised.

**C. The history walk**

R13. `closed_changes()` with `read=True` takes each `Close` commit's body, and its parent's body, from the walk's own `log`, framed by NUL and keyed by full object id. It reads every intent in one `_blobs` call. It reads in one more call only the bodies of parents the walk didn't hold, which happens when `since` cuts a change's own commit.

A new test in `tests/test_release.py` keeps today's per-change reading as its reference and compares the two record for record over one scratch history. The history holds each shape the walk handles:
- a local close;
- a pull-request close counted back by `commits=`;
- a `Drop` commit;
- a close with no `Sdlc-Base`;
- an old-layout close under `HISTORY_WORK`, whatever today's answer for it is;
- a `Close` that left the folder;
- a body holding `\x1e` and a line shaped like a log record;
- a `since` that cuts a change's own commit.

R14. `closed_changes()` with `read=True` starts at most two git processes, or three when `since` cuts a parent, whatever the number of changes. `read=False` keeps today's one `log`, with today's argv. A new test asserts equal counts over histories of two and five closes.

R15. `_change_base()` gains a fifth positional parameter, `said`: the `Close` commit's parsed trailers. When `said` is given it reads no body, and when it is None it reads as today. `change_paths()` and `retro._change_rows()` pass the record's `metrics`. The tests that stand in for it with `lambda *a` pass unchanged. A new test asserts that `change_paths()` on a read record runs no `show -s`.

R16. `retro._release_of()` places release tags against the base branch's first-parent line. It reads one `tag --list` of the release globs, sorted by creator date with each tag's commit, and one `rev-list --first-parent` of the base branch, both kept by the memo. When every release tag's commit, and the change's own commit, is on that line, it answers by position. Otherwise it asks `tag --contains` as today.

A new test in `tests/test_retro.py` compares it with today's reading, change by change, over:
- two releases on the line;
- a tag off the line;
- release units;
- a change after the last tag.

The test also asserts that no `tag --contains` runs when every tag is on the line. `_release_of` stays in `retro.py`.

**D. Close's own folder, read once after the merge**

R17. `_step_verify()` reads the branch's tip once (`refs/heads/<branch>`) and keeps it on `_Close`. It reads `intent.md` at that commit once, and keeps it with `entries.md` there, read when first asked. Every later read of either in the same run takes the kept text:
- `_step_verify()`'s own check;
- `measure_change()` and the `Sdlc-Use` and `Sdlc-Machine` lines;
- `fix_trailers()` and `origin_trailer()`;
- `_close_commit()` and `_register_beside()` through `_branch_register_plan()`;
- `_step_remove_notes()`;
- `_pr_register()`.

The functions tests call with `(main, branch)` keep that call, read by name, and take the kept text only as a new trailing optional parameter. With no tip read, every reader reads by name as today.

A new test in `tests/test_archive.py` counts the git reads naming the change's `intent.md` and `entries.md` over one local `cmd_close`. It asserts at most two reads of each: one by name before the lock (the refusals), and one at the commit `_step_verify()` read.

R18. Close's own moments stay their own reads: the base branch's tip read as `before` (`_run_close_steps()`), the read that feeds the start ref (`_close_preview()`), and the register at `HEAD` under the lock (`_close_commit()`). A test counts each of the three in one `cmd_close`.

R19. The `Close` commit is byte-identical. A new test closes the same change in two copies of one scratch repo, with `metrics.transcripts` off and `closing`'s clock fixed. One close uses the kept reads, and the other has the kept read stood in by today's read by branch name. The test asserts equal `Close` commit messages and trees. The existing trailer and refusal tests pass unchanged: `tests/test_archive.py`, `tests/test_bugs.py`, `tests/test_metrics.py`, `tests/test_register_lands.py`, `tests/test_cleanup.py` and `tests/test_deploy.py`.

## Design

**Sharing a read without a cache that outlives its moment.** Every saving below either hands a text already read to the next reader, or reads by an immutable key: a commit id, or a blob spec while the memo is open. Nothing is read before close's merge and reused after it.

**A. Close's mechanical reads.**

- **The register read once.** `register_plan()` already reads the register (`sdlc.register_of(main).read(main, at)`) to match the intent's seeds. When the backend is `sdlc.register_file`, it calls `sdlc.register_file.plan_text(main, text, edits, landing=True)` on that text. Any other backend gets `plan(main, edits, at, landing=True)` as today. The comparison mirrors `_close_commit()`'s existing `register is sdlc.register_github`.
  - The plan's `was` is now the first read rather than a second one a moment later, so `write()`'s changed-since check covers a slightly longer window. That is stricter, never looser.
  - `register_file.py` is not edited.
- **`_pr_register()`** keeps the first plan and returns it when `renamed` is empty, since the second call's inputs would be the same.
- **`_step_delete_branch()`** runs `for-each-ref --format=%(refname)` naming `BASE_REF + branch` and each `_resolve_ref(kind, branch)`. A full refname as the pattern matches that ref and nothing that merely extends its name. A broken ref is skipped by `for-each-ref`, as `rev-parse --verify` refuses it today. It deletes what is listed, in today's order and with today's report keys. The function stays in `closing.py` (`tests/test_modules.py`).

**B. The batch reader.**

- **The protocol.** `_blobs(root, specs)` writes `spec\n` for each spec to `git -C root cat-file --batch`. Each answer is `<oid> <type> <size>\n<bytes>\n`, or `<spec> missing\n` or `<spec> ambiguous\n`.
- **Decoding.** It reads stdout as bytes, slices each blob by its size, decodes it strictly, translates newlines as text-mode `subprocess` does (`\r\n` then `\r` to `\n`) and strips it.
- **Fallbacks.** A `tree` answer, or a spec holding `\n`, goes to `_git(root, "show", spec)`, which lists a tree where the batch would return the binary object. A failed run returns None for every spec asked.
- **The memo.** While the memo is open, each spec's answer is kept in `_GIT_MEMO` under `(str(root), ("cat-file", "--batch", spec))`. That key no `_git()` call makes, so `_git_class()` and its pin are untouched, and a write empties these answers with the rest. It adds no module-level cache: `_GIT_MEMO` is already exempt in `tests/in_process.py`.
- **Why `subprocess.run`.** The count tests see it there; `Popen` would pass the bounds unseen.

**B. The records.**

- **`_records_at()`.** Its `show` asks, on the first call for a change, every path in the fixed tuple at `<sha>:<folder>/` in one `_blobs` call, and serves from that answer. Any other `rel`, such as a gate attempt, an archive or a review round named by a listing, goes alone through `_blobs`, which the memo keeps. Six call sites share one batch per change through the memo.
- **Where the tuple lives.** It sits in `retro.py`, built from `run_records`' path constants plus `FINDINGS`. `run_records.py` gains nothing and starts no process.
- **`_review_at()`** reads `findings.md` through `_records_at()` on the same record.
- **`_rules()`** builds the specs for every kind at the base branch and at `start`, calls `_blobs` once, and passes `_rule_items()` the answers as a dict.

**C. The walk.**

- **The log.** With `read=True`, `closed_changes()` runs `log --first-parent --reverse -z` with a format adding `%H`, `%P` and `%B` to today's fields. Records are split on NUL; a body can't hold NUL. The parsed fields are `%h`, `%p`, `%cs`, `%cI`, `%aI` and `%s` as today, and the body is stripped as `_git()` strips it.
- **The parent's body.** The change's own commit, the `Close` commit's first parent, is on the same first-parent line, so its body is already in the walk. A parent `since` cut off is read in one `show -s --format=%x1e%B` over all such parents, the shape `_window_trailers()` already uses.
- **The intents.** They are one `_blobs` call over `<close_sha>^:<work_rel>/<name>/intent.md`, built from `work_rel()` as today. An old-layout close therefore gets today's answer, whatever it is.
- **`read=False`** keeps today's argv, so `status` and the board pay nothing new.
- **`_change_base(main, branch, rev, close, said)`.** `said` is the parsed trailers, handed by position because tests stand in for it with `lambda *a`. When the walk stops running `show -s` per change, the memo stops serving `_change_base()`'s body read, and handing `said` keeps those calls from coming back. `change_paths()` and `retro._change_rows()` pass `rec.get("metrics")`. A record whose `metrics` is None (read with `read=False`, or a body with no trailers) reads the body as today. `closing._change_diff()` and `introducer()` pass nothing and are unchanged.
- **`_release_of()`.**
  - It reads `tag --list <globs> --sort=creatordate --format=%(refname:short)%00%(*objectname)%00%(objectname)`, taking the peeled id for an annotated tag, and `rev-list --first-parent <base>`. Both are kept-class reads the memo holds for the retrospective.
  - A tag on the line holds every commit at or before its position on it. When every release tag is on the line and the change's commit is found there, it takes the tags at or after the change's position in creator-date order, and then the unit filter, as today.
  - Otherwise, today's `tag --contains`. On a first-parent line, position decides ancestry exactly.

**D. Close's folder.**

- **What `_Close` keeps.** It gains the tip `_step_verify()` read, and the kept `intent.md` and `entries.md` texts at that commit. `_step_verify()` reads them in every way close calls it: after the merge, after the pull request's rebase and fold in `_make_proposal()`, after `_step_shape()`'s move and in `_step_verify_drop()`. So the key is always the tip after the last move the run makes before its reads.
- **What stays by name.**
  - The refusals' read (`_branch_register_plan(main, branch, trunk)`) runs before the lock and stays its own read by name.
  - `_pr_text()` can run where no verify has, so it stays by name.
  - `_step_delete_branch()`'s own `update-ref` of the branch comes after every kept read.
- **How readers take the kept text.**
  - `measure_change()`, `fix_trailers()`, `origin_trailer()` and `_branch_register_plan()` gain a trailing optional parameter for the kept text and read by name without it, so the tests that call them keep working.
  - `_use_lines()` and `_machine_line()` take the intent `measure_change()` already holds.
  - `measure_change()` is at the 100-line limit (`test_close_is_a_sequence_of_named_steps`), so the parameter goes in without growing it, or a part moves into a named helper.
- **Rerun and handoff.** A rerun, or a close handed off to the merged script, starts its own `_Close` and reads afresh.

## Contracts touched

- **`[review] sensitive`: `scripts/closing.py` and `scripts/register_file.py`.** `closing.py` is edited and gets the deep review. `register_file.py` is not edited. Close now calls `plan_text()`, already one of its named calls in `REGISTER_FILE_NAMES` and already called the same way by `register_github.py`.
- **Close's git steps refuse rather than force, and a rerun resumes.** No git write is added, removed or reordered. `branch -d`, `update-ref -d` and the merge are as they were. Only reads change.
- **The lock's span.** The base branch's `before`, the start ref's tip and the register at `HEAD` under the lock stay their own reads (R18). No read before the lock is reused after it.
- **`_config_at()` reads the base as it was before the merge.** It is untouched. Its probe goes to another seed, and the tests pinning it in `tests/test_cleanup.py` and `tests/test_deploy.py` pass unchanged.
- **The register's file is opened by the backend alone.** Close never opens it, and `test_only_the_backend_opens_the_register_s_file` passes unchanged. The issues backend keeps its fresh read of GitHub, and the interface gains nothing.
- **The git memo keys on `(root, argv)`, and `_git_class()` is pinned to the factory's.** Both are unchanged. `_blobs` keeps its answers in the same memo under keys no `_git()` call makes, so a write empties them and nothing outlives `git_memo()`.
- **`scripts/run_records.py` starts no process.** It gains nothing. The fixed path tuple is retro's.
- **No function in `closing.py` over 100 lines.** `measure_change()` is at 100, and the design keeps it there.
- **Modules loaded by path.** `retro.py` and `closing.py` call `sdlc._blobs`, `sdlc._change_base` and `sdlc.register_file` as `sdlc.<name>`.
- **Windows.**
  - `_blobs` runs `subprocess.run` in bytes mode, with no text-mode run added, so no `encoding` is owed.
  - It uses `git_env()` and never `shell=True`.
  - Specs are built from `work_rel()` and `as_posix()` paths.
- **No git call names `main`.** The base branch comes from config as `trunk`, and every work path from `work_rel()`.
- **Measuring never refuses.** A kept read that fails falls back to the read by name, and `measure_change()`'s own guards are unchanged.
- **`closed_changes()` is the one walk over landed changes.** It still walks first parents only and still returns today's record shape. R13 pins it for release, close, `status`, the board and the retrospective.
- **Tier 2 by the process doc.** Close removes and commits a change's folder, so this stays Tier 2 whatever the size of the diff.
- **Design rule.** No prose or prescription is added; it is mechanism only.

No invariant needs to change.

## Alternatives rejected

**For close:**
- **A snapshot of the change's folder taken before the merge and reused after it.** If the branch gains a commit in between, the `Close` commit files or retires from the older `entries.md`, and an entry is lost with no refusal.
- **A snapshot named by branch.** `_make_proposal()` moves the branch.
- **Pinning the merge to the commit the refusals read.** Not rejected: it is the person's open question. It would add a refusal, a behaviour change. This spec takes the re-keying at `_step_verify()` instead, which changes no behaviour and saves less.
- **A whole-folder batch of the change's folder in close.** Deferred: the notes recommend the kept reads first, and the batch only if a re-measure still shows the measure step. Kept `_git()` answers also leave no bytes-against-text difference to prove in a sensitive file.
- **`was=` on both register backends.** The issues backend's `plan()` reads GitHub fresh by contract. A `was=` on the file backend alone would widen the interface for one caller, where `plan_text()` already exists.
- **A git memo around close or `--check`.** `_git_bytes()`, `_git_said()` and `register_file.read()` bypass `sdlc._git`, so a memo there would save little and would hold answers across the merge.
- **The subtraction: dropping the read-only span's repeats.** That covers `merge-base --is-ancestor`, `trunk_refusal()` and `ls-files`, each asked twice before the lock. At four to six processes a close they are left out, and the intent's Outcome doesn't name them.
- **Batching `_as_held()`'s `hash-object` and `rev-parse` with `_content_keys()`.** It is on the record pull request's path, not close's. It is left out, and the intent doesn't name it.

**For the retrospective:**
- **An eager `_blobs` with no cache, or a listing before the fixed paths.** The memo already joins `_records_at()`'s six call sites. A listing first costs a process for every change, and a hand-built change then saves nothing.
- **Keeping the records' batch under `retro._once()`, as the notes propose.** Keeping each spec's answer in `_GIT_MEMO` serves `closed_changes()`'s intent batch too, which is called many times in one retrospective. A write empties it as it does every kept read, and `_once()` is not emptied by writes.
- **Changing `run_records`' readers to take a dict in place of `show(rel)` (the subtraction).** `run_records.py` is loaded by both scripts. A dict-backed `show` gives the saving with no change to that interface.
- **Batching `_keys_set()`, `_footprint()` and `hand_spec_counts()`.** Each is a few reads a retrospective, per ref rather than per change, so they don't grow with history. They are left to the re-measure.

**For the walk and the rest:**
- **`log --raw -r --diff-filter=D` for a window's records.** It waits on a read step not taken here.
- **One `log --diff-filter=A` over the work path for `_change_base()`.** That isn't `_change_base()`'s question.
- **Handing `_change_base()` the raw body.** Records don't carry it, and adding a key would change the JSON that the retrospective and `status` print. The parsed trailers are already on the record as `metrics`.
- **Out of scope:**
  - the train's reads, left to a re-measure;
  - the per-figure aggregator split, whose tests can move with no refactor;
  - a process-global memo with a classifier, which doesn't hold;
  - the tests-only findings, which come after this code;
  - `_config_at()`'s probe, which goes to another seed.

## Verification

- **`./check.sh`.** Healthy: ruff, the format check, `pytest --static`, the suite and `claude plugin validate --strict` all pass. In the suite that includes:
  - `test_a_retrospective_repeats_no_kept_read`;
  - `test_git_reads_grow_by_at_most_the_bound_per_change` at its lowered `GIT_PER_CHANGE`;
  - `test_close_is_a_sequence_of_named_steps`;
  - `test_only_the_backend_opens_the_register_s_file`;
  - the release tests in `tests/test_release.py`, `tests/test_release_units.py` and `tests/test_release_pull_request.py`;
  - `tests/test_register_github.py`'s lag and rerun tests;
  - the before-the-merge config tests in `tests/test_cleanup.py` and `tests/test_deploy.py`;
  - `REAL_PROCESS_TESTS`, none of them renamed, merged or pruned.
- **`uv run --group dev pytest tests/test_retro.py tests/test_release.py tests/test_register_lands.py tests/test_archive.py -q -n auto --dist worksteal`.** The new comparison and count tests pass, and each fails when its code is reverted. Check that by reverting each part's code alone.
- **`uv run --group dev pytest -q -m portable`.** `_blobs`' unit test is marked `portable`, so CI's Windows job runs the CRLF and lone-CR cases.
- **The re-measure (the builder's or the person's, run after each part).** Re-run the suite under the review's measuring pytest plugin, which is kept outside the repo and named in the design notes, and compare the rows the notes list under *Measured*. Healthy:
  - `register_file.py:read` down by at least 2,562;
  - `rev-parse` under `_step_delete_branch` from 2,450 to about 490;
  - `closed_changes` from 8,321 towards about 2,900;
  - `retro.py:show` with `listing` from 7,757 towards 900 to 1,400.

  Lower `GIT_PER_CHANGE` to what is measured, and re-measure `TRAIN_GIT_BOUND` (547) in `tests/test_train.py`, lowering it only if the measure shows a lower figure.
- **On this repo (the person's).** Count the git processes of one whole-history `closed_changes(read=True)`, for example with `GIT_TRACE` set on a retrospective: about 1 + 3N today, two after.

