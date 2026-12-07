---
id: 289
slug: landing-lands-first-time
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 289 — A landing lands the first time: a stale build meets main before its gate, a fix for each change, and checks that survive a rewrap · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

The intent's Outcome gives two ways to handle a far-behind change: bring it up to date before its gate, or have `land-check` signal it. This spec takes the signal (R1–R2) and adds a way to keep a conflict resolution through an ejection (R3–R7). The train already rebases every change onto today's base and gates it there (`resolve --onto`, then `gate --land`), so the "brought up to date" half already happens. What went wrong was that the person never saw the change was stale, and that each ejection threw the resolution away.

**A change far behind the base**

1. `land-check` gives a change a signal of kind `behind` when its branch is at least `[land] behind` commits behind the base branch (`rev-list --count <branch>..<base>`). The signal's text names the count, up to five paths that both the change and the base changed since their merge base, and the way out: `leave one out` to rebuild it on today's base. A signal means the batch's `clear` is false, so the person sees it before the yes. Tests in `tests/test_land.py` fail if a change 25 commits behind (bound 20) has no `behind` signal, or if one 19 commits behind gets one. `behind` is added to `SIGNAL_KINDS`, and a test fails if `land-check`'s `signal_kinds` doesn't name it.
2. `[land] behind` is read only from the base branch's `.sdlc/factory.toml` by `_land()`, as `batch` and `moves` are. It must be a whole number greater than 0, and the default is 20. Any other value warns and the default is used. A test sets `behind = 5` in the change's checkout and not on the base branch, and fails if the bound in use is 5.

**A gate ejection keeps its resolution**

3. When `resolve --onto` stops on a conflict in a train, it reads the stage-2 and stage-3 blob ids of each conflicted path (`git ls-files -u -z`) before any agent runs, and keeps them on the change's entry in the train state (`conflict`). They are never read at `--continue`. A test has a resolver `git add` its files before `resolve --continue`, and fails if the recorded ids are not the ones from the conflict.
4. `resolve --continue` in a train writes `runs/land-resolution`. Its first line is `land-<n>`, followed by one line per conflicted path: the path, its two stage ids from R3, and the blob id of the resolved file (`git hash-object -w`). It appends the file's line to the records ledger before writing the file. It stages the file with the other `RESOLVE_RECORDS`. If R3's ids aren't in the state (outside a train, or a state from before this change), it writes nothing. A test fails if the stacked commit lacks the record, or if the record isn't `vouched()`.
5. `train --eject` keeps `runs/land-resolution` in the change's pre-train commit when the cause is `gate`. `train --stop` also keeps it. When the cause is `review` or `refusal`, the record is removed before `_amend_record()`, so a resolution a reviewer stopped on is never replayed. Tests fail if a gate-ejected change's branch head lacks the record, or if a review-ejected one still has it.
6. On a later stack, `resolve --onto` replays a resolution only when every condition holds:
   - the change's pre-train commit holds a vouched `runs/land-resolution`;
   - every conflicted path is in it, with the same stage-2 and stage-3 ids;
   - each path has both stages (so no modify/delete);
   - every result blob exists.

   It then writes each resolved file from its blob as bytes, stages nothing, and marks the entry `replayed`. The train's reading then names `resolve` with `replayed: true`, and `train --run` skips `agent --task train-resolve` and runs only `resolve --continue`, as `fix` skips `--ask` once `asked`. If any condition fails, nothing is written and the step is today's `resolve`. A test runs a train, ejects the change on a gate fault, lands it again over the same conflict, and fails if a `train-resolve` agent call is made or the stacked tree lacks the resolution. A second test changes one side's blob and fails if anything is replayed.
7. A replayed resolution is still a resolved conflict. `resolve --continue` writes `runs/land-resolved` as usual, so `resolution_signals()` reports it until the round's review passes, and the landing round reviews it at the run's depth. `land_verdict()` doesn't ask a replayed round for a resolver's report. A test fails if a replayed round's verdict stops because there is no `build/land-<n>.md`, or if the signal is missing before the review passes.

**A fix for each change**

8. `train --begin` accepts `--fix NNN=R<n>` more than once (`action="append"` in `cli_train`, a list through `cmd_train` and `_train_begin`). Each fix is stored on its own change's entry in the train state. The `fix` step for a change is taken as soon as that change is stacked and before any gate, as one fix is today. A test begins a train of two with one fix each, and fails unless both `land-fix --ask` / `--commit` pairs run, each before the tip's gate.
9. `--begin` refuses with one reason each when:
   - two `--fix` name the same change;
   - a `--fix` names a change not in the batch;
   - a `--fix` is given without `--by person`;
   - an id isn't a ticked `(person, fix)` line in that change's `decisions.md`.

   Nothing is written on a refusal. Each case has a test.
10. A train state written before this change, with a top-level `fix`, still resumes: its reading treats that fix as its change's. `_train_fix()` marks it on whichever form the state holds. A test resumes from such a state and fails if its fix isn't made, or is made twice.
11. `--begin`'s output names `fixes`: a list of `{change, ask}`, one per fix, in batch order. `tests/test_train.py`'s test of the output is updated to match, and fails on the old `fix` key.
12. The land skill's Step 2 and Step 3 say `yes, with a change` may ask a fix for one or more changes, written as one `decisions.md` line per change and one `--fix <NNN>=R<n>` per change. A `checks.md` section greps `plugins/factory/skills/land/SKILL.md` for that wording and fails while it still says "a fix to one change".

**Checks that survive a rewrap**

13. The prompt line in `templates/checks.md` for a check's command says that a check pinning prose greps a short token, or joins lines first (`tr '\n' ' ' < <file> | grep -qF '…'`). `tests/test_defaults.py` already requires the builder's brief to carry that template verbatim, so the builder's brief changes with it. `.sdlc/setup.json` is re-recorded, so `sdlc.py drift` reports nothing. A `checks.md` section greps both files for `joins lines first`, and the gate fails while `drift` reports the template.
14. `plugins/factory/agents/reviewer-test.md`'s check bullet says that a check grepping a phrase of several words as one line of a prose file is a CHANGE, because a rewrap breaks it while the text is still there. A `checks.md` section greps for it.
15. A test in `tests/test_land.py` runs two checks through the runner `sdlc.py accept` uses (`acceptance()`) on a file whose phrase is split across two lines. It fails unless the check written to R13's rule passes and the single-line grep fails, which shows the rule does what it says.

**Docs**

16. `plugins/factory/README.md` gets `behind = 20` in its `[land]` block, with its comment. It also says `--fix` repeats once per change and that a gate ejection keeps its resolution for the next stack. `docs/REFERENCE.md`'s `[land]` sentence names `behind`. `_land()`'s docstring and warning name `behind`. A `checks.md` section greps each one.

## Design

**The `behind` signal (R1, R2).** `factory.DEFAULTS["land"]` gains `"behind": 20`, and `_land()` accepts it next to `batch` and `moves` (whole number > 0, else a warning). `land_signals()` gets the count from `cmd_land_check()`, which already has `base` and the worktree for each change. The count is `rev-list --count refs/heads/<change>..refs/heads/<base>`. The shared paths are `factory._changed_paths(worktree, base)` intersected with `diff --name-only -z <merge-base> <base>`, read with `-z` and compared as POSIX paths (REVIEW.md: *A path compared as text between two sources*). It adds `add("behind", text)` only when the count is at or above the bound. The signal is advice only: it doesn't exclude the change, and autopilot weighs it as `RISK_OTHER` (autopilot.py line 195 maps every `SIGNAL_KINDS` entry by default), so no autopilot code changes. The bound counts commits, not imports, because the plugin can't see which files a host's tests import. The shared paths in the text are what the person can actually read.

**Keeping a resolution (R3–R7).** Four pieces, each in `landing.py`:

- *At the conflict* (`cmd_resolve`, `--onto` branch, where `files` is non-empty): read `git ls-files -u -z` once, and store `mine["conflict"] = {path: [stage2, stage3]}` in the train state, which is in the git common dir and not a tree. This happens before the train names `resolve`, so no agent's `git add` can move what is read.
- *At `--continue`*: before `git add` stages anything, `hash-object -w` each resolved file. Then, if `mine["conflict"]` is set, append the record's ledger line, write `runs/land-resolution`, and add it to the records staged with `own`. Then clear `conflict` and `replayed` from the entry. The blob is unreferenced until the record names it, the same precedent as ship's deep-diff rounds. If `git gc` prunes it, the replay simply doesn't happen (R6's last condition).
- *At ejection*: `_put_back()` already checks out the folder from the stacked commit (`kept`), so the record comes back with the other records. `_train_eject()` deletes it when `cause` is `review` or `refusal`, before its `_amend_record()`. `_train_stop()` leaves it. Both clear `conflict` and `replayed`.
- *At the next stack*: in `--onto`'s conflict branch, `_replayable(root, folder, mine, files)` reads `git show <pre>:<folder>/runs/land-resolution`, checks it is `vouched()`, and checks every condition in R6. Only if all of them hold does it write each path with `git cat-file blob` output (bytes mode, so the text-mode Windows rule doesn't apply and the bytes are exact). It then sets `mine["replayed"] = True`. In `_train_reading()`, the `_rebasing(tree)` branch passes `replayed=bool(mine.get("replayed"))`. `_run_one()` skips the `agent` command of `RUN_STEPS["resolve"]` when `replayed`, using the same mechanism `fix` uses for `asked`. `TRAIN_STEPS` and `RUN_STEPS` keep their names, and the land step record still says `stack`, so the board needs no new step.

`--continue`'s checks don't change for a replay: no markers, nothing outside the conflicted files, and the register's dropped entries. `land_verdict()` reads `mine`'s replay from the record and doesn't count a missing resolver report as a stop for that round.

**Fixes (R8–R12).** `cli_train`'s `--fix` gets `action="append"`. `_train_begin()` validates each fix as today, refuses a second fix for the same change, and stores `{"ask", "round", "done"}` as `mine["fix"]` on each change's entry. It no longer writes a top-level `fix`. In `_train_reading()` step 2, `mine.get("fix")` replaces `state.get("fix")`, falling back to a top-level fix whose `change` is `name`. `_train_fix()` writes to whichever of the two holds it. The output is `fixes`, a list.

**Checks (R13–R15).** These are text edits. `templates/checks.md` and the builder's block move together (pinned by `test_defaults.py`), then `sdlc.py record` runs from the change's checkout. R15 runs both commands through `acceptance()` against a scratch file, so the rule is tested by running it, not by reading it.

## Contracts touched

- **Agents edit only what they're given; no agent commits.** A replay is the script writing exactly the conflicted paths that `--onto` found, and `--continue` checks and commits them as before. No agent writes anything new.
- **A record is read only while the records ledger vouches for it.** `runs/land-resolution` decides what content goes into a tree, so it is written ledger-first and replayed only while vouched. An agent that edits it in a later build round makes it unvouched, and nothing is replayed.
- **Writes before a WAIT (seven).** None is added. Every new write happens in the train, after the yes. `land-check` stays read-only.
- **State in the git common dir with no WAIT.** `conflict` and `replayed` go in `TRAIN_STATE`, which is already there. Nothing new goes in a tree outside the change's own folder.
- **`train --run` runs `RUN_STEPS` and no other command.** It runs fewer commands on a replay (the agent is skipped) and never a new one.
- **Factory config is read from the base branch** (`_land()`), so a change can't raise its own `behind`.
- **Windows.** Blobs are read and written as bytes. Any text record is written with `newline="\n"`. Paths come from `-z` listings and are compared `as_posix()`.
- **Shipped docs and `setup.json`.** The `templates/checks.md` edit stays a `<…>` prompt inside its section, and `sdlc.py record` runs, or `drift` fails the gate.
- **`tests/test_modules.py`'s rule that no core file names a factory record.** Core doesn't read the new record, and `factory_records.py` isn't touched.

No invariant needs to change.

## Alternatives rejected

- **`git -c rerere.enabled=true` on the train's rebases.** Its cache covers the whole repo and isn't tied to a change or to the cause of an ejection. A resolution a reviewer stopped on can't be forgotten once its conflict state is gone, so it would be replayed. Its replays aren't vouched records either.
- **Keep a ref to the ejected stacked commit and rebase from it next time.** That adds a ref namespace to a host's repo and carries the old stack's records forward. It also conflicts again wherever the base has moved, which is exactly the case that matters.
- **Rebase a far-behind change before `land-check`'s question.** That would move the branch before the yes, an eighth write before a WAIT. `fresh` is `held` at `stage: build` on purpose: the change's rounds were gated on the base they had.
- **A far-behind bound by "files its tests import".** That depends on the language. The plugin knows nothing about what a host builds, and the signal already lists the shared paths for the person to read.
- **Detecting a rewrapped grep when `accept` fails.** That means parsing shell to guess intent, and it would still fail after the train stopped. Preventing it in the brief and the review is cheaper and certain.
- **Several fixes for one change.** One `decisions.md` line can hold several asks in the person's words, and one fix round per change keeps `land-fix`'s round accounting as it is.

## Verification

- `./check.sh`: ruff clean, format clean, every test passing, `claude plugin validate --strict` passing.
- `uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_defaults.py -n auto`: the new tests for R1–R11 and R13–R15 pass.
- `uv run --quiet --script scripts/sdlc.py drift` from the change's checkout reports nothing after `record`.
- `uv run --quiet --script scripts/sdlc.py accept <NNN>` passes the sections for R12–R14 and R16.
- **The person's:** land a real batch of two changes with one fix each through `/sdlc-factory:land`, and confirm both fixes are made in one train. When one ejects on a gate fault, confirm its next landing replays the resolution with no resolver session in `runs/costs`. Both need live agent sessions, so they are paid runs, not requirement checks.

## Boundaries

- **Always:** gate and review a replayed resolution like any resolution, and read the far-behind bound and every fix's id from the base branch and `decisions.md`, never from the command line's words.
- **Asks first:** nothing new. The `behind` signal puts the batch in front of the person through the existing question, and `leave one out` stays theirs.
- **Never:** rebase or rebuild a change before the yes, replay a resolution a review or refusal ejected, replay part of a conflict, or touch a host's git config.

