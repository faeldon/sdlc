---
id: 747
slug: a-review-leaves-the-change-and-its-records-whole
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 747 — A review leaves the change as it found it, and no direction or finding is lost during a run · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-30-46

**A session that may not edit leaves the worktree as it found it**

1. Every session of a role that may not edit but has a shell (`SHELL_ROLES`, R7) is watched
   through `cmd_agent()`, at every task: a build round's review, arbitrate, mend and reask; a patch
   round's review, mend and arbitrate; and the landing's review, mend, reask and arbitrate. The
   worktree is read twice. The first reading is taken just before `_claude()` starts, after the
   screenshots and every refusal. The second is taken the moment the session ends, before the
   script files the reply or writes anything else. Each reading has two parts: the files, as
   `worktree_tree()` writes them through its temporary index, and the index, as `git ls-files
   --stage -z` lists it (mode, object, stage, path). Paths under `work_rel()` are left out of both
   parts. When either part differs, the reply is still filed, a vouched `runs/moved.<session>.md`
   is written, and `agent` exits 1 with a `problem` naming the moved paths. Tests in
   `tests/test_factory_edits.py`:
   - `test_a_reviewer_that_stashes_stops_the_run`: a stand-in session runs `git stash` on a
     tracked change outside the folder.
   - `test_a_reviewer_that_stages_from_a_copy_stops_the_run`: a stand-in session copies the
     worktree and runs `git checkout <old commit> -- <file>` inside the copy. The real worktree's
     file is left alone and only its index changes.

   Both fail on today's code, where `agent` exits 0 and writes no record.
2. `runs/moved.<session>.md` says what moved and how to put it back, and blames no one:
   - each moved path, and whether it moved in the files, the index or both
   - `DURING:` this session's role, task, session id, start and end
   - `RUNNING:` every other session of the change whose span overlapped. That is the sessions
     `_live_sessions()` lists when the second reading is taken, plus the `runs/costs.jsonl` rows
     whose `started`–`ended` overlaps this span. They are named as running, never as the one that
     moved anything.
   - `RAN:` each command this session's own stream shows with `git` in it, as written
   - `STASH:` the new top of `refs/stash` when it differs from the first reading, as a fact for
     the person and never a cause
   - `UNDO:` one command for each path. An index entry that changed gets `git update-index
     --cacheinfo <mode>,<object>,<path>`, and an entry that wasn't there before gets `git rm
     --cached -q -- <path>`. A file gets `git restore --source=<first reading's tree> --worktree --
     <path>`, and a file that wasn't there before is removed. An unmerged entry (stage above 0) is
     named with no command: the person restores it by hand.

   `test_the_moved_record_names_who_ran_and_its_undo_puts_it_back` runs R1's stash case with a
   sibling session record held live. It asserts the sibling is listed under `RUNNING:` and not
   named as the mover. It then runs every `UNDO:` line and asserts both readings equal the first.
3. A moved record stops the run, and the stop is never mended. `edit_problems()` reads every
   `runs/moved.*.md`, so its three readers stop on it with no new call: `run_state.loop_state()`
   (`verdicts`), `landing.py`'s landing verdicts and `patch_round.py`'s patch verdicts. Each
   problem names the paths and says to restore them, then remove the record and rerun. A record the
   ledger doesn't vouch for is a stop too. `test_a_moved_record_is_a_stop_until_the_person_clears_it`
   checks four things after R1's case: `verdicts` reads `stop` with its way not `mend`, and so do
   `land-verdicts` and the patch verdicts; after the undo and removing the record, the step from
   before comes back; and a `runs/moved.x.md` written by hand is a stop.
4. Nothing reads as moved when it isn't. That covers the script and the person writing in the
   change's folder during the session (a sibling's reply, its costs row, `tell`, `decisions`), the
   factory's own files under `.sdlc/reports/`, and git commands that only read. One of those is a
   `git status` that rewrites the index file to refresh its stat cache.
   `test_what_the_script_and_a_reading_git_do_never_trip_the_check` runs a stand-in session that
   does all of this: it runs `git status`, `git diff` and `git log`, writes a sibling's reply and a
   costs row in the folder, and has `tell` write a direction. The session exits 0 and leaves no
   `runs/moved.*.md`.
5. The check never moves anything itself. Its only writes are its record in the change's folder,
   its ledger line, and the unreferenced tree and blobs `worktree_tree()` writes. It never touches
   the index, a file outside the folder, a ref or the stash. In R1's stash case,
   `test_the_check_puts_nothing_back_itself` asserts two things once `agent` returns: the second
   reading is still what the session left, and `git stash list` is unchanged.
6. A run started before this lands carries on. The check needs no record from before, so a
   change part way through gains it from its next session. It starts no step, makes no decision
   and reads no earlier round. `test_a_run_in_flight_needs_no_new_record` takes a change folder
   built before this change, with no `runs/moved.*` and no `*.finished` files, and asserts that
   `verdicts` returns the same next step and reviewers before and after the change's code.

**A safe way to run the code from before the change**

7. `SHELL_ROLES` lists the roles that are outside `EDITS_ROLES` and whose agent's `tools:` line
   names `Bash` or `PowerShell`: today the arbiter and the code, behaviour, docs, security and
   test reviewers. `test_shell_roles_are_every_agent_with_a_shell_that_may_not_edit` pins the list
   to `plugins/factory/agents/*.md`. A role that gains a shell then gains R1's check and R8's
   prompt part, or the test fails.
8. A new part of `prompts/common.md`, `## before`, is sent to every session of a `SHELL_ROLES`
   role whose base branch is known. It holds `${fork}`: the commit the change branched from in a
   build or patch round (`git merge-base HEAD <base>`), and the commit the round rebased onto at
   the landing, which `land-diff` already fills. It gives the way to run that code: `d=$(mktemp -d)
   && git archive ${fork} | tar -x -C "$d"`, plus the PowerShell form, `git archive --format=zip`
   into a new temp folder and then `Expand-Archive`. It says the extracted folder has no `.git`,
   so nothing run in it reaches the worktree. It also says never to copy the worktree, because the
   copy's `.git` file names this worktree's git folder, so a git command run there writes this
   worktree's index. `test_every_shell_role_s_prompt_says_how_to_run_the_old_code` in
   `tests/test_prompts.py` builds each such task's prompt with the fork filled in, and checks that
   no other role's prompt has the part.
9. `test_a_git_command_in_the_old_code_s_folder_leaves_the_worktree_alone` in
   `tests/test_factory_edits.py` reads the POSIX command from the `before` part and runs it with
   `sh -c`. Then, in the folder it made, it runs `git checkout HEAD -- <file>`, `git stash` and
   `git add -A`. Each fails with git's not-a-repository error, and both of the worktree's readings
   are unchanged.

**No direction or decision is lost to a writer beside it**

10. `tell`, `decisions` and `answer` each hold one exclusive lock, `DECISIONS_LOCK`, from their
    first read of `decisions.md` to their write. `DECISIONS_LOCK` is a single file in the git common
    dir, `sdlc-factory-decisions.lock`, and is taken through `_try_lock()`. It is never taken while
    the records ledger's lock is held. `tell` takes the ledger's lock inside it, through
    `_write_row()`. `test_tell_decisions_and_answer_at_once_keep_every_line` in
    `tests/test_factory_decisions.py` covers each pair: tell then decisions, decisions then tell,
    and answer then decisions. The first command runs in the test up to the point between its read
    and its write. The second is started there as a separate process, and the test waits a bound
    for it to exit before the first writes. Afterwards `decisions.md` holds both commands' lines.
    On today's code the second process writes inside the window and the first writes over it, so
    the test fails every time.
11. A lock not taken within `DECISIONS_LOCK_WAIT` seconds is a refusal that writes nothing:
    `decisions.md` is as it was and `tell` keeps `runs/tell.md`. In
    `test_a_held_decisions_lock_refuses_and_keeps_the_words`, the test holds the lock and shortens
    the wait. Each of the three commands then exits 1 with the refusal, and `decisions.md` and
    `runs/tell.md` are unchanged.

**A round that had finished keeps its findings**

12. When a `verdicts --record` reading finds a build round complete and the round has no mark
    yet, it writes the vouched `build/round-<n>.finished` with one line, `FINISHED: <the reviewers
    it was complete against>`. The supervisor's loop and autopilot's both pass `--record`.
    `_judge_rounds()` gives each round `finished`: true while it is `complete`, or while a vouched
    mark names it and every reviewer the mark lists still has a reply there that counts (not left
    out as unrun). A mark the ledger doesn't vouch for marks nothing.
    `test_a_round_that_finished_keeps_its_findings_when_a_reviewer_joins` in
    `tests/test_factory_loop.py` sets up round 1 complete, with a nit weighed `high` and a CHANGE
    the arbiter kept, and reads `verdicts --record`. Round 2's rework then touches a sensitive path,
    so security joins. `carry` must put round 1's findings in `findings.md` and its high-value nit in
    `notes.md`. On today's code both are missing.
13. Only the findings' readers read `finished`: `cmd_carry()`, `agent_findings()`,
    `write_findings()` and `earlier_nits()`. A landing round, which `_judge_rounds()` never sees,
    is finished when it is complete (`r.get("finished", r["complete"])`), so `landing.py` is left
    unedited. `complete` keeps its meaning for every other reader: `answer_round()`,
    `docs_round()`, `run_state.py` and the landing's snapshot readers.
    `test_a_finished_mark_never_narrows_a_review` covers a round written only for the person's
    answer, after a round that is finished but no longer complete, whose delta touches a sensitive
    path. It still reads `round <n-1> isn't a settled round of this run` and asks for the run's
    whole list, the security reviewer included.
14. A round that finished before a restart or an upgrade is marked the same way as one before a
    rework. `test_a_round_that_finished_keeps_its_findings_when_a_reviewer_joins` is parametrised
    over a rework that adds a reviewer, an upgrade to the full depth and a restart. In each case
    round 1's findings are in `findings.md`.
15. `test_an_unvouched_or_hollow_mark_finishes_nothing`: a `round-1.finished` written by hand, or
    one naming a reviewer whose reply is gone, leaves the round's findings out, as today.

**The panel's floor is read once (nit 2026-12-30-46)**

16. `panel_reading()` reads the floor and the skippable reviewers from `cfg`. `_base_panel()` has
    already set them to the base branch's in `load_config()`, so `panel_reading()` no longer calls
    `base_config()`. `REFUSED_UNFLOORED`, its `lacking` branch and the half of
    `test_a_change_that_drops_the_base_floor_can_skip_no_reviewer` that hand-builds a config are
    removed. The half that runs `verdicts` on a change whose own `[light] reviewers` drops the
    floor is kept, and still finds `code` in the panel.
    `test_the_panel_reading_loads_no_second_config` replaces `base_config()` with a function that
    raises, and asserts that `verdicts` at the light depth still reads the skips as before.
    `checks.md`, *No unreachable floor case*: `! grep -n REFUSED_UNFLOORED
    plugins/factory/scripts/factory.py`.

**Docs**

17. `checks.md`, *The README names the new records*: `plugins/factory/README.md`'s records table
    has a row each for `runs/moved.<session>.md` and `build/round-<N>.finished`, and its state
    files name `sdlc-factory-decisions.lock`. The docstrings of `cmd_decisions()` and
    `cmd_answer()` no longer say they rewrite the ledger with no lock. One `sh` block greps for
    each.

## Design

**The check (R1–R6).** The new helpers go in `factory.py` beside `session_edits()`:

- `worktree_reading(root)` returns `{"tree": worktree_tree(root), "index": {path: (mode, object,
  stage)}, "stash": <refs/stash or None>}`. The index is read from `git ls-files --stage -z`, run
  through `_git_z()` with `encoding="utf-8"`. `ls-files` only reads, and it reports no stat data,
  so the cache refresh a `git status` writes leaves it the same (R4).
- `moved_paths(root, before, after)` lists what changed:
  - files: `git diff-tree -r --name-only -z --no-renames <before tree> <after tree>`
  - index: the keys whose entries differ

  Both lists drop paths under `work_rel(root) + "/"`, as `patch_round._patch_diff()` does.
- `session_moves(...)` writes the record and returns the problem.

`cmd_agent()` takes the first reading where it reads `watched` today, for `role in SHELL_ROLES`.
It takes the second where `session_edits()` runs, before `record_cost()`, the reply's filing and
the evidence record. Its problem is joined to the session's `problem` when the session failed. When
the session succeeded, the reply is filed and `agent` then exits 1 on the problem, as `edited`
does. When `worktree_tree()` or `ls-files` can't be read, the reading's `None` is reported as
`unwatched: <why>` in `agent`'s output and is no stop. The files reading costs one `git add -A`
against a copied index, so only changed files are hashed, twice for each session, against sessions
that take minutes.

The record is one file for each session, `runs/moved.<session>.md`, with the session id made safe
as `session_edits()` makes it. Parallel reviewers never write one file at once, so it needs no
lock. It is vouched through `_vouch()` before it is written. When the ledger can't take it, the
problem says so, as `session_edits()` does. The first reading's tree is unreferenced, so the
`UNDO:` lines hold until `git gc` prunes it (`gc.pruneExpire`, two weeks by default), and the
record says that. `edit_problems()` gains a second loop over `folder.glob("runs/moved.*.md")`. Its
three callers need no edit, so `landing.py`, which is `[review] sensitive`, isn't touched.

Who ran: `_live_sessions(where, folder.name)` gives the sessions running at the second reading
(every `agent` holds its own busy lock and session record, `_busy()` and `_session_files()`), and
`cost_rows(folder)` gives the ones that ended within the span. `RAN:` comes from this session's
own `calls` (`streamed[0]`), each command whose text contains `git`, quoted as it ran and never
classed as safe or not. Each reviewer that saw a move writes its own record, so a move made by one
of four parallel reviewers can give up to four records with the same paths. The problems dedupe
paths when they are shown.

**The old code (R7–R9).** `SHELL_ROLES` is a tuple beside `EDITS_ROLES`. `_task()` appends
`prompt_part("common", "before", fork=...)` for those roles when `_base(root)` resolves. The fork
is `git merge-base HEAD <base>` in a build or patch round, and in the landing it is the commit the
landing's `land-diff` part already names. `PROMPT_PARTS["common"]` gains `"before": "fork"`. The
agents' own files keep their "never stash" line. The new text gives only the way they lacked
(intent, *Adds or removes*). The test runs the command with `sh -c`, so it isn't `portable`; the
PowerShell form is pinned only as text.

**The lock (R10–R11).** `_decisions_locked(root)` is modelled on `_records_locked()`: `os.open`
with `O_CREAT` in `_slot_dir(root)`, `_try_lock()` polled until `DECISIONS_LOCK_WAIT` (30 s, as
`SUPERVISOR_LOCK_WAIT` is), raising `OSError` past it, and `_unlock()` on the way out.

- `cmd_tell()` holds it from `was = path.read_text(...)` through `path.write_text(...)`. Its
  `_write_row()` takes the records lock inside, which is always the second lock taken.
- `cmd_decisions()` holds it from `read_ledger(folder)` through its write.
- `cmd_answer()` holds it from its `read_ledger()` through its write.

Its `OSError` becomes a refusal, and `tell` removes `runs/tell.md` only after its write, as it
already does. There is one lock for every change, because a hold lasts milliseconds, and one file
for each change would pile up in the git common dir for good. The test's window, between a
command's read and its write, is reached with a stand-in around that command's write; for
`decisions` that means pulling its write out into a function of its own. An answer the build
session writes with its own `Edit` is not covered (intent, *Constraints*).

**The finished mark (R12–R15).** `cmd_verdicts()` under `record` reads the rounds that
`loop_state()` judged. For each round of kind `round` that is `complete` and has no
`build/round-<n>.finished`, it writes the mark: `FINISHED: ` and the round's expected reviewers
as judged, vouched first, and never written when the ledger refuses. The name has no `.md`, so
`build_round()`'s and the restart reader's `round-*.md` globs never meet it. `_judge_rounds()`
then sets `r["finished"] = r["complete"] or marked(r)`. Here `marked(r)` holds when a vouched
mark names reviewers that are all in `r["reviews"]`; `read_rounds()` already leaves unrun replies
out of those. A mark is per round whatever came after it, so a round from before a restart or an
upgrade counts as `agent_findings()` already counts an earlier run's complete rounds (its
docstring: "a restart's or an upgrade's first round included"). The findings' readers switch from
`r["complete"]` to `r.get("finished", r["complete"])`. No other reader changes.

**The panel (R16).** In `panel_reading()`, `base = base_config(root)` is replaced by `cfg`:
`floor = set(cfg["light"]["reviewers"])` and `skippable_reviewers(cfg, tier)`. Both are equal
today, because `load_config()`'s `_base_panel()` already put the base branch's `reviewers` and
`[light]` in `cfg`. The `lacking` list is always empty, so it goes, and with it
`REFUSED_UNFLOORED`. `base_config()` stays for `_run_fields()`.

## Contracts touched

- **Agents that judge have no Write, and no agent commits.** No agent gains a tool. The check adds
  a guard for what a shell can do, and no rule changes.
- **A record is a verdict only while the records ledger vouches for it.** `runs/moved.<session>.md`
  and `build/round-<n>.finished` are vouched before they are written. An unvouched moved record is
  a stop (R3), and an unvouched mark marks nothing (R15), so a forged file can't clear a stop or
  bring in findings.
- **No agent edits an approved spec.** Untouched.
- **The scripts run on Windows.** Locks go only through `_try_lock()` and `_unlock()`, whose
  platform modules are imported inside them. Every new `subprocess.run` names `encoding="utf-8"`.
  Git's output is read with `-z`, and paths are compared as git's POSIX. Writes pass
  `newline="\n"`. The prompt part carries a PowerShell form.
- **Writes made with no WAIT.** Every write here happens inside a run the person's yes already
  approved: `agent` and `verdicts` steps and the ledger's own commands. `sdlc-factory-decisions.lock`
  is state in the git common dir, like `RECORDS_LOCK` and `SUPERVISOR_LOCK`, not an artifact, and
  it dirties no checkout.
- **`[review] sensitive`.** No sensitive path is edited: `landing.py`, `autopilot.py` and
  `train.py` are untouched, since R3 reaches the landing through `edit_problems()` and R13 through
  a `.get` default.
- **The review's failure classes** (`.sdlc/REVIEW.md`):
  - *Git state read after the step that changed it*: the second reading comes before any write of
    the script's.
  - *A path compared as text*: both sides are `-z` git output.
  - *A new rule blind to a kind already there*: R13 and R14 name every round kind, including
    build, landing, answer and docs rounds, restarts and upgrades.
  - *A state an off-path end leaves*: the moved stop says how it clears.
  - *A commit that stages what the change didn't write*: the check finds that before the landing
    does.
- No invariant needs to change.

## Alternatives rejected

- **Extending `WATCHED` and `session_edits()` to the reviewers.** Sibling `agent` processes write
  `runs/unrun` and `runs/unrecorded` in the folder while a reviewer runs, and `decisions` can now
  run beside one. Each of those would read as the reviewer's edit. The folder is left out instead
  (R1), and the index reading still sees anything staged there.
- **A copy or `git worktree add` for each reviewer.** A copy is how the fault happened: its `.git`
  names the original. An extra worktree gives each reviewer an index of its own, but the reviewers
  must read the change's uncommitted work, which a new worktree doesn't have, and five worktrees a
  round cost more than two readings.
- **A folder the script extracts for every session** (intent's open question 3). It costs an
  extraction in every session, and most sessions never run the old code. The command in the
  prompt runs only when it's needed, and R9 proves it safe.
- **Putting things back by script.** A move can come from the person working in the worktree
  meanwhile, and a restore would throw that work away. The check names the undo, and the person
  runs it.
- **Changing `complete`.** `answer_round()` reads it to decide whether a short panel is enough, so
  a looser `complete` would let the security reviewer be left out (intent, *Constraints*).
- **Deriving "finished" with no record, from whether a later build round exists.** A restart from
  a stopped, half-reviewed round would then read that half round as finished and file its partial
  findings. A mark written only when a reading found the round complete never does.
- **Taking the records ledger's lock for `decisions.md`.** It isn't reentrant, and `tell` already
  takes it inside its write.
- **One lock file for each change.** Every change would leave a lock file in the git common dir
  for good. A hold lasts milliseconds, so one shared lock costs nothing in waiting.
- **The subtractions.** Running the reviewers one at a time would make blame exact, but it
  multiplies a round's wall time by the number of reviewers. Taking the shell from the reviewers
  would leave the behaviour reviewer unable to run anything. Making `decisions.md` append-only
  would change a format that every ledger reader, the person included, parses. Each costs more
  than a check, a lock and a mark.
- **Making a stash move a cause to stop.** The stash stack is shared across worktrees, so another
  change's stash would stop this run. It is recorded as a fact only (R2).

## Verification

- `uv run --group dev pytest -q tests/test_factory_edits.py tests/test_factory_decisions.py
  tests/test_factory_loop.py tests/test_factory_depth.py tests/test_prompts.py`: all pass,
  including the new tests named in R1–R16. Before the fix, commit the failing tests of R1, R10 and
  R12 first: each fails on the base branch's code.
- `uv run --group dev pytest -q -m portable`: passes, with R4's test marked `portable`.
- `factory.py accept <id>` runs `checks.md`'s sections *No unreachable floor case* and *The README
  names the new records*: each exits 0.
- `./check.sh`: green.
- The person's: in the next real factory run with parallel reviewers, check that no round stopped
  on a moved record that a reviewer's harmless command made by side effect (a lock file rewritten,
  a build output that isn't ignored). If one did, read its `RAN:` lines and decide whether that
  path should be ignored by the host.

