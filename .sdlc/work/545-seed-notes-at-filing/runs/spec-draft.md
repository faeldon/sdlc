---
id: 545
slug: seed-notes-at-filing
kind: spec
created: 2026-12-23
updated: 2026-12-23
---

# 545 — Seed notes written when an idea or bug is filed · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

"Filed notes" are `.sdlc/reports/notes/<id>.md` in the main checkout. "The change's notes" are `.sdlc/reports/notes.md` in the change's own checkout, where 486 put them. "Joined" means the rule in *Design*. Test names are proposals; each `checks.md` section is written with the change.

Nits taken in: 2026-12-23-16

**Filing and retiring (`scripts/sdlc.py`)**

R1. `sdlc.py config` gives `work.notes`, the absolute path of the main checkout's `.sdlc/reports/notes`, the same from the main checkout and from a change's worktree, and creates nothing. Check: `test_config_names_the_filed_notes_folder`.

R2. `inbox-commit --notes <id>` (repeatable), once its commit is made, creates `.sdlc/reports/` with its `*` `.gitignore` and `notes/` under it in the main checkout. It reports `notes`: each id with the absolute path to write. An id this commit doesn't file is refused before anything is written. When git doesn't ignore the path, the commit stands, the path is null and the report says why. It works the same from a worktree. Check: `test_inbox_commit_names_where_the_notes_go`, with a case for each.

R3. `inbox-commit` without `--notes` creates no folder and reports no `notes` key, so triage, retro, ship and the landing file as they do today. Check: `test_inbox_commit_without_notes_is_as_before`.

R4. A retirement removes the retired entry's filed notes after its commit succeeds, and names it in `notes_removed`. A refused run, or a commit git refuses, leaves them. An `Update`, a retag included, leaves them byte for byte. A file that can't be removed is reported, never a refusal. Check: `test_a_retirement_removes_the_seeds_notes`, parametrized over the five cases.

R5. With filed notes present, the main checkout's `git status --porcelain --untracked-files=all` is what it was without them, a later `inbox-commit` isn't refused for them, and no commit holds them. Check: `test_filed_notes_never_dirty_the_checkout`.

**A change taking its seeds' notes by hand (`scripts/sdlc.py`)**

R6. `sdlc.py take-notes <NNN>` reads the ids on the change's `idea:` and `fixes:` lines, writes their filed notes, joined, to the change's notes, then removes the filed files. It reports the ids taken and the path. Notes already in the change's checkout are kept, with the filed ones joined after them. A rerun, one after a stop between the write and the removal included, changes no text. With nothing filed it writes nothing and exits 0. Check: `test_take_notes_moves_a_changes_filed_notes`, for one seed, a group, existing notes, a rerun and none.

R7. `take-notes` refuses, moving nothing, for an id that names no single open change, a dropped change, and a target git doesn't ignore. It is in neither `READ_ONLY` nor `ALLOW_RULES`. Check: `test_take_notes_refuses_and_is_never_preapproved`.

**When the change ends (`scripts/sdlc.py`, `scripts/closing.py`)**

R8. `sdlc.py drop` puts the change's notes back before it stamps the change. Each seed on its `idea:` and `fixes:` lines still in the register gets the whole text at its own filed path, joined after any already there. It reports the ids in `notes`. `drop --check` reports the same ids and writes nothing. A write that fails is a refusal, with nothing stamped or committed. A rerun changes no text. Check: `test_a_drop_puts_the_notes_back`.

R9. Close removes any filed notes left for a seed or bug the landed change's intent names, once the register no longer holds that entry, whether the change landed locally or through a pull request. A dropped change's are kept. A failure is a report key, never a failed close, and with none left the report is what it is today. Check: `test_close_removes_the_notes_of_what_it_retires`, for a local close, a pull request's finish, a drop and a removal that fails.

**The factory's seed path (`plugins/factory/scripts/factory.py`)**

R10. `factory.py seed <id> …` writes the group's filed notes, joined in the order given, to the seed folder's `notes.md`, and gives `notes` (path, whether it exists, lines). With none filed it writes no `notes.md`. The filed files stay as they are. Check: `test_seed_starts_from_the_filed_notes`, for one id, a group, a group where one id has none, and none.

R11. A second `seed` on the same group never overwrites a `notes.md` already in the folder, and `seed --discard` leaves the filed notes. Check: `test_seed_keeps_the_notes_it_has_and_discard_keeps_the_filed_ones`.

R12. `open-seed`, after moving the folder's notes to the change's worktree, removes the group's filed notes. A refused `open-seed` removes none, and a folder with no notes leaves the filed ones for close. Check: `test_open_seed_removes_the_filed_notes`.

**Who may read them**

R13. A `.sdlc/reports/notes/` folder holding files gives the board no seed card, and `run_records.seed_drafts()` returns what it did without it. Check: `test_filed_notes_are_no_seed_card`.

R14. Only the code this spec names touches the notes. `test_nothing_else_names_the_notes` is widened to `FILED_NOTES` and to the named functions of `sdlc.py`, `run_records.py`, `closing.py` and `factory.py`. It still fails when `board.py`, `retro.py`, a tracker, `landing.py`, `autopilot.py`, or any prompt or agent definition but the spec-writer's names them.

**The skills**

R15. `/sdlc:idea` and `/sdlc:bug` ask themselves, on each new entry, whether there is more than the entry says, by the three rows in *Design*, and draft the notes with their source line. A seed with nothing to add gets none. Check: `checks.md` *Filing drafts the notes*, which reads both skills for the three rows and both source lines.

R16. With notes, both skills show them whole beside the entry, the question says they are kept and where, and the preview holds them after the entry. With none, the question is today's, word for word. Each skill keeps one WAIT and two to four answers. Check: `test_every_wait_names_its_preview`, with `design notes` added to both skills' `PREVIEW_NAMES`, and the existing tests of the WAIT and its answers.

R17. Both skills write the notes only after the yes and after `inbox-commit --notes <id>` succeeded, with `Write`, at the path it reported, and write none where the path is null. A retirement's text says the entry's notes go with it. Check: `checks.md` *Notes follow the commit*.

R18. Both skills' entry shape asks for a title, two to four lines of what and why, a bug's way to see it, and the key lines, and sends the reasoning to the notes. No script refuses a longer entry. Check: `checks.md` *A short entry*.

R19. A bug in the plugin filed from a host gets no notes. A bug from a review report gets them only when the person discussed it. No other skill passes `--notes`. Check: `checks.md` *Who files notes*, which greps every skill.

R20. `/sdlc:intent` reads the filed notes of every id it takes, a batch's groups included, before drafting. It names them in the draft it shows, and runs `take-notes <NNN>` after writing the intent and before `sync`. Check: `checks.md` *Intent takes the notes*, and `test_every_command_a_skill_runs_has_a_rule` for the new rule.

R21. `/sdlc:spec` reads the change's notes when they exist, after the intent, treating a supervisor's reading as a proposal and not as the person's decision. Check: `checks.md` *Spec reads the notes*.

R22. `seed.md`'s design-notes step starts from the `notes.md` that `seed` wrote and adds what was discussed since. `/sdlc:drop` shows the seeds whose notes go back, and its preview names them. Check: `checks.md` *Build and drop say so*.

**Docs and the nit**

R23. `docs/REFERENCE.md` describes the filed notes, `work.notes`, `--notes` and `take-notes`. `docs/FEATURES.md` has an entry for the filed notes, and `docs/PROCESS.md` names `take-notes` among intent's calls. `AGENTS.md` and the factory README no longer say notes begin at build. Check: `checks.md` *Docs*, and `tests/test_feature_map.py`.

R24. `_scaffold_left()` skips lines inside a code fence, as `is_unfilled()` does. A spec whose fenced example quotes one of the template's prompt lines word for word has no gap, and the same line outside the fence is still one. Check: `test_a_fenced_prompt_line_is_no_gap`, for `spec.md` and `intent.md`.

## Design

**Where things live.** `scripts/run_records.py`, which both scripts already load, gains two paths and one pure function:

- `FILED_NOTES`, `.sdlc/reports/notes`.
- `CHANGE_NOTES`, `.sdlc/reports/notes.md`, moved from `factory.py`, which reads it through the module.
- `joined_notes(texts)`, the join.

The writes stay in the script that makes them. The filed folder is beside `seeds/`, never in it, because `seed_drafts()` reads each folder there as a draft.

**The join.** Texts are taken in order, each after a blank line, and a text already held whole in what is joined so far is skipped. One text comes out byte for byte. That one rule covers reasoning repeated across a group's seeds, a rerun of `take-notes`, and a group dropped and taken again.

**What the skills draft.**

| What came before filing | Notes |
|---|---|
| A discussion | What was decided and why, what was turned down and why, examples, and the person's words where they matter |
| Nothing, and the idea is obvious | None |
| Nothing, and the idea is clear but not trivial | The supervisor's reading of it |

Each file opens with a heading naming its id and title, then a source line. The source line is either `> From a discussion with the person on YYYY-MM-DD.` or `> The supervisor's reading, not discussed; shown in the filing question on YYYY-MM-DD.` It is in the file itself, so it survives a join and reaches the spec-writer.

Several seeds from one discussion each get notes that stand alone, with what they share repeated.

**Filing.** The order is the yes, the register edit, `inbox-commit --notes <id>`, then `Write` at the path it reports. The commit comes first because a host that has never used `.sdlc/reports/` has no `.gitignore` there. Notes written earlier would be an untracked file, which `inbox-commit` refuses. A stop between the two leaves an entry without notes, which is what every entry is today.

With notes, the idea question reads: `Append this idea to .sdlc/work/inbox.md as <id>, commit it as "File <id>" and keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it / no)`. The bug question and the report question take the same clause.

**Taking a seed.** There are three ways, and each ends with the filed file gone:

- **`/sdlc-factory:build`:** `seed` copies, so a `no` loses nothing. The supervisor adds to the copy, `start` hashes and shows it as today, and `open-seed` moves the copy and removes the filed files.
- **`/sdlc:intent`:** `take-notes` moves them. It reads the ids from the intent just written, not from its arguments, so the notes moved are always those of the seeds the change claims. `new` is untouched. A batch runs it once a change.
- **Autopilot:** it reads the entry alone, as now. The filed notes stay in the main checkout until close removes them (R9).

**Ending a change.** A dropped change's seed is open again as soon as `drop` stamps it, so the notes go back before the stamp, while a failure can still stop the run. The whole text goes to each seed, because later edits may have mixed a group's parts. The worktree's copy goes with the worktree.

Close's removal is one function in `closing.py`, called where `_run_close_steps()` calls `_step_tell_issues()`. That is after the lock is let go, on both the local and the pull request path.

**The nit.** `_scaffold_left()` toggles on `FENCE_RE` as `is_unfilled()` does. It is called for `intent.md` and `spec.md` alone, so `checks.md`, whose fence holds a real prompt, isn't affected.

**Boundaries.**

- **Always:** notes are shown before the yes, labelled by source, ignored by git, and removed when their seed is retired or its change lands.
- **Asks first:** filing, retiring, taking and dropping each keep the question they have. No new question is added.
- **Never:** notes are never committed, staged, pushed, mirrored to an issue or read by status, retro, the board or autopilot. An edit to an existing entry writes none.

## Contracts touched

- **486's "nothing but the spec path names the notes" changes, on purpose.** `test_nothing_else_names_the_notes` forbids every core script from naming them. This design needs `sdlc.py`, `run_records.py` and `closing.py` to, so the test becomes a list of allowed functions (R14). What it protects, that no other agent, board, retrospective or tracker reads them, stays enforced.
- **One WAIT for each writing skill, its preview holding what the yes writes.** The idea and bug questions gain a clause and their previews gain the notes. The approval now covers one more file, which this repo's process doc makes Tier 2. Nothing is written earlier than before.
- **"It writes one file, the inbox".** This sentence in both skills becomes false and is rewritten: one committed file, and one ignored one when there are notes.
- **`inbox-commit` is the only code that commits the register on its own.** Unchanged. It commits the register alone, never writes the notes' text, and removes only a retired entry's file, after the commit.
- **Notes are never committed (486).** Kept. Every write goes under the self-ignoring `.sdlc/reports/`, and R2 and R7 refuse a path git doesn't ignore.
- **Writes before a WAIT.** No new exception. `seed` already writes the seed folder before the build question, and its copy of the notes goes in that same folder. `AGENTS.md`'s sentence on it is updated.
- **Closing never loses work, and a failed cleanup is never a failed close.** The removal runs only once the entry is gone from the register, and reports a failure. `scripts/closing.py` is in `[review] sensitive`, so this change gets the deep review.
- **`run_records.py` is pure, with one definition of each name.** It gains paths and a text function, with no write and no subprocess. `CHANGE_NOTES` leaves `factory.py`, so no name is defined twice.
- **Narrow `allowed-tools`, and scripts through `uv`.** Intent gains one rule, for `take-notes`, written exactly as it runs. No bash block gains a branch.
- **Windows.** Every write names `encoding="utf-8"` and `newline="\n"`, and repo paths shown are POSIX. The script tests that need no shebang fake are marked `portable`.

## Alternatives rejected

- **Committing the notes, or an opt-in for private repos.** Every reader of a repo can fetch every pushed branch, and a pasted image stays in history. The person decided against it on 2026-12-23, team mode included.
- **Putting the reasoning in the entry (the subtraction: no new file).** Status, retro and autopilot's intent-writer read the entry, and a long one serves none of them. It is also public, and notes may hold what can't be.
- **Cutting the entry to a title and tags.** Notes die with the machine, and teammates and other machines only ever see the entry.
- **Notes for every seed.** An obvious seed's notes would repeat its entry.
- **Notes under `.sdlc/reports/seeds/`.** The board would show each as a factory draft.
- **One shared file named by several seeds.** Retiring or building one seed would have to know about the others. Repeated text costs less.
- **The skill removing or moving notes itself.** It would need `rm` and `mv` rules and the main checkout's path, and a stop would leave the job half done. The script already knows which entries it retired.
- **`sdlc.py new` moving the notes.** `new` runs before the intent says which seeds the change takes, and it hands out numbers, so it should gain no other job.
- **Copying and leaving the filed file until close.** A drop would then need nothing, but there would be two copies, and a correction in the worktree would be lost when the seed returned.
- **Sweeping every notes file whose id isn't in the register.** It is simpler than R9, but a register read at the wrong moment would delete text that exists nowhere else. Each removal here names its id.
- **Notes from triage, retro or a landing.** Each has its own record, and none comes from a conversation with the person.
- **A grilling for an unclear idea, and splitting one idea into several seeds.** That is seed 2026-12-23-13, which follows this one.

## Verification

- `./check.sh` exits 0: ruff, the formatter check, pytest and `claude plugin validate --strict`.
- `uv run --group dev pytest tests/test_bugs.py tests/test_factory_seed.py tests/test_skills.py tests/test_output_checks.py tests/test_feature_map.py -q` passes. Run it first, since most of the new tests are there.
- `sdlc.py accept <NNN>` runs the `checks.md` sections named above, and each exits 0.

Only a person can do these, and no requirement rests on them:

- `sdlc.py run-cases` for the changed skills, a paid run. The `idea` case matters most, since its question and preview change.
- By hand, in a session started with `claude --plugin-dir` on the worktree: discuss an idea, file it, and see the notes in the question. Then check that `git status` is clean, and that `/sdlc:intent <id>` leaves the notes in the new worktree and removes the filed file.

