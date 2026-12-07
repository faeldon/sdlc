---
id: 291
slug: hold-until-dependencies-land
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 291 — Build can open a change and hold it until what it depends on lands · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code: `start` (`cmd_start()`, `cmd_seed_start()` in
`plugins/factory/scripts/factory.py`) never reads `depends_on:` today. `ready()`'s `overlaps` compares
only changes at `stage: test`. Autopilot's `deps_met()` waits on a `Close` commit through
`factory.closes()`. A change at `stage: plan`/`design` shows on the board by `column()` and
`next_step` in `scripts/board.py`, and that step names `/sdlc:spec` or "plan mode" today, never the
factory. A seed's `open-seed` copies the draft's own `depends_on:` and nothing more.

Every test named below goes in `tests/test_factory.py` unless another file is named.

1. R1. **`start` reads `depends_on:`.** For a change and for a seed's draft, `start` gives
   `waits_on`: one `{change, why}` for each id on `depends_on:` that names an open change (a
   worktree whose branch `names_change()` matches, its intent not at `stage: dropped`) with no
   `Close <name>` commit on the base branch's first-parent line (`closes()`). Its `why` is
   `depends_on`. An id that names a closed change is met and left out. An id that names a dropped
   change, or no open or closed change, is a `warnings` line naming it, never a wait. The ids are
   matched by `names_change()`, never by prefix. Test: `test_start_reports_what_a_change_waits_on`,
   with one fixture for each of open, shipped-not-closed, closed, dropped and unknown.
2. R2. **`start` proposes dependencies.** `start` reads the paths named in the change's `intent.md`
   and its spec (`spec.md`, or `runs/spec-draft.md` while `spec.md` is the scaffold). For a seed it
   reads the draft `intent.md` and the spec draft. A named path is a backticked span or a bare token
   holding a `/` or a file extension, kept when the base branch's tracked files hold it, or hold a
   path under it (a directory). A token with no `/` is kept only when exactly one tracked path has
   it as its basename. The change folders are never kept. Each open change (as R1 defines it) whose
   `_changed_paths()` holds a named path, or a path under a named directory, joins `waits_on` with
   `why` `edits <path>, …` (both reasons when it is on `depends_on:` too). Never proposed: the change
   itself, a dropped change, or an open change whose own `depends_on:` names this one, since a hold
   on it would be a cycle. Test: `test_start_proposes_an_open_change_whose_diff_touches_a_named_path`
   (a draft naming `factory.py`, unique by basename, and an open worktree editing it), with cases for
   a basename two tracked files share (none proposed) and for the cycle (none proposed).
3. R3. **The hold comes first in the question, in four answers at most.** With `waits_on` non-empty,
   on a seed or on a change at a fresh start (`(1, plan)`, `(2, plan)`, `(2, design)`, with no
   `restart`, `upgraded` or `reask`), `start` gives `hold`: `on` (the waited-on changes' numbers,
   in order) and `answer`, the literal `yes, hold until <a, b and c> land`. Its `question` opens by
   naming each change it waits on, with its `why`, and saying that the hold sets `depends_on:` and
   starts no agent. A seed's question also says the hold still opens the change (number, worktree,
   issue, setup, and a Tier 2's spec). Then comes the usual question, and its answers are, in order:
   - a change without a spec draft: `yes, hold until … land / yes / change the reviewers or rounds / no`
   - a change with a spec draft: `yes, hold until … land / yes / revise a requirement / change the reviewers or rounds`
   - a Tier 2 seed: `yes, hold until … land / yes / edit the intent / revise a requirement`
   - a Tier 1 seed: `yes, hold until … land / yes / edit the intent / change the tier`

   Each answer the cut leaves out is named in `hold`'s `typed`, still taken when typed. A `no` left
   out stays a dismissed dialog or a typed no. Test:
   `test_a_held_question_puts_the_hold_first_in_four_answers_at_most`, run on all four forms.
4. R4. **Nothing changes when nothing waits.** With `waits_on` empty, and on a `restart`, an
   `upgraded` run, a `reask` or a rerun at `stage: build`, `start` gives no `hold`, and its
   `question` and `preview` are byte for byte what they are today for the same fixture.
   `waits_on` is still reported. Test: `test_nothing_waiting_leaves_the_question_as_it_was`.
5. R5. **The preview names the wait.** With a `hold`, `start`'s `preview` (the change's
   `build_preview()` and the seed's `seed_preview()`) opens with one `Waits on: <change> (<why>)`
   line for each, and is still cut to `PREVIEW_LINES`. Test: `test_the_preview_names_each_wait`.
6. R6. **`factory.py hold <NNN> --on <n>[,<n>…]`** is a new command, run only after the yes. It sets
   the change's `intent.md` `depends_on:` to the union of its ids and `--on`'s, as bare numbers in
   ascending order (`[288, 290]`). It edits that line in place, or adds one before the closing
   `---`, and leaves every other byte as it was, never going through YAML. It writes
   `runs/held.md` with the ids and a UTC stamp. It runs no agent, no host command and no git write,
   and moves no `stage:`. A rerun with the same ids gives the same files. Test:
   `test_hold_writes_depends_on_in_place_and_starts_nothing`. It asserts that `id: 001` and the
   other frontmatter lines keep their bytes, that no `runs/*.sessions` file appears, and that
   `stage:` is unchanged.
7. R7. **`hold` refuses rather than guess**, writing nothing, in each of these cases:
   - under a live autopilot run (`autopilot_running()`)
   - for no such change
   - for a tier and stage outside `(1, plan)`, `(2, plan)` and `(2, design)`
   - for an empty `--on`
   - for an id naming the change itself
   - for an id that R1 wouldn't wait on now (closed, dropped or unknown), naming it and saying
     `run start <NNN> again`

   Test: `test_hold_refuses`, run once for each case.
8. R8. **A held seed opens with `depends_on:` and no builder.** `open-seed`, then (for a Tier 2)
   `write-spec` and `stage design`, then `hold`, leaves the change at `stage: plan` (Tier 1) or
   `design` (Tier 2), with `depends_on:` naming the hold, `runs/held.md` present and no builder
   session recorded. `open-seed` itself is unchanged. Test, in `tests/test_factory_seed.py`:
   `test_a_held_seed_opens_with_depends_on_and_no_builder_run`.
9. R9. **The build is offered once the wait is over.** `start` on a held change gives the hold first
   while what it waits on is open. Once each has a `Close` commit on the base branch it gives no
   `waits_on`, no `hold` and today's question. Test:
   `test_start_offers_the_build_once_what_it_waits_on_closed`.
10. R10. **Core reads the wait with one rule.** A pure `waiting_on(rec, open_changes)` in
    `scripts/sdlc.py` gives the ids on a change's `depends_on:` that name an open change (a record
    in `status`'s open or ready-to-close lists, not `dropped`), matched by `names_change()`. Its
    reading of a fixture set (open, shipped not closed, closed, dropped, unknown) is the same as R1's
    in `factory.py`. Test, in `tests/test_modules.py`: `test_core_and_factory_agree_on_what_waits`.
11. R11. **The held record is shared by name.** `factory_records.py` gets `HELD` (`runs/held.md`) and
    `held(folder)`, a copy of `factory.py`'s `HELD` name and reader, pinned in
    `tests/test_modules.py` (`test_the_held_record_is_one_name`). No other core file names the path.
12. R12. **`status` shows the wait.** An open change whose `waiting_on()` is non-empty gets
    `  · waits on 288, 290` on its line. A held change (`held()`, at `plan` or `design`) also gets a
    `→` line: `→ waits on 288, 290 to land, then /sdlc-factory:build NNN` while it waits, and
    `→ /sdlc-factory:build NNN` once nothing does. Its section stays the one `column()` gives
    (Planned or Designing): a hold is never a need in `needs_of()`. Test, in `tests/test_sdlc.py`:
    `test_status_names_what_a_held_change_waits_on`, with a case for each of those states.
13. R13. **The board shows the wait.** A card carries `waits_on` (from `waiting_on()`) and `held`.
    The card's next step for a held change at `plan` or `design` is
    `waits on <ids> to land, then /sdlc-factory:build NNN` while it waits, and
    `/sdlc-factory:build NNN` once it doesn't. Its column is unchanged, and the page builds the line
    with `textContent`. Test, in `tests/test_board.py`: `test_a_held_card_names_its_wait_then_the_build`.
14. R14. **The build skill runs the hold.** `plugins/factory/skills/build/SKILL.md` has the rule
    `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold *)` and a bash block
    that uses it. It treats the hold's `answer`, chosen or typed, as the hold and never as a
    `yes, <words>` direction. On it, the skill runs, in order: for a seed, `open-seed`; for a spec
    draft, `write-spec` and `stage <NNN> design`; then `hold <NNN> --on <hold.on>`. It starts no
    agent after that. Its one WAIT heading and its dialog rules stand. Check: `tests/test_skills.py`,
    unchanged, passes.

## Design

**What `start` reads (R1, R2, R9).** `factory.py` gets `waits_on(root, deps, me, named)`. It lists
the open changes once: each `worktrees(root)` branch that matches `DIR_RE`, has an `intent.md` and
is not at `stage: dropped`. It reads the `Close` names once from `closes(root, base)`. Each id on
`depends_on:` (read as text, as `ready()` reads it) waits while it names an open change with no
`Close`. Then, for each other open change, `_changed_paths(tree, base)` is compared with `named`,
the output of a new `named_paths(root, texts)`. That function matches tokens against
`git ls-files` at the base branch, by full path, by directory prefix, or by a unique basename, and
drops `work_rel()` paths. Each overlap adds `edits <paths>` to that change's `why`. An open change
whose own `depends_on:` names `me` is skipped, and a seed has no `me`. `cmd_start()` and
`cmd_seed_start()` both call it and put the result in their output.

**The question (R3–R5).** `build_question()` and `seed_question()` take an optional `hold`. A new
`hold_clause(hold, seed)` words the opening ("NNN-slug waits on 288-a (its depends_on) and 290-b
(edits plugins/factory/scripts/factory.py), not yet closed: hold sets them on its depends_on: and
starts no agent;"). A new `hold_answers(base_answers, answer)` puts the hold first and `yes` second,
keeps the base answers in their order, and cuts to four, returning the cut ones as `typed`. With no
`hold`, neither function is called, so R4's byte-for-byte check holds. The preview gets the
`Waits on:` lines before its current first line. `start` stays read-only for a change. A seed's
`start` still writes only `shown`, whose hashes don't cover the hold: `hold` checks the ids again
itself (R7), so a list that went stale between the question and the yes is refused rather than
written.

**The hold (R6–R8).** `cmd_hold()` edits the `depends_on:` line as `seeded_intent()` edits
frontmatter, line by line, and writes `runs/held.md` with `newline="\n"`. Running it after
`write-spec` and `stage design` leaves a Tier 2 at `design`, which `STARTS["build"]` already
accepts with `spec` false. So the later `/sdlc-factory:build NNN` asks the plain question and goes
straight to `stage build`. A Tier 1 stays at `plan`. `open-seed` is not changed: it copies the
draft's `depends_on:` as today, and `hold` adds to it. The hold doesn't sync the issue; GitHub's
blocked-by links follow at the next `sync` (ship's).

**Core (R10–R13).** `waiting_on()` lives beside `needs_of()` and `column()`, and reads only what
it's given. `cmd_status` calls it with the ids of `a["open"]` and `a["ready"]` (dropped left out),
and the board with its cards' records, so the two can't disagree. `held` is
`factory_records.held(folder)`, read only at `plan` and `design`. `needs_of()` and `column()` are
not touched. `_change_lines` adds the mark and the `→` line, and `board.py`'s next-step function
gets one branch before the stage fallbacks.

**Docs.** The build skill's *A seed* section and Step 2/3 get the hold, and the factory README's
command table and record list get `hold` and `runs/held.md`. `docs/REFERENCE.md`'s board and status
text gets the wait line, and `docs/PROCESS.md`'s `/sdlc-factory:build` node gets `hold` in its
`calls:` list.

## Contracts touched

- **Writes before a WAIT.** `hold` runs only after the yes. A change's `start` stays read-only, and
  a seed's `start` writes only `shown`, as today. No new exception is added.
- **Skills: one WAIT, a dialog of 2–4 answers, a preview on each yes, an exact `Bash(...)` rule.**
  R3 keeps every form to four answers, and the hold's answer starts with `yes`, so metrics read it
  as an approval. It carries the same preview as `yes`. R14 adds the rule written exactly as the
  skill runs it.
- **Frontmatter edited in place, never through YAML** (`stamp_shipped`'s rule; REVIEW.md, *Frontmatter
  round-tripped*). R6 edits the one line and its test pins `id: 001`.
- **Ids matched by `names_change()`** (REVIEW.md, *An id matched by string*). R1 and R10 never match
  by prefix or `[:3]`.
- **`factory.py` never imports `sdlc.py`, and core's copies of a run's records live in
  `factory_records.py` alone.** `runs/held.md` is named in `factory_records.py` and pinned (R11). The
  shared waiting rule is two copies pinned by one fixture test (R10).
- **`factory.py agent` is the one place the factory runs `claude`, and `gate`/`check`/`open-seed` the
  only places it runs a host command.** `hold` runs neither (R6).
- **Autopilot's calls are its own.** `hold` is refused under a live run (R7). `autopilot.py`
  (`[review] sensitive`) is not touched, and its `deps_met()` keeps its own reading.
- **The board writes nothing and builds nodes with `textContent`.** R13 only reads.
- **`needs_of()` is the one place what a change needs lives.** A hold is not a need (R12), so no
  column moves for any existing change.
- **Windows.** `write_text(..., newline="\n")`, and paths from git compared as `-z`/POSIX text on
  both sides (`_changed_paths()` already reads `-z`; `named_paths()` reads `ls-files -z`).
- No invariant needs to change.

## Alternatives rejected

- **A new `held` stage.** `STAGES`, `vet`, `column()`, metrics and every tracker read stages, and a
  hold is a stage's state, not a new one. `depends_on:` plus `runs/held.md` say the same thing with
  nothing new to vet.
- **Refusing `start` while a dependency is open**, as autopilot does. The person may know a wait
  isn't needed, so the build stays an answer, second to the hold.
- **Reusing `ready()`'s `overlaps`.** It reads only changes at `stage: test`, while the call in the
  intent was about changes still building. R2 reads every open change through the same
  `_changed_paths()`.
- **Calling autopilot's `deps_met()`.** It reads autopilot's run state (seeds opened in the run), and
  `autopilot.py` is a sensitive path, so it wasn't worth touching for a reading three lines long.
- **Writing the hold into the seed's draft before `shown`.** It would tie the hold to the hashes and
  to `open-seed`. A separate post-yes `hold` checks the ids when it writes, and serves a change and a
  seed alike.
- **A fifth dialog answer.** `AskUserQuestion` takes four, and the skills' test pins 2–4. R3 cuts
  one and keeps it as a typed answer.
- **Making a held change whose wait is over a "Needs you" item.** That would put a new rule in
  `needs_of()` and move columns. The `→ /sdlc-factory:build NNN` line says it without that (see
  the open questions).
- **Matching every basename.** `SKILL.md` and `README.md` repeat across the tree and would propose
  every open change. A basename counts only when it is unique.

## Verification

- `./check.sh`: ruff, the format check, the full pytest run and `claude plugin validate --strict`,
  all green.
- `uv run --group dev pytest -q -n auto tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_board.py tests/test_sdlc.py tests/test_skills.py`:
  every test R1–R14 names passes.
- `uv run --group dev pytest -q -m portable`: green. The hold writes and `named_paths()` run on
  Windows too.
- The person's checks:
  - Run `/sdlc-factory:build <register id>` on a seed whose draft names a file an open change edits.
    Healthy: the dialog's first option is `yes, hold until NNN land`, the question names why, and
    choosing it opens the change with no `builder started` line.
  - Then `/sdlc:status` and the board. Healthy: the change sits in Planned or Designing with
    `waits on NNN`. Once that change closes, the line becomes `→ /sdlc-factory:build NNN`.
  - The build skill's cases (`sdlc.py run-cases`), if the person chooses to spend on them.

