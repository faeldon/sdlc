---
id: 269
slug: landing-ship-args-agree
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 269 — A landing and the change's own ship agree on ship's arguments · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

1. R1. `factory._sdlc()` takes a keyword `pinned` (default false). With `pinned=True` it runs
   `sdlc.py` with `SDLC_OWN_SCRIPT=factory` in the child's environment, so `sdlc.py`'s
   `_own_script()` returns None and the factory's own version answers. Without it the environment
   is what it is today: `UNSET_FOR_SDLC` removed, `SDLC_OWN_SCRIPT` included. A new test in
   `tests/test_land.py` checks both. It runs `_sdlc` against a stand-in `sdlc_path()` script that
   prints its environment as JSON, and it fails if the pinned call lacks the variable or the
   unpinned call has it.
2. R2. Every call the landing makes to a command in `sdlc.py`'s `OWN_SCRIPT_CMDS` is pinned. Today
   those are `_preflight()` (used by `land-check` and `land`) and both `ship` calls in `cmd_land()`
   (the `stage: test` path and the rerun after a failed commit). A test in `tests/test_land.py`
   swaps in a stand-in for `factory._sdlc` that records `(args, pinned)` and drives both `cmd_land`
   paths and `_preflight`. It fails if any `ship` or `preflight` call arrives unpinned. A second
   test reads `landing.py`'s source for each `factory._sdlc([...])` call whose first argument
   names a command in `sdlc.OWN_SCRIPT_CMDS`, and fails if one lacks `pinned=True`. That catches
   a new call added later.
3. R3. A change whose own `ship` takes a new required argument lands through the factory's
   landing. A new end-to-end test (`needs_uv`) builds a repo laid out as the plugin's own: its
   `.claude-plugin/plugin.json` names `sdlc`, and it has `scripts/sdlc.py`, so `_own_repo()` is
   true. It opens a change with `sdlc.py new --worktree` and gets it ready at `stage: test` as
   `_ready()` does. In the change's worktree it then edits `scripts/sdlc.py` so that its `ship`
   refuses without `--a-flag-only-the-change-knows` and writes a marker file whenever it runs.
   `factory.landing.cmd_land(tree, id, "person")` then reports `state: committed`, and the marker
   file does not exist. The test fails while the landing's `ship` hands off to the change's script,
   because that copy refuses.
4. R4. Close's handoff stays as it is. The landing's `close` call (`land --close`) is never pinned,
   so `closing._handoff()` still runs main's script and then the merged one. The R2 stand-in test
   also drives `cmd_land_close()` and fails if the `close` call arrives with `pinned=True`.
   `tests/test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold` must stay green.
5. R5. A ship by hand still runs the change's own code. Nothing in `sdlc.py`'s `_own_script()`,
   `_run_own()` or `OWN_SCRIPT_CMDS` changes. These existing tests must stay green unchanged:
   `tests/test_archive.py::test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it`,
   `test_a_change_that_edits_scripts_runs_its_own` and
   `test_a_host_never_runs_a_changes_own_script`.
6. R6. The factory's name for the variable is a copy of `sdlc.py`'s. `factory.py` gets a constant
   `OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"`, which `UNSET_FOR_SDLC` and `_sdlc` both use. A test asserts
   `factory.OWN_SCRIPT_ENV == sdlc.OWN_SCRIPT_ENV` and fails if either is renamed alone.

## Design

**What breaks today.** In this repo the factory is read in place from the main clone. Its
`sdlc_path()` therefore returns the main checkout's `scripts/sdlc.py`, of the factory's own
version. The docstring promises that "landing runs the code this factory was released with".
`landing.py` calls that script with `cwd` set to the change's worktree. `sdlc.py`'s `main()` then
sees a command in `OWN_SCRIPT_CMDS` (`ship`, `preflight` …), and `_own_script(repo_root())` finds
that the change's branch edits `scripts/`. So before parsing it hands the call to the worktree's
`scripts/sdlc.py`. `UNSET_FOR_SDLC` makes sure of that by removing a stray `SDLC_OWN_SCRIPT` from
the session.

The landing's half (`landing.py`: `_ship_args()`, `_preflight()`'s readers) comes from main, and
the other half (`cmd_ship`, `cmd_preflight`) comes from the change. When the change edits either
half, the two disagree. 246 hit exactly this: its `ship` refused unnamed untracked files, and
main's landing didn't pass `--add` yet. The same thing can happen to `preflight`'s JSON, which
`land_signals()` and `_land_readiness()` read field by field.

**The fix: the landing talks only to its own version.**
- `factory.py` gets `OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"`, a copy of `sdlc.py`'s, pinned by R6.
  `UNSET_FOR_SDLC` names it through the constant.
- `_sdlc(args, cwd, *, pinned=False)` builds its environment as now. When `pinned` is true it then
  sets `env[OWN_SCRIPT_ENV] = "factory"`. `_own_script()` treats any value as "don't hand off"
  (`os.environ.get(OWN_SCRIPT_ENV)`), so no `sdlc.py` change is needed. `factory` is a fixed word
  that shows who set it, in the same way `_run_own()` sets `ran`.
- In `landing.py`, `_preflight()` and both `ship` calls in `cmd_land()` pass `pinned=True`.
  Nothing else in `landing.py` changes. The `close` call in `cmd_land_close()` stays unpinned
  (R4), and so do `config`, `bugs` and `next-entry`, which aren't in `OWN_SCRIPT_CMDS` and never
  hand off.
- The comment above `UNSET_FOR_SDLC` changes. It now says that close's handoff is kept, and that
  the landing's `ship` and `preflight` are pinned to the factory's own version so the two halves
  never come from different trees.

Both halves now come from one tree at one version, which `sdlc_path()` already checks. That holds
whichever side the change edits: its `ship`, its `landing.py`, or both. A change's new `ship`
behaviour takes effect for the landings after it, once it is on main. That is already true of
every change to `landing.py`.

**Edge cases.**
- A change that edits only `landing.py`: no handoff happened before and none happens now.
  Unchanged.
- A change whose landing stopped after `ship` stamped but before its commit (`_commit_failed()`):
  the rerun's `ship` is pinned as well (R2), so it can't be refused by a stricter copy that the
  first run never met.
- A host: `_own_script()` is already None, because `_own_repo()` is false. Pinning changes nothing
  there (`test_a_host_never_runs_a_changes_own_script`).
- A person who sets `SDLC_OWN_SCRIPT=off` in the session: it is still removed for unpinned calls
  and set to `factory` for pinned ones. The result is the same as today for close, and the landing
  stays pinned.

**Docs.**
- `docs/CONTRIBUTING.md`'s paragraph "Before it lands, a change runs its own script where it
  writes" gets one sentence. A factory landing runs `ship` and `preflight` from its own version,
  never the change's, so the two halves of a landing always agree. To run the change's own ship,
  ship it by hand.
- `plugins/factory/README.md`, where it describes the landing running `sdlc`'s own `ship`, gets
  the same fact.
- `AGENTS.md` needs no edit. Its line "through `sdlc`'s own `ship` and `close` of its own version
  (`sdlc_path()`)" becomes true again.

**Boundaries.**
- Always: the landing's `ship` and `preflight` run the factory's own version, and close's handoff
  runs as before.
- Asks first: nothing new. `land`'s WAIT and `land-check`'s signals are unchanged.
- Never: the change does not touch `sdlc.py`'s handoff, a hand ship, `fresh`'s `base`/`resolve`,
  `cases`'s `run-cases`, `sync` or autopilot's calls. It adds no flag to `ship` and no
  compatibility shim.

## Contracts touched

- **The factory never imports `sdlc.py`, and each reads the other's names with copies, pinned by
  tests.** The variable's name becomes a constant in `factory.py`, a copy pinned by R6. Nothing is
  imported.
- **Landing commits only through `sdlc`'s own `ship` and `close` of the factory's own version
  (`sdlc_path()`).** In this repo the own-script handoff silently broke this for `ship`. The
  design puts it back for `ship` and `preflight`. For `close`, the intent's constraint keeps the
  existing handoff to main's and then the merged script, which the AGENTS.md close paragraph
  documents.
- **Close's `_handoff()` stays as it is** (intent constraint). `closing.py` is not edited, and R4
  shows its handoff still runs.
- **`[review] sensitive`: `landing.py`, `closing.py`.** `landing.py` is edited, so the change gets
  the full-depth review with the security reviewer and lands behind the person's gate, never
  `by=auto`. It also edits `plugins/factory/scripts/`, the running plugin's own code, so autopilot
  holds it (`own_paths()`). That is unchanged, and it means a person lands it.
- **`tests/test_modules.py`'s line between `factory.py` and `landing.py`.** `_sdlc` stays in
  `factory.py`, which calls it too, and the new constant lives there. `landing.py` only passes a
  keyword.
- **The scripts run on Windows.** There is no new subprocess, only one more key in an environment
  dict that `_sdlc` already builds. The R1 test only reads JSON from a stand-in script, so it can be
  marked `portable` if its stand-in runs under `sys.executable`. The plan decides that.
- **Only the plugin's own repo hands off** (`_own_repo()`). Hosts don't hand off today and are
  unaffected.

None of these need to change.

## Alternatives rejected

- **Run the change's own `landing.py` (and `factory.py`) for its landing, as close hands off to the
  change's script.**
  - It would run code that hasn't landed at the one place the factory commits. The change itself
    would compute its `land_signals()` and `cmd_land`'s `by == "auto"` refusal, so a change could
    weaken its own landing's checks.
  - The train runs every step through `FACTORY_SCRIPT` under `TRAIN_RUN_LOCK`. A step whose code
    differed per change would leave records in the ledger that a different version wrote, and
    that version's reader would have to vouch for them.
  - It needs a second handoff mechanism in `factory.py` that mirrors `sdlc.py`'s.
  - Close can hand off safely because it runs after the merge, when the merged code is main's.
- **Have `ship` tell the landing which arguments it needs.**
  - Main's landing still can't meet a requirement it doesn't know. 246's `--add` needed the build
    snapshot logic in `_ship_args()`, and no announcement supplies that code.
  - It covers only arguments, not `preflight`'s JSON shape.
- **Have a changed `ship` accept the old form for one release.** Every change to `ship` would have
  to remember the shim, and `RETIRED_KEYS`/deprecations bookkeeping would follow. It does nothing
  for a change that edits `landing.py` to pass something its own `ship` needs.
- **Set `SDLC_OWN_SCRIPT` for the whole train or every `_sdlc` call.**
  - It would leak to host commands, the gate and agents.
  - It would pin `fresh`'s `base`/`resolve`, `cases`'s `run-cases` and `sync`, which the intent
    doesn't name. Those have reasons of their own to run the change's code: `run-cases` reads the
    change's `evals/`.
  - It would stop close's handoff if the marker reached it.
- **Unset `OWN_SCRIPT_CMDS`'s handoff for a factory-landed change in `sdlc.py`.** That puts a
  factory concern into `sdlc.py`, which knows nothing about who calls it. The marker already
  exists for exactly this purpose.

## Verification

Unattended, from the change's worktree:

```bash
uv run --group dev pytest -q tests/test_land.py tests/test_archive.py tests/test_train.py -n auto
./check.sh
```

Healthy output:
- The R1–R4 and R6 tests pass, including the end-to-end R3 test (skipped only without `uv`).
- The existing own-script tests in `tests/test_archive.py` (R5) and the close handoff test in
  `tests/test_train.py` (R4) pass unchanged.
- `./check.sh` ends green: ruff, format, the full pytest run and `claude plugin validate --strict`.

The person's check: watch the next real factory landing of a change that edits `scripts/sdlc.py`'s
`ship` or `preflight` (this change itself doesn't, so it can't show it). It should reach
`state: committed` and close with no hand ship. The `land` output should name no "ran the change's
own code" for `ship`.

