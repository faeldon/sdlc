---
id: 708
slug: pr-landing-remote-check-is-the-gate
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 708 — A pull-request landing lets the remote check be its gate · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-30-13

1. **Two new keys, off by default.** `CONFIG_KEYS` gains `[git] pr_checks`, a list of GitHub
   check names (default `[]`), and `[commands] pr_rest`, a command (default unset). `sdlc.py
   config` resolves both. A `pr_checks` that isn't a list of non-empty strings is a config
   problem. A `pr_checks` set where `[git] land` isn't `"pr"` is a warning and changes nothing.
   `.sdlc/setup.json` is recorded again, so `sdlc.py drift` reports nothing here. Tests in
   `tests/test_sdlc.py` fail if either key is missing from `config`'s output or a bad
   `pr_checks` passes. The existing drift gate fails if setup.json isn't recorded again.
2. **One rule decides the mode.** `landing.pr_gated(root, state)` is true only when the base
   branch's committed config says `land = "pr"` and names a non-empty `pr_checks`, and the train
   wasn't begun `--way direct`. It reads the base branch on every call, as `through_pr()` and
   `_ungated()` do, and is never stored in the train's state. A test in `tests/test_land_pr.py`
   fails if any of these gate a train other than in full: a change's own worktree setting
   `pr_checks`, a direct train, or a `land = "local"` base naming `pr_checks`.
3. **A host that names nothing lands as today.** When `pr_gated()` is false, the train's tip gate,
   its reuse, `land_rest`, `land_remote`, bisect and `wait` step behave exactly as now. Every
   existing test in `tests/test_land_pr.py`, `tests/test_train.py` and
   `tests/test_land_direct_train.py` passes unedited. A new test fails if a pull-request landing
   with `pr_checks` unset runs anything but `check` at its tip.
4. **What runs locally under the pull-request gate.** Under `pr_gated()`, `gate --land` at the
   tip runs the leak scan (`train.leak_scan()`, a hit red with nothing run, as today), then the
   base branch's `[commands] pr_rest` in `check`'s place through `_run_check()`. Its attempt is
   recorded `Scope: pr_rest`. With `pr_rest` unset, the leak scan alone decides the attempt. In
   this mode the gate never runs `check`, `land_remote`, `land_rest` or a reused round gate. A red
   remainder at a tip of two or more changes is bisected with `pr_rest` itself, never
   `bisect_check`. `[commands] build` runs at the tip exactly as today. A test in
   `tests/test_land_pr.py`, with fake commands that record their runs, fails if `check` runs, if
   `pr_rest` is skipped, or if a leak hit doesn't turn the attempt red.
5. **A local remainder covers only under the mode.** `train.covers()` counts a `pr_rest` PASS as
   covering only while `pr_gated()` holds. A train whose base stopped naming `pr_checks` gates its
   tip again with `check`. A test in `tests/test_train.py` fails if a `pr_rest` PASS settles a tip
   once the mode is off.
6. **Each named check is read on the commit close pushed.** The GitHub tracker's pure
   `proposal_of()` gains `check_runs`, a word for each check, from the `statusCheckRollup` that
   `proposal()` already fetches. A check run is keyed by its `name` and a commit status by its
   `context`, and each is reduced by `checks_state()`'s rule. Where the base names `pr_checks`,
   `close --check` for a proposed change reports `pr_checks`: each name's state, one of
   `passing`, `failing`, `pending`, `missing` (not in the rollup) or `unknown`. A state is
   `unknown` when the pull request couldn't be read, when its head isn't the commit close pushed,
   or when the tracker gives no `check_runs`. The report also carries `pr_gate`: `passed` only
   when every named check is `passing`, `red` when one is `failing`, else `waiting`. Nothing calls
   GitHub more than close already does. Tests fail if a check run and a status of the same name
   aren't both read, or if `unknown` or `missing` ever makes `passed`: in `tests/test_archive.py`
   for the pure part, marked `portable`, and in `tests/test_pull_request.py` for `close --check`.
7. **The `wait` step treats the checks as the gate.** Under `pr_gated()`, `land --close` reads a
   proposed change's `pr_gate`. An open pull request at `waiting` is `waiting` exactly as now,
   never passed. A merged one at `passed` is finished as now. A merged one at anything else is not
   finished: it is a stop naming each check's state and `/sdlc:close <NNN>` as the way on, with
   nothing run by close. A test in `tests/test_land_pr.py` fails if a merged pull request with a
   `failing`, `missing` or `unknown` named check is finished.
8. **A red check puts the change back in line, with nothing pushed.** An open pull request at `red`
   moves the change from `proposed` to `live`. `MEMBER_LIFECYCLE` gains `("proposed", "live",
   "land --close")`, and the state keeps the pull request's number under `reproposes`. The step
   then appends a FAIL attempt to the change's landing gate record on its stacked commit, vouched
   as `_reuse_gate()` vouches, with `Scope: pr` and each failing check's name, conclusion and
   link. `_read_gates()` reads that attempt as the change's red. Nothing is pushed, nothing on
   GitHub changes, and close's record is left as it is. Tests fail if the move isn't declared
   (`tests/test_train_lifecycle.py`), and if an unvouched `Scope: pr` attempt is read as a verdict
   or the train's next reading doesn't see the change red (`tests/test_land_pr.py`).
9. **A person's or a self-approving batch's train patches the red.** It answers a red check with a
   patch round, as it answers a red tip (581), with the round's cap and loop halts. Once the round
   is done and the remainder passes at the tip again, the change is proposed again through close's
   own refresh of its stale proposal: `sdlc.py close <NNN>`, with `--approved` only as
   `_approved()` allows. The pull request stays the same one, and a stale reading is never
   recorded as `proposed` without close running. A test in `tests/test_land_pr.py` fails if a
   patched change is recorded as waiting without close pushing again, or if its checks are read
   on the old head.
10. **A change whose pull request is open is never put back.** `--eject`, `--stop` and a patch
    halt never reset the branch of a change whose pull request is open (`proposed`, or `live`
    with `reproposes`). Where today's rule would eject it, the train stops instead. That covers
    autopilot's train on any red check, and a halt the patch rules reach. The stop names the red
    checks, the pull request's link, `/sdlc:close <NNN>` and `train --stop`, and `--stop` leaves
    the change as it leaves a proposed one. A test in `tests/test_land_pr.py` fails if autopilot's
    train, or a halted round, moves such a branch.
11. **A landing records that its gate was the pull request.** A change proposed under
    `pr_gated()` carries `Sdlc-Landed: … gate=pr`, never `full`, `rest` or `train`. `pr` joins
    `landing.GATE_KINDS` and `metrics.LANDED_GATES`, which `tests/test_land.py` already pins
    equal. The retrospective's *Landings gated* line counts it on its own, never as unknown.
    Tests fail if the kind is missing (`tests/test_land.py`, `tests/test_metrics.py`) or counted
    as unknown (`tests/test_retro.py`).
12. **`pr-check` says whether GitHub waits for the checks.** Where the base names `pr_checks`,
    `pr-check`'s prerequisites gain the line `required checks`:
    - `met` when every named check is required on the base branch, by a ruleset's
      `required_status_checks` rule or by classic protection.
    - `unmet` when one isn't required, naming it, with the way on: require it in a ruleset on the
      base branch, or unset `git.pr_checks`.
    - `unknown`, with why, when GitHub can't say.

    The reading comes from the tracker's new optional `required_checks(base, timeout)`, which
    makes GET calls only; a tracker without it gives `unknown`. With `pr_checks` unset there is no
    such line. `pr_refusals()` already refuses anything that isn't `met`, so `land-check` and
    `train --begin` refuse a pull-request-gated landing until the line is `met`. Tests fail if the
    line is wrong for a ruleset, for classic protection or for an unreadable answer
    (`tests/test_archive.py` for the parse, `tests/test_pull_request.py` for `pr-check` through
    the fake `gh`), or if `land-check` lets an `unmet` line through (`tests/test_land_pr.py`).
13. **The landing question says what the yes approves.** Under `pr_gated()`, the short form and
    `details` of `land-check`'s question no longer say "gated once at the tip". Instead they say
    that the local remainder (`pr_rest`, or the leak scan alone) runs once at the tip, and that
    each change is gated by its pull request's named checks, which the base branch requires.
    Otherwise the question is worded as now. A test in `tests/test_land_pr.py` fails on either
    wording in the wrong mode.
14. **Nit 2026-12-30-13.** `_remote_tip()` takes the `ls-remote` line whose refname is exactly
    `refs/heads/<branch>`. `_base_line()`, `pr-check`'s own reading of the same shape, does the
    same through one shared helper. A remote holding `a/refs/heads/<branch>` beside `<branch>`
    gives `<branch>`'s tip. A test in `tests/test_pull_request.py`, run against a real bare
    remote, fails while the first line is taken.
15. **The docs say it, and say how a host skips the run after a merge.**
    - `docs/REFERENCE.md`'s config block lists both keys.
    - Its *Landing through a pull request* section says what the pull-request gate runs where,
      the `required checks` prerequisite, and what a red, missing or unreadable check does.
    - The same section says how a host may skip its CI run on a push to the base branch that is a
      merged pull request whose required checks passed on the same tree. The match is by tree,
      since a rebase merge rewrites the commits. The run is kept for a direct landing, a release
      and a publish. The plugin writes neither the ruleset nor the workflow.
    - The factory README's train and `wait` text, and the land skill's `pr.md`, say the same.

    A `checks.md` section, *docs name the pull-request gate*, greps each of these.

## Design

**The mode.** The pull-request gate is a property of the landing, not of the change. So it is
decided by one function, `landing.pr_gated()`, from the base branch's committed config and the
train's `way`, read again at every reading. That function sits beside `through_pr()` and
`_base_land()`, which already read `[git]` from the base branch. Reading it every time, never
from state, means:

- a change can't switch its own gate;
- a base that drops the key mid-train only makes the next tip gate stricter (R5);
- a base that adds the key mid-train only adds a check reading at `wait`.

**Before the push.** `_train_reading()`'s step 3 is unchanged in shape: `_named_gate()` names a
gate at the tip, bisects a red, and patches or ejects. Only the command `gate --land` runs
changes, where `factory.py` chooses between reuse, `land_rest` and `bisect` (the block around
`train.land_rest_for()`). Under `pr_gated()` that block takes a new branch first: scope
`pr_rest`, with the command `_base_command(root, base, "pr_rest")` or none. The leak scan runs
first, as every landing gate's does (594), because the push that follows is exactly what it
guards. `REMOTE_PAIRS` has no entry for `pr_rest`, so no `land_remote` runs. `bisect_for()` gives
None under the mode, so a red remainder is bisected by the remainder itself. `build_due()` and
`_train_build()` are untouched.

**Proposing.** `land --close` → `_close_guards()` → `_pr_propose()`, unchanged. The `Sdlc-Landed`
line is amended before close pushes, so `gate_kind()` returns `pr` for any change under the mode,
whatever position its covering remainder holds (R11).

**Reading the checks.** `statusCheckRollup` is already in `PR_FIELDS`. `proposal_of()` keeps
`checks`, the one-word rollup that `status` shows, and adds `check_runs: {name: word}`. Core
reduces those words to the named checks in `closing.py`, where `close --check` builds its report.
That keeps names out of the tracker: core hands it nothing from `.sdlc/`. The head comparison
uses the `pushed` sha that close's record already holds. `pr-check`'s new line calls
`required_checks()`, which reads `repos/{owner}/{repo}/rules/branches/<base>` (a ruleset's
`required_status_checks` rule, readable by anyone who reads the repo). Failing that, it reads
classic protection's `required_status_checks` (admin only), with the same three-valued fallback
as `_requires_pr()`.

**Waiting, and a red.** `_pr_waiting()` gains one branch on `pr_gate`, before its `proposed`/
`stale` return:

- `red` on an open pull request does three things, in this order, so a rerun after a kill finds
  a state it can resume. First it records the member `live` with `reproposes` and writes the train
  state. Then it writes the vouched `Scope: pr` FAIL attempt in the change's
  `build/land-<n>.gate.md`. Finally it emits `state: red`.
- The train's next reading reaches step 3 with that change first and red at prefix 1, so
  `_named_gate()`'s `red == green + 1` path names it at fault. `TRAIN_PATCHERS` patch it in place.
  Every other path that would eject is turned into a stop by one check in `ejecting()`: a change
  with an open pull request is never reset (R10).
- After the round, the stack moves, the remainder gates the tip again, and `_pr_propose()` meets
  close's `stale`. A member carrying `reproposes` runs `close` there, which pushes again and
  updates the same pull request. It is never recorded `proposed` from the stale reading. Close's
  own `_covered()`/`_approved()` decide whether that needs a question; one that asks stops for
  `/sdlc:close <NNN>`, as today.
- On a merge, `_pr_waiting()` finishes only on `passed`. A merge at any other state is the
  person's or an admin's bypass, and the train leaves it to `/sdlc:close <NNN>` (R7).

**A train of several changes.** Each change is proposed only after the one below it merged and
was finished (555), so each pull request's check runs on the base as that change lands on it.
The remainder runs once at the tip, as today's gate does. A base that moved re-stacks and runs
the remainder again (`_train_moved()`, `finished()`), which costs only the remainder.

**Metrics.** `pr` is a new `gate=` value. The trailer's format is unchanged, and the kind list is
extended, never redefined.

**Edge cases the requirements name.**

| Case | What happens |
|---|---|
| A check never reported (`missing`) | Waits, then the loop's `MERGE_WAIT` stop at `wait`, as today. |
| GitHub unreadable (`unknown`) | Waits, never passes. |
| Head moved by a teammate | Close's `fold`, as today. |
| Required check bypassed by an admin's merge | Not finished by the train (R7). |
| Base config won't parse | `_base_land()`'s refusal (679), so the mode is false and the landing refuses. |

### Boundaries

- **Always:** under the mode, the leak scan runs before every push. Each named check is read on
  the commit close pushed. A merged pull request is finished only on `passed`.
- **Asks first:** nothing new. The landing's one yes still covers proposing, waiting, patch
  rounds and finishing. Its wording changes to say where the gate runs (R13).
- **Never:**
  - editing a ruleset, branch protection, a workflow file or any GitHub setting;
  - merging or approving a pull request;
  - a new `claude` session or paid run (patch rounds are today's answer to a red gate);
  - any change to `land = "local"`, a direct landing, a direct train, `/sdlc:ship`'s gate, or
    `/sdlc:close` run by hand;
  - any change to this repo's `.sdlc/config.toml` or `.github/workflows/check.yml`.

## Contracts touched

- **Landing through a pull request** (the plugin never merges, approves, reviews or changes a
  setting on GitHub). The new reads are `gh pr view`'s existing fields and GET calls on rules and
  protection. Auto-merge by rebase stays close's existing `propose()` behaviour, untouched. Nothing
  new is written on GitHub.
- **The factory: `_run_check()` is the one place a host's command runs.** `pr_rest` runs through
  it, as `land_rest` does. **A record is a verdict only while the ledger vouches for it:** the
  `Scope: pr` attempt is written through `factory._vouch()` and read by `_read_gates()`, so an
  unvouched one is a forged record and stops the train as any forged gate does. **No agent but the
  builder runs `checks.md`:** unchanged.
- **A train patches in place (581), and paired rounds (614).** A red check is a red at prefix 1,
  so it never meets the marshal's tip rules or a pair. It meets the round's cap and loop halts,
  which stop rather than eject (R10).
- **Autopilot never gets a lighter gate.** Its train reads the same checks. On a red one it stops,
  which is stricter than today's ejection. It still never opens or steps a patch round.
- **Only the named steps push.** The factory pushes nothing. A re-proposal is close's own
  `_propose()` → `_push_change()` of the change's own branch, as for any stale proposal.
- **The lifecycle tables.** `MEMBER_LIFECYCLE` gains `("proposed", "live", "land --close")`,
  declared in `run_records.py` and pinned by `tests/test_train_lifecycle.py`. `PROPOSAL_LIFECYCLE`
  is unchanged: close's `stale` → `proposed` by `close` already covers the re-proposal.
- **Mechanism vs. policy, and the base branch.** Check names are the host's, in its config, read
  from the base branch. No git call names `main`.
- **Trackers.** The tracker never reads `.sdlc/`. `check_runs` and `required_checks()` are
  optional, and a tracker without them reads `unknown`, which is never a pass. CONTRIBUTING.md's
  *Writing a tracker* names both.
- **Metrics are a contract.** `gate=pr` extends `LANDED_GATES`. No key or field changes meaning.
- **Always Tier 2.** This changes what the land skill's WAIT text says the yes approves (R13).
  `scripts/closing.py`, `landing.py` and `train.py` are `[review] sensitive`, so the review runs
  at full depth.
- **The scripts run on Windows.** The new pure readers are tested `portable`, and no new
  subprocess call is added outside `_gh()` and `_ask_remote()`.

## Alternatives rejected

- **Reusing `[commands] land_rest` for "what CI leaves out".** Its contract is that
  `round_check` and `land_rest` together check what `check` does. It is told `SDLC_CHANGED`,
  checked by digest, and runs only where a round's PASS is reused. A host that sets it today
  would have it run in a new place under a different contract: an existing key's meaning changed,
  which this repo's process doc puts in Tier 2 for good reason, and which no host chose. A new key
  costs one line of config.
- **Removing the local gate outright** (the subtraction). A direct landing, a local landing and a
  host with no CI have nothing else. A pull-request landing still owes the leak scan before its
  push. And this repo's `claude plugin validate` runs on no runner.
- **Keeping the full local gate and having CI skip the branch push.** The plugin can't change a
  host's CI. Also, the person decided the remote check becomes the blocking one, not the repeat.
- **Falling back to the full local gate, with a warning, when the check isn't required.** An
  unrequired check lets GitHub merge on red. The train's only answer would then be a stop after
  the fact, with a red change already on the remote base. Refusing until the ruleset requires it
  keeps "never finished on a red check" true by GitHub's own rule. The person may still choose the
  fallback (see the questions below).
- **The plugin requiring the check in the ruleset itself, or writing the host's workflow skip.**
  Both are GitHub settings or host files: the intent and the policy forbid the first, and the
  second is documented instead (R15).
- **Reading the one-word rollup (`checks`) as the gate.** An unrelated optional check (a preview
  deploy, a bot) would hold or fail every landing. Only the checks the host names, and the ruleset
  requires, are the gate.
- **Gating the tip once on the remote before proposing.** That is `land_remote`. It adds a run
  rather than removing one, and each pull request's CI still runs.
- **Patching a red change while it stays `proposed`.** That breaks 555 R9: nothing writes in a
  proposed change's worktree. Moving it to `live` first keeps that rule whole.
- **Ejecting a red change whose pull request is open, or withdrawing the pull request on red.**
  Ejecting resets the branch an open pull request was opened from, with auto-merge on, so a rerun
  check could merge a change the train put back. Withdrawing exists only for a drop, and closing
  then reopening a pull request on every red loses its thread. Stopping is stricter, and the
  person's way on is plain.
- **Storing the mode in the train's state at `--begin`.** `check` itself is read from the base at
  every reading (`_ungated()`). Storing the mode would let a train go on proposing under a gate
  its base no longer names.

## Verification

- `./check.sh` is green. Healthy output: ruff and the format check silent, `pytest --static`
  passing, the full pytest run with no failures (its usual `skipped` count), and both `claude
  plugin validate --strict` runs saying they passed.
- The new tests by file:
  - `uv run --group dev pytest tests/test_land_pr.py tests/test_train.py tests/test_train_lifecycle.py tests/test_pull_request.py tests/test_archive.py tests/test_land.py tests/test_metrics.py tests/test_retro.py tests/test_sdlc.py -q -n auto --dist worksteal`
    passes.
  - `uv run --group dev pytest -q -m portable` passes, and includes the `proposal_of()` and
    `required_checks()` parse tests.
- `sdlc.py drift` prints nothing to do in this checkout after `sdlc.py record`.
- `factory.py accept` passes the change's `checks.md` section *docs name the pull-request gate*.
- **The person's:**
  - One real landing through a pull request on a repo whose ruleset requires the named checks,
    with `pr_checks` and `pr_rest` set on its base branch. It spends Actions minutes, so it is
    never a requirement's check. Healthy behaviour:
    1. `sdlc.py pr-check` shows `required checks: met`.
    2. The landing question says each change is gated by its pull request's checks.
    3. The tip's record shows a `Scope: pr_rest` attempt and no `check` run.
    4. The change waits at `wait` until GitHub merges it, and lands with `gate=pr`.
  - A deliberately red check on a scratch change shows the change back at `live`, a patch round
    opened, and the same pull request updated once the round is done.

