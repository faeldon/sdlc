---
id: 245
slug: board-shows-what-runs
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 245 — The board shows what is running, and only what needs you under Needs you · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

Three parts, in the order the plan should build them: A, the stale `sdlc.py` (bug 2026-11-22-37);
B, the ship marker (idea 2026-12-04-8); C, the autopilot band (idea 2026-11-21-34). Each part
lands green on its own.

**A. A changed `sdlc.py` never leaves the board running mismatched code**

1. R1. When any `*.py` directly in the plugin's `scripts/` changes on disk (a signature of their
   mtimes, not `board.py`'s alone), the next request loads a fresh `sdlc.py` by path, and a fresh
   `board.py` through that module's own `_load_board()`, so the two are bound to each other. It
   then answers with that pair. `test_a_changed_sdlc_py_is_reloaded_with_the_board`
   (`tests/test_board.py`) works in a copy of `scripts/`: it adds a function to `sdlc.py` and a
   call to it in `board.py`'s `state()`, then asserts that `/state.json`'s cards have no problem
   and that the new field is there. It fails today with `'_Names' object has no attribute …`.
2. R2. When the fresh `sdlc.py` or `board.py` won't load, the board keeps the pair it had, unmixed,
   and `/state.json`'s `reload_error` names the file and the error and says to restart the board.
   `test_an_sdlc_py_that_wont_load_keeps_the_old_pair_and_says_restart` breaks `sdlc.py` in the
   copy and asserts that `reload_error` holds `restart` and that no card gains a problem. The
   existing `test_a_board_that_wont_reload_says_so_on_the_page` still passes.

**B. A ship run by hand shows as shipping, and Needs you only while its question is open**

3. R3. `sdlc.py base`, `resolve` (start, `--continue` and `--abort`), `preflight` (plain,
   `--question` and `--preview`), `accept` and `findings` each take `--shipping`. With it, each
   writes the change's ship marker, `sdlc-ship.<NNN-slug>.json` in the git common dir
   (`SHIP_MARKER`), as `{"change", "step", "since"}`. `step` is `rebase` for `base` and `resolve`,
   `gate` for plain `preflight` and `accept`, `review` for `findings`, and `asking` for `preflight
   --question` or `--preview`. Without the flag none of them writes a marker, so the factory's
   `fresh`, its landing's `preflight`, `base` and `resolve`, and autopilot's `accept` write none.
   Checked by `test_ship_steps_write_their_marker_only_when_shipping`, parametrised over every
   command and mode.
4. R4. Writing a marker never dirties a checkout and never changes its step. The file is written
   through a temp file and `os.replace`, with `newline="\n"`, and an `OSError` is swallowed, as
   `_write_ci_cache()` does. Each command's JSON output and exit code are the same with and without
   `--shipping`. `test_the_ship_marker_dirties_nothing_and_changes_no_output` asserts
   `git status --porcelain` is empty in the main checkout and in the change's worktree after each
   command, and that the outputs match. Marked `portable`.
5. R5. `sdlc.py ship` removes the change's marker once it has stamped the folder `shipped`.
   Checked by `test_ship_removes_the_ship_marker`.
6. R6. `shipping_of(home, change, stage, now)` in `sdlc.py` reads the marker. It returns
   `{"step", "since"}`, or None in each of these cases:
   - the file is missing or won't read as JSON
   - its `change` isn't this one (compared with `names_change()`)
   - its `step` isn't one of the four
   - the stage is `shipped` or `dropped`
   - `since` is `SHIP_STALE` (3 hours) old or more, or dated ahead of now

   Checked by `test_a_stale_or_finished_ship_marker_reads_as_none`, parametrised over each case.
7. R7. `needs_of()` reads a `shipping` field. While it holds a step other than `asking`, the change
   needs nothing but its problems. At `asking`, it needs its problems and `answer ship's question`.
   No other rule adds a need while a ship is under way: not the escalation's, a stop's, a land
   stop's or `approve its spec`. `test_a_ship_under_way_needs_nothing_but_its_question` uses a
   factory change at `test` with `DECISION: ESCALATE` and no ledger line:
   - with no marker, it needs `read the escalation`
   - with `gate`, it needs nothing
   - with `asking`, it needs exactly `answer ship's question`
   - with a problem as well, `fix: …` still comes first
8. R8. `column()` puts a change with a live `shipping` under `landing`, unless it has problems or
   needs. So it sits under Landing while ship works and under Needs you only at `asking`. The board
   (`_entry()`) and `status` (its open-change loop) both set `shipping` through `shipping_of()`,
   and `status` adds `· shipping: <step>` to that change's line.
   `test_a_ship_under_way_sits_under_landing` covers both columns. An extended
   `test_status_places_each_change_under_its_board_column` asserts that `status` and the board
   agree for a marked change.
9. R9. A card with a live `shipping` carries the field. `next_action()` names it right after a
   stopped rebase and a problem and before every other state, in one of two forms:
   - `ship is at <step>: wait for it, or /sdlc:ship <id> if its session ended`
   - at `asking`: `answer ship's question in the session running /sdlc:ship <id> (rerun it if that
     session ended)`

   `PRECEDENCE` and `BOTH` in `tests/test_board.py` gain the pairs. The page shows `shipping:
   <step>` on the card through `textContent`, and only from `c.shipping`
   (`test_the_page_says_shipping_only_from_the_marker`, a static read of `board.html`). Landing's
   subtitle in `COLUMNS` becomes `being shipped, or committed and on its way to the base`.
10. R10. Ship passes `--shipping` on every call it makes to `base`, `resolve`, `preflight`,
    `accept` and `findings`, in `SKILL.md` and its side files (`conflict.md` included). After an
    answer to Step 5 that fixes, and before Step 6's fixes, it runs `preflight <NNN> --shipping`
    before it edits anything, so the card leaves `asking`.
    `test_ship_marks_every_step` (`tests/test_skills.py`) asserts that every such command in
    `skills/ship/*.md` carries `--shipping`. The existing rule tests still pass:
    `Bash(... preflight *)` and its siblings cover the flag, and `accept` still has no rule.

**C. The board shows an autopilot run**

11. R11. `state()` carries `autopilot`, which is None while the git common dir has no
    `sdlc-factory-autopilot.json` (`AUTOPILOT_STATE`). The state file and
    `sdlc-factory-autopilot-run.lock` (`AUTOPILOT_RUN_LOCK`) are each opened read-only and never
    created, and the lock is tried only when the state file exists, once per read. Checked by
    `test_reading_autopilot_creates_nothing_and_holds_nothing` and
    `test_no_autopilot_state_no_lock_probe`, built on the train tests' `_hold_run_lock` pattern.
12. R12. While another process holds the run lock, `autopilot` is `{"running": true, …}` and
    holds:
    - the run's `id` and `started`
    - hours used and hours left, against `bounds.hours`
    - `usd` against `bounds.usd`
    - review debt and change risk, each as `spent` and `limit`
    - the wave under way (`len(waves)`)
    - counts of the changes it `opened` (all of `changes`), `built` (place `ready` or `landed`),
      `landed`, and `parked` (place `building` with a `retry`, the field `_retry_in()` reads)
    - `calls`, the number of autopilot calls waiting for the person's review

    `test_a_running_autopilot_fills_the_band` checks each field on a fixture state while the lock
    is held.
13. R13. The band's figures are autopilot's own:
    - debt and risk are copies of `review_debt()` and `change_risk()` in
      `scripts/factory_records.py`, under those names
    - `usd` is `factory_records.cost()` over the run's report folder and each opened change's
      folder, as `run_usd()` sums them
    - `AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK` and `REPORTS` are copies under `factory.py`'s names

    `test_the_bands_figures_are_autopilots` compares each against `autopilot.py`'s own on the same
    states. The existing `test_every_shared_name_is_the_factorys` pins the names.
14. R14. With the lock free:
    - a state with `ended` gives `{"running": false, "ended": {"at", "reason"}, "summary":
      ".sdlc/reports/autopilot/<id>/summary.md"}`, for `AUTOPILOT_ENDED_SHOWN` (24 hours) after
      `ended.at`, then None
    - a state without `ended` gives `{"running": false, "interrupted": true}`

    Checked by `test_an_ended_or_interrupted_run_says_so`.
15. R15. A state file that won't parse, or lacks a field the band reads, gives `autopilot:
    {"problem": "<what>"}`, never a crash and never a card's problem.
    `test_an_unreadable_autopilot_state_is_the_bands_problem` covers each case.
16. R16. A fourth GET route, `/autopilot?file=escalations|summary`, serves
    `<main>/.sdlc/reports/autopilot/<id>/<file>.md` for the state's own `id`, and only when that id
    matches `^\d{8}T\d{6}Z$`. Any other `file`, a missing file, a missing state or an id like
    `../x` is a 404, and every method but GET is still refused.
    `test_the_autopilot_route_serves_only_its_two_files` covers each case.
17. R17. The page draws a red border and a band at the top only while `st.autopilot.running`. It
    shows the band without the border for an ended or interrupted run, and a quiet line for a
    `problem`. It links the calls count to `/autopilot?file=escalations` and an ended run to
    `/autopilot?file=summary`. Every node is built with `textContent`.
    `test_the_band_shows_only_from_state_autopilot` is a static read of `board.html`, in the style
    of `test_the_page_says_unattended_only_from_the_lock`.
18. R18. Each card carries `opened_by` from `load_change()`. The page puts a small `autopilot` mark
    on a card only when `c.opened_by === "autopilot"`, through `textContent`.
    `test_a_card_autopilot_opened_carries_its_mark` covers the state field, plus a static page
    check.

**The policy doc**

19. R19. `AGENTS.md` names `SHIP_MARKER` beside `UPDATE_CACHE` and `CI_CACHE` among the writes
    made with no WAIT. Its factory paragraph names autopilot's state, its run lock and the run's
    report folder among what core reads.
    `test_agents_md_names_every_state_write_and_factory_read` (`tests/test_modules.py`) asserts
    each name appears in `AGENTS.md`.

## Design

**A. Reloading the pair (`board.py`'s `_Live`).** `_Live` watches a signature: the sorted
`(name, mtime_ns)` of `PLUGIN_DIR/scripts/*.py`. That covers `sdlc.py`, `board.py` and every module
`sdlc.py` loads at import (`factory_records.py`, `metrics.py`, `retro.py`, `closing.py`). When it
changes, `_Live` loads `sdlc.py` by path under a fresh module name, as the tests load it, with
`importlib.util.spec_from_file_location` and no entry in `sys.modules`. It then calls that module's
own `_load_board()`, which binds the fresh `board.py` to a live view of the fresh `sdlc.py`'s
globals. The route it keeps is that board's `route`.

A failure at either step keeps the old pair. `reload_error` then reads `<file> changed but won't
load (<type>: <msg>): the board serves the code it had; restart the board to pick it up`. The
board serves the old pair whole, never half of each, so no card errors from a mismatch.

The intent asked whether a reload also reloads `closing.py` and the other modules. It does: the
fresh `sdlc.py` loads its own fresh copies, bound to it, and the old module and its copies are
untouched. The board calls nothing in `closing.py`, and no module shares state across those copies.
A dependency that `sdlc.py`'s PEP 723 block adds but the running interpreter lacks is a load
failure, which is the "restart" case R2 handles. A host's installed copy never changes in place
(each version has its own cache folder), so this only matters for a clone read in place, which is
where the bug was seen. The handler, the Host check and `_Server` stay the first module's, so
`route(root, path, notice)` is still the contract.

**B. The ship marker.** It is state, like the CI cache. It lives in the git common dir
(`_ledger_dir()`), one file per change, so two ships in two worktrees never race on a file:
`SHIP_MARKER = "sdlc-ship.{change}.json"`. `_write_ship_marker(root, change, step)` is called by
each command in R3 once it has resolved its change and only when `--shipping` was passed. Errors
are swallowed, so a missing common dir or a read-only disk never fails a step.
`sdlc.py ship` unlinks it (`missing_ok`) after stamping. A marker left behind by an interrupted
ship stops counting by itself: after `SHIP_STALE` it reads as None, and the card falls back to its
own rules. A dropped or shipped change's marker is ignored, so close never has to touch it.
`closing.py` is unchanged.

The steps follow ship's own order:

| Ship's step | Command | Marker |
| --- | --- | --- |
| Step 0, rebase | `base --shipping`, and `conflict.md`'s `resolve --shipping` | `rebase` |
| Step 0's end, entering Step 1 | `preflight --shipping` | `gate` |
| Step 1, acceptance checks | `accept --shipping` | `gate` |
| Step 4, reading the findings back | `findings --shipping` | `review` |
| Step 5 | `preflight --question --shipping` and `--preview --shipping` | `asking` |
| A fix answer, before editing | `preflight --shipping` | `gate` |

Ship runs the host's `commands.check` itself, not through a script, so `gate` is entered at
`preflight`. Step 3's first review runs under `gate` because no script step starts it. Every later
review round runs under `review`, since `findings` runs after each one. The card says less than
ship knows, but never something false about whose turn it is, and that is the distinction the
intent cares about.

`shipping_of()` lives in `sdlc.py`, beside `mend_running()`. Both the board's `_entry()` and
`status`'s open-change loop call it with the same `now`, put the result in `shipping`, and leave
the rules to `needs_of()` and `column()`. Those two still read nothing themselves.

- **`needs_of()`:** right after the problems, a live `shipping` returns problems plus, at
  `asking` only, `answer ship's question`.
- **`column()`:** problems or needs still go to Needs you first. Next, a live `shipping` joins
  `shipped`, `dropped` and `in_flight` under Landing.

The factory's landing is already under Landing before its commit, so a ship by hand under way sits
with it, and the subtitle now says so.

**C. The autopilot band (`board.py`'s `autopilot_band(home, now)`).** It finds the git common dir
as `train_run_held()` does and reads `AUTOPILOT_STATE`'s text if the file exists. It parses the
text with `factory_records.autopilot_state(text)` (JSON, a dict, the fields the band reads, else a
problem). Only then does it try the run lock. `train_run_held()` becomes a call to a shared
`_lock_held(home, name)`, with `AUTOPILOT_RUN_LOCK` beside `TRAIN_RUN_LOCK`.

Figures:
- **Hours:** from `started` and `bounds.hours`, against the request's `now`.
- **Dollars:** the sum of `factory_records.cost()` over
  `<main>/<REPORTS>/autopilot/<id>` and each `changes[*]` folder
  (`<worktree>/<sdlc.work_rel(worktree)>/<name>`, skipped when it's gone, as `run_usd()` skips it).
- **Budgets:** debt and risk from the `review_debt()` and `change_risk()` copies, which read only
  `calls`, `changes` and `config`.

Counts are as R12 defines them. `summary` is repo-relative (`as_posix()`).

The route in R16 resolves the run folder from the state's `id` only after the regex check, and
serves bytes as `text/plain` with the headers every answer has. The page adds `body.autopilot`, a
CSS class for the red border, and a `#autopilot` band above the columns. Both are filled by the
render function that already builds the status line, from `st.autopilot` alone. `opened_by` joins
the card's fields from `rec`.

**Edge cases the requirements name:**
- a marker for another change, or past `SHIP_STALE` (R6)
- a ship at `asking` with a problem: the problem comes first (R7)
- a state file without `ended` whose lock is free, meaning the loop died (R14)
- a crafted state `id` (R16)
- a fresh `sdlc.py` that won't load (R2)
- no state and no train: no lock is tried (R11)

## Contracts touched

- **The board writes nothing, serves `127.0.0.1` alone, and opens locks read-only (AGENTS.md, *The
  board*).** The band only reads: the state file is read and the lock opened `O_RDONLY`, never
  created, and tried only when the state file exists (R11). The new route is a GET on the same
  handler, behind the same Host check, serving two fixed names under one checked id (R16).
  `board.py`'s docstring says "three GET routes" and becomes four. The ship marker is written by
  `sdlc.py`'s ship steps, never by the board.
- **The page builds every node with `textContent`.** The band, the `shipping:` line and the mark
  all do (R9, R17, R18).
- **WRITES WITH NO WAIT: THIS NEEDS A POLICY EDIT.** AGENTS.md's *Updates* paragraph names
  `UPDATE_CACHE` and `CI_CACHE` as "the two writes made with no WAIT outside the six above, since
  each is state like the main lock, not an artifact, and dirties no checkout". `SHIP_MARKER` would
  be a third of the same kind: in the git common dir, never in a tree, deciding nothing, and gone
  stale by itself. The design stays inside the stated reasoning, but the count and the list in the
  policy change, and that is yours to approve. R19 makes the edit and pins it. Ship's
  `SKILL.md`, which counts "three writes this skill makes before its WAIT", gets one sentence
  saying the marker is state, not one of them.
- **`READ_ONLY` and `ALLOW_RULES`.** `preflight` and `findings` stay in `READ_ONLY`, so they stay
  pre-approved. With `--shipping` each writes a state file, as `preflight` and `status` already
  write `CI_CACHE`. The CI cache is the precedent: a command in that list may write state in the
  common dir, never an artifact or a tree.
- **CORE READS OF THE FACTORY: THIS NEEDS A POLICY EDIT.** The factory paragraph lists everything
  `sdlc` reads of the factory's (the run's files, the train's run lock for the board, and so on).
  This adds autopilot's state file, its run lock and the run's report folder
  (`costs.jsonl`, `escalations.md`, `summary.md`), all for the board. Core still never imports or
  runs `factory.py` or `autopilot.py`. Every copied name and function lives in
  `factory_records.py` under its own name and is pinned (R13). The lock name sits in `board.py`
  beside `TRAIN_RUN_LOCK`, as that one already does. R19 adds the list entries.
- **One column rule (`column()`, `needs_of()`).** The ship marker is read into a field by both
  readers through one function, and the rules stay in those two functions (R7, R8). `status` and
  the board can't disagree.
- **Modules loaded by path, bound live.** A reload builds a fresh `sdlc.py` and binds a fresh
  `board.py` to it through `sdlc.py`'s own `_load_board()`. Neither is imported, and `board.py`
  still loads only when `board` runs (`test_the_modules_are_bound_live` keeps passing).
- **Skills (`tests/test_skills.py`).** Ship's bash blocks gain a flag and no new command, so the
  existing `Bash(...)` rules cover them and none goes unused. `accept` keeps having no rule. No
  `if` and no new WAIT.
- **Windows (`tests/test_windows.py`).** The marker is written with `newline="\n"` and
  `encoding="utf-8"`, and no platform module is imported at the top of a file (`_try_lock` and
  `_release` already import theirs inside). Paths shown are `as_posix()`. R4's and R11's tests are
  marked `portable`.
- **`git.base`.** Nothing here makes a git call that names a branch.
- **Nothing local.** Fixtures use neutral names (`030-draft-land` style), and no host or machine
  path appears.
- **This repo's review classes.** Covered as follows:
  - *A doc's claim the change made false*: `board.py`'s docstring (the routes, `_Live`),
    REFERENCE.md *The board*, ship's `SKILL.md` on its writes and AGENTS.md all get edits, and the
    context pass checks them.
  - *A path compared as text*: the summary path and the change folders are built from `Path` and
    compared as `as_posix()`.
  - *An id matched by string*: the marker's change uses `names_change()`.

## Alternatives rejected

- **Only refusing on a stale `sdlc.py` ("restart me").** It is simpler, but every landing that
  touches `sdlc.py` would make the board useless until a person restarts it, which is the chore the
  bug reports. It remains the fallback when a reload fails (R2).
- **`importlib.reload` of the running `sdlc` module.** `sdlc.py` isn't in `sys.modules` when it
  runs as a script, and reloading in place would mutate globals under the server's live threads.
  A fresh module beside the old one leaves nothing half-replaced.
- **Watching `sdlc.py`'s mtime alone.** `sdlc.py` loads `factory_records.py` and the others at
  import, so a change to one of them leaves the same mismatch.
- **Keeping the ship marker in the change's `runs/`.** A folder with `runs/` reads as a factory
  run (`mode`), so a change built by hand would change kind. `sdlc.py ship` would also stage the
  file into the commit unless it were removed first.
- **Keeping the marker anywhere else in the change's folder or worktree.** It dirties the
  checkout, `ship` stages it, and a drop commits it.
- **A new `sdlc.py shipping <step>` command.** It would add a command and a rule to the skill for
  every step, and the intent asked for ship's existing steps to write the marker.
- **Writing the marker on every `base`/`resolve`/`preflight`/`accept` call, with no flag.** The
  factory runs those same commands in `fresh`, its landing and autopilot, so the board would show
  a factory run as a ship by hand.
- **Holding a lock for the whole ship.** Ship is a skill: no process lives across its steps to
  hold one.
- **Reading the band from `factory.py autopilot --summary`.** That runs the factory from core,
  which the policy forbids, and is a subprocess per poll.
- **A free-form `/file` for the run folder.** `/file` serves only an open change's folder. The new
  route names its two files and checks the id, so nothing else under `.sdlc/reports/` is
  reachable.

## Verification

Run unattended:

```bash
./check.sh
uv run --group dev pytest tests/test_board.py tests/test_skills.py tests/test_modules.py -q -n auto
uv run --group dev pytest -q -m portable
uv run --quiet --script scripts/sdlc.py drift
```

Healthy output:
- `./check.sh` ends green: ruff clean, format clean, every test passing and `claude plugin
  validate --strict` OK.
- The named R-tests show in the run.
- `drift` reports nothing for this repo (no `defaults/` or `guide/` edit is planned; if one is
  made, `sdlc.py record` from this checkout first).

Only a person runs these:

- **The stale-code fix, live.** Start `sdlc.py board`. Land a change that adds a name to
  `sdlc.py` which `board.py` calls, or edit both in a clone read in place. Then reload the page:
  every card renders with no `'_Names' object has no attribute` problem. Break `sdlc.py` with a
  syntax error and reload: the status line reads `stale · … restart the board`, and every card
  still renders. Restore the file and the status line returns to `live`.
- **A ship run by hand.** Run `/sdlc:ship` on a factory change at `test` with an escalation, and
  watch its card. It moves to Landing with `shipping: rebase`, then `gate` and `review`, then back
  under Needs you with `answer ship's question` while the dialog is open. After a fix answer it
  returns to Landing. After the commit it shows as shipped. `sdlc.py status` places it the same
  way at each point.
- **An autopilot run.** This is a paid run. During `/sdlc-factory:autopilot`, the page has a red
  border and a band with the time used and left, the cost against its cap, both budgets, the
  wave, the four counts and the calls linked to `escalations.md`. Cards it opened carry the
  `autopilot` mark. When it ends, the border goes and the band says why, with a link to
  `summary.md`. Kill the loop instead and the band says it was interrupted.
- **The UI and UX passes.** Ship's `ui.md` passes, since `board.py` and `board.html` are `[ui]`
  paths: the band is legible, the border reads as "running unattended" rather than as an error,
  and the mark is unobtrusive.

