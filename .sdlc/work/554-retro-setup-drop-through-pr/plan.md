---
id: 554
slug: retro-setup-drop-through-pr
kind: plan
created: 2026-12-24
updated: 2026-12-24
---

# 554 — The retrospective and setup's commit go through a pull request, and a drop records on its issue · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

**Code**

- `scripts/run_records.py`: `RETRO_RECORD_LIFECYCLE` and `SETUP_RECORD_LIFECYCLE`, and
  `record_state()`, their one reader, which reads the same facts `release_state()` does.
- `scripts/closing.py`: `_RecordPr` and its steps, beside the release's: propose, replay, wait,
  finish, and the question. `_close_apart()` for the drop. `_push_change()` takes the two new
  branch shapes. Reused as they are: `_read_base()`, `_remote_tip()`, `_local_ahead()`,
  `_others_commits()`, `_no_rebase_merge()`, `_move_base()`, `_replayed()`, `_seen()`,
  `_commands_key()`, `_release_tracker()`'s checks, `_pr_tree()`'s own-index pattern, `_fitted()`,
  and the tracker's `propose()`, `proposal()` and `open_proposals()`. A `_RecordPr` says which
  record it is as `of`, never `kind`: everywhere in `closing.py`, `.kind` is a close's (`shipped`
  or `dropped`), which `tests/test_stage_lifecycle.py` reads as a stage.
- `scripts/sdlc.py`: `RECORDS`, `RECORD_BRANCH_RE`, `KEPT_REF`, `record_proposals()`,
  `kept_drops()`; `cmd_setup_commit()` and its CLI hand over to `closing`; `retrospectives()` gives
  `counted`; `_ended_on_base()`, `cmd_checkout()` and vet's `reworks:` check know a kept drop;
  `cmd_drop()`'s words; `status`, `setup_nudge()` and `readiness`.
- `scripts/retro.py`: `cmd_retro_commit()` hands over the same way; its CLI takes `--check` and
  `--approved`; the window's readers start from `counted`; `unmeasured` names PR-mode drops, read
  from the `cfg` it is given, as the retrospective's every other key, not from the base branch's
  commit, which would ask git again for what `load_config()` already asked.
- `.sdlc/function-heat.py`: its span starts from `Sdlc-Counted`. It and `retrospectives()` read
  the log by record (each opens with RS), never by line, and take `Sdlc-Counted` only when it is
  one token: a trailer value folded onto a second line, which any commit may carry, otherwise
  breaks every reader of the window (review round 1).
- `scripts/closing.py`'s `_tree_with()` keeps the mode the tree gives a path it rewrites, so a
  replay's renumbered id never turns an executable or a link into a plain file (review round 1).

**Skills**

- `skills/retro/SKILL.md`, `skills/retro/pull-request.md` (new)
- `skills/setup/SKILL.md`, `skills/setup/pull-request.md` (new)
- `skills/drop/SKILL.md`, `skills/close/SKILL.md`, `skills/close/pull-request.md`

**Docs**

- `docs/REFERENCE.md` (*Landing through a pull request*, *Its limits*, *After an update*,
  *Retrospectives*), `docs/PROCESS.md` (two lifecycle diagrams and the command map),
  `docs/CONTRIBUTING.md` (*The lifecycle tables*), `docs/FEATURES.md`, `AGENTS.md`.

**Tests**

- `tests/test_record_pull_request.py` (new), `tests/test_record_lifecycle.py` (new).
- `tests/test_pull_request.py`: the drops that expected a `Drop` commit in PR mode expect none.
- `tests/test_skills.py`, `tests/test_modules.py`, `tests/test_lifecycles.py`,
  `tests/test_function_heat.py`: their pinned lists.

## Work order

Each slice ends with its own tests green and the tree working.

1. **The window (R18, R19).** `Sdlc-Counted` read by `retrospectives()`, every range moved to it,
   and `function-heat.py`. Nothing writes the trailer yet, so today's behaviour holds.
2. **The tables, the record file and the branch shapes (R4, R7's file, R8).**
3. **A setup refresh through a pull request (R1, R2, R5, R6, R9 to R13, R16, R17).** The whole path
   for the kind with no register in it: check, propose, wait, replay, finish.
4. **A retrospective on the same path (R2, R3, R14, R15, R20),** with its register replayed by entry
   and `Sdlc-Counted` written.
5. **The drop (R21, R22, R23).**
6. **What is shown (R24).**
7. **Skills and docs (R25 to R27),** with `checks.md`.

## Tests

`TR` is `tests/test_record_pull_request.py`.

| Requirement | Proof |
|---|---|
| R1 | the existing retro, setup and archive tests unedited; TR: a local run leaves no record and runs no `ls-remote`, `fetch` or `gh` |
| R2, R3 | TR: a proposal per kind; two clones on one day |
| R4 | TR: the shapes taken and refused; `tests/test_skills.py::test_only_the_named_steps_push` |
| R5, R7 | TR: a run stopped at each step, and its rerun |
| R6 | TR: one case per refusal |
| R8 | `tests/test_record_lifecycle.py`, `tests/test_lifecycles.py` |
| R9, R10 | TR: `--check` writes nothing and its clause names all it must; each part of the key |
| R11, R12 | TR: a second record, a closed one, a branch somebody pushed to, the key flipped |
| R13 | TR: a clean replay, a conflict, a foreign commit |
| R14, R15 | TR: a taken id, an entry gone, another retrospective merged |
| R16, R17 | TR: the finish by rebase, and by squash for each kind |
| R18, R19 | TR: a change landed while one waits, two over one window; `tests/test_function_heat.py` |
| R20 | TR: a teammate's open pull request |
| R21, R22 | TR and `tests/test_pull_request.py`: the drop, a failed archive, a stop after each step |
| R23 | TR: `status`, `checkout`, `vet`, `retro` |
| R24 | TR: `status`, the hook's line, `readiness` |
| R25 | `tests/test_skills.py` |
| R26, R27 | `checks.md`: *Its limits*, *pr-check* |

The runs against a real GitHub repo and the paid cases are the person's, as the spec's Verification
says.

## Rollback

`git revert <sha>` covers the code, skills and docs. It doesn't cover:

- **A record still in flight** in a repo that used it. Its pull request stays open and
  `sdlc-records.json` stays in the git common dir. Merge the pull request and `git pull --ff-only`,
  or close it, then delete that file. The approved text is under `refs/sdlc/proposed/<branch>`:
  `git log refs/sdlc/proposed/<branch>`.
- **`Sdlc-Counted` lines already merged.** They stay in history and nothing reads them, so the next
  window would start at the retrospective's own commit and miss what landed while it waited.
- **A drop made in PR mode.** Its issue stays closed as not planned, and its commits stay under
  `refs/sdlc/dropped/<NNN-slug>`: `git branch <NNN-slug> refs/sdlc/dropped/<NNN-slug>` brings the
  branch back.
