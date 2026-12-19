VERDICT: PASS

- DECISION: [default: scope] Should autopilot's `land_batch()` hold any change whose `land-check` entry has an `unbuilt` signal, as it used to hold a carried fix? Assuming yes.
  - OPTION: hold on any `unbuilt` signal — puts back the carried-fix hold this change removed (`test_autopilot_holds_a_change_carrying_a_fix` was deleted with nothing in its place). Autopilot can never run a patch round, so it would never land an answer, kept line or carried fix the build doesn't follow; the cost is that a held change waits for the person
  - OPTION: weigh it only (as built now) — `unbuilt` weighs 3 against the run's risk budget, and autopilot lands the change as `by=autopilot` without the fix the person asked for at an earlier landing, or with a person's changed answer unbuilt
  - WHY: before this change, `land_batch()` held a change carrying a fix with "only the person's yes makes it". The diff drops that branch along with the batch entry's `carried` key. The spec turns a carried fix into an `unbuilt` signal (R7, R21), and its Design relies on "a batch with a signal never approves itself", but autopilot lands through signals and only weighs them. The case is narrow (an old carried fix, or the person answering at decide on an autopilot change that is already ready), but this is the one place that makes the person's call unattended.
  - REASON: scope
- FINDING: The spec's Design says an unbuilt answer or unreviewed patch "is still seen" because "a batch with a signal never approves itself". That holds for the person's landing WAIT. It does not hold for autopilot, whose `land_batch()` lands changes that carry signals and only adds their weights to its risk budget. The new `unbuilt` signal is not a stop under autopilot.

## Notes

**Trust boundaries checked (STRIDE)**
- **The person's words** go into `decisions.md` as `(person, patch)` lines. The skill never puts them on a command line, only `--words R<n>`.
- **Model output** reaches the builder's patch prompt and the landing commit message: reviewers' `CHANGES` lines become `KEPT:` lines. Each is a single line, and in the commit message they sit in a paragraph before the trailers, so they cannot forge `Sdlc-Landed:`. The message goes over stdin (`-F -`).
- **The worktree's file names** go into the ask record, `git diff-tree` and `git add`.
- **Config:**
  - `[patch] review_lines` is read only from the base branch (`_patch_cfg()` uses `_base_factory()`), and a checkout's own `[patch]` only gets a warning.
  - `[review] sensitive` comes from the base branch (`_sensitive(root, base)`).
  - The `round_check` / `check` command comes from the base branch (`_base_command()`).
  - So a change cannot loosen its own patch review or its own gate. Good.
- **Elevation of privilege:**
  - `patch` refuses inside an agent's session and under autopilot.
  - `gate --patch`, `patch-verdicts --record` and every `patch*` task refuse under autopilot.
  - Each `patch*` task runs only when `patch-verdicts` names its step.
  - Builder sessions in a patch round stay covered by `session_edits()` / `edit_problems()`, which go by role (`EDITS_ROLES`).
  - Every new record (ask, gate, done, stop, snapshot, amended) is vouched before it is written.
- **Repudiation:** `Sdlc-Landed` values are unchanged, and the landing's `fixed` path, which edited code after the decision, is gone. That reduces risk.
- **R25 (Medium, fixed well):** `CLOSE_HIDDEN` now has `Cc`, so DEL and the C1 controls (`\x85`, and `\x9b`, the 8-bit CSI) in a close key's value are shown escaped instead of reaching the terminal or the question raw.
- **Board:** the new row is set with `textContent`, and the hover goes in a `title` attribute set through `h()`. No HTML string is built.

**Medium**
- `plugins/factory/scripts/factory.py` `cmd_patch()` / `read_patch_ask()`: the ask record's `UNTRACKED:` lines come straight from `ls-files -z --others`, with no check for a newline.
  - Effect 1: a stray untracked file whose name holds `\nBASE-TREE: <sha>`, which an earlier builder session could leave, adds a second `BASE-TREE:` line. `read_patch_ask()` takes the last one it reads. That moves the base for the review-due size check (`patch_lines()`), for `SDLC_CHANGED` and for the R18 amend's paths. The landing's `unreviewed` signal is unaffected, since it reads snapshots, and the train's tip gate still runs `check`. So this is not High.
  - Effect 2: a plain newline makes the record unreadable. `patch_state()` still reads the round as `running`, and then `patch_asks(...)[k]` raises `KeyError` in `_gate_step`, `patch_verdicts` and `_patch_task`.
  - Fix:
    - refuse in `cmd_patch` when any untracked path holds `\n`, as `_patch_command` already does;
    - make `read_patch_ask()` reject a second `BASE-TREE:`;
    - use `.get(k)` with a refusal at the three call sites.
- `plugins/factory/scripts/landing.py` `_amend_patch()`:
  - **Pathspec magic.** `git ls-files -- *paths` and `git add -- rel *paths` read each path as a pathspec. A file literally named `*`, or one starting with `:(`, would stage dirty paths beyond the patch's, getting past the stray refusal. `sdlc.py`'s `setup-commit` uses `--literal-pathspecs` for this reason. Pass it (or `GIT_LITERAL_PATHSPECS=1`) here. The same holds for the existing `_amend_record(also=…)`, which is preexisting.
  - **Does not reuse `_amend_record()`.** It recomputes its paths at amend time from `BASE-TREE`, not from the done snapshot. So anything written after `done` is amended in too. `land_unreviewed()` still flags it, and the tip gate still runs `check`, so this is a design note, not a hole.
- **A `running` patch round gives no landing signal.** `unbuilt_signals()` signals only `stopped`, and `parking.ready()` still lists the change. A words-only patch round whose builder has not yet written anything, landed meanwhile, has no signal: the landing commits the worktree as the builder leaves it at the moment of the commit. Fix: add a `running` patch round to `unbuilt_signals()`, or have `land-check` exclude it.

**Low / Info**
- `cfg["reviewers"]` for a patch review comes from the checkout's own `factory.toml`, as in the build loop. A change can narrow who reviews it, but not whether a review is due. This was already the case before this change.
- `build/patch-<k>.fixes` is not vouched. Tampering with it only adds gate reruns, because `len(attempts) > PATCH_FIXES` stops the round.
- No new dependency, no secret, no new place that runs a host command (`_run_check()` only). `worktree_tree()` uses a temporary `GIT_INDEX_FILE` through `git_env()` and never touches the real index or a ref.

- NIT: plugins/factory/scripts/factory.py: `read_patch_ask()` accepts any number of `BASE-TREE:` lines and keeps the last; accept exactly one {robustness S med}
- NIT: plugins/factory/scripts/landing.py: `_amend_patch()` and `_amend_record()` stage paths without `--literal-pathspecs` {robustness S med}
- NIT: plugins/factory/scripts/factory.py: `patch_asks(root, folder)[k]` in `_gate_step`, `patch_verdicts` and `_patch_task` can raise `KeyError` on a vouched but unreadable ask record {robustness S low}

**What I checked and ran**
- Read `intent.md`, `spec.md`, `decisions.md` (D1–D4) and the round-1 gate record (`./check.sh --round`, PASS).
- Read the diffs of `factory.py` (the patch round, gate, agent tasks, `fresh`, `start`), `landing.py` (signals, `_amend_patch`, close-key escaping), `factory_records.py`, `sdlc.py`, `board.py` / `board.html`, `autopilot.py` and the build skill.
- Traced how `_load_config` reads `reviewers` and `patch`, how `vouched()` and `_vouch()` work, `edit_problems()` coverage, and the autopilot `land_batch()` / `hold_causes()` flow.
- Checked that `test_autopilot_holds_a_change_carrying_a_fix` was removed with no replacement.
- I ran no tests and not the gate.
