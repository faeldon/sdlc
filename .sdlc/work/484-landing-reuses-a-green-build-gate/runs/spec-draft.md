---
id: 484
slug: landing-reuses-a-green-build-gate
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 484 — A landing reuses a change's green build gate when the base moved by the register alone · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What I took as given, each checked in this checkout's code:

- **A build round's gate runs on the uncommitted worktree.**
  - Its record names the build by `build_hash()`, a hash of the round's report and snapshot. It names no commit and no base (`_gate_step()`, `factory.py`).
  - So no record today can show that a landing commit's tree is the tree a round gate passed. That is why `_train_gate()` gates a train of one that never moved (its comment cites 217).
- **`worktree_tree()` (`factory.py`) can already record the tree.** It writes the worktree as a git tree object, with untracked files and without ignored ones, through a temporary index, and dirties nothing. Patch rounds use it for `BASE-TREE:`.
- **427 already reuses a green build at the landing, in this exact shape.**
  - `_reusable_build()` decides.
  - `_reuse_build()` appends a vouched PASS attempt with `Exit: reused`, a `Reused:` line and no `Seconds:`.
  - `_train_build()` notes `reused` once in the reading, and `_run_steps()` prints it.
- **`./check.sh --round` is `./check.sh` with pytest told `--round`.**
  - That leaves out the `tmp_path` tests `tests/round_gate.py`'s `left_out()` names for `SDLC_CHANGED`.
  - So, on the same tree and with the same `SDLC_CHANGED`, what the round left out is exactly those tests.
  - Ruff, the format check and `claude plugin validate` already ran in the round.
- **`Sdlc-Landed: by=<who> …` is written by `land`, before any gate runs** (the commit-message builder, `landing.py`).
  - `_relanded_by_person()` already rewrites that line at `land --close`, keeping its other keys. It does this with a message-only amend (`commit --amend --only`), before `_amend_record()` amends the records in with `--no-edit`.
  - `metrics.parse_trailers()` reads any `key=value` on the line into `landed`, so a new field needs no parser change.
  - The retrospective's `_pipeline()` already reads each change's `landed` and its committed landing records (`factory_records.pipeline_counts()`). It already reads its `ready_wait` (`Sdlc-Lead`, via `lead_view()`).
- **A `[commands]` key `sdlc.py` doesn't know is a warning** (`load_config()`), so a new key goes into `CONFIG_KEYS`. `defaults/` carries no `[commands]` keys, so no `sdlc.py record` is owed.

1. **R1. A round gate records the tree it passed.**
   - Every attempt of a build round's gate (`build/round-<N>.gate.md`) and of a patch round's gate (`build/patch-<k>.gate.md`) gets a `Worktree: <tree id>` line: `worktree_tree()` of the change's checkout, taken inside the slot just before the check runs.
   - An attempt whose scope is `round` also gets `Changed: <sha256>`, the digest of the exact `SDLC_CHANGED` text it was told.
   - When git can't write the tree, the line is left out and the verdict is unchanged.
   - A landing gate or build attempt gets neither line.
   - `read_gate_file()` returns `worktree`, `changed` and `reused` for each attempt (None when absent).

   Check: a test in `tests/test_factory_gate.py` fails if a round or patch attempt lacks `Worktree:`, if a round-scope attempt's `Changed:` isn't the digest of the paths it was told, or if a `--land` attempt carries either line.
2. **R2. One function decides a reuse.** `landing.reusable_gate()` is the only function that decides. It returns the attempt a landing gate may stand on, or None. It finds one only when all of these hold:
   - (a) The gate step is for change `X`, at its stacked commit `S`.
   - (b) No live change calls for `[commands] build` (`build_due()`).
   - (c) `X` resolved no conflict while stacking: no `runs/land-resolved` in its folder, and no `conflict` or `replayed` in its train state.
   - (d) Reading `X`'s vouched round and patch gate records newest first (patch rounds by `k` descending, then build rounds by `N` descending, attempts newest first), the first attempt passes three tests. Its `Worktree:` tree is one git still holds. That tree differs from `S`'s only in the register (`INBOX`) and in `X`'s own folder. And the attempt is a PASS with `Tree: unchanged`.
   - (e) That attempt's `Command:` is the base branch's current `check` (scope `full`) or its current `round_check` (scope `round`).

   An unvouched record is skipped: never reused, never a stop. An attempt with no `Worktree:` line, written before this change, never matches.

   Check: a parametrized test in `tests/test_train.py` fails if a reuse is found when:
   - the base moved by code;
   - a conflict was resolved while stacking;
   - a build is due;
   - the record isn't vouched;
   - the newest matching attempt is a FAIL;
   - the command changed;
   - the tree object was pruned;
   - the record has no `Worktree:` line.

   It also fails if no reuse is found for a train of one whose base moved only by an `inbox-commit`.
3. **R3. A full-scope reuse runs no gate.** When `reusable_gate()` returns a full-scope attempt, the train reading runs no command. It writes a PASS attempt to `X`'s `build/land-<n>.gate.md`:
   - `Build:` the stacked commit, so `_read_gates()` reads it as the tip's PASS;
   - `Exit: reused`;
   - `Reused: <round-N|patch-k> attempt <i>, tree <id16>`;
   - no `Seconds:` line.

   The attempt is vouched in the records ledger before it is written, as `_reuse_build()` does. If it can't be vouched, the train stops and says why, writing nothing.

   Check: a test in `tests/test_train.py` lands a train of one whose base moved by an `inbox-commit` alone, with a full-scope round gate on its tree. It fails if `train --run` runs a `gate` step, if the record lacks `Reused:` or isn't vouched, or if the change doesn't close.
4. **R4. A round-scope reuse runs only what the round check left out.** This applies when:
   - `reusable_gate()` returns a round-scope attempt;
   - the base branch names `[commands] land_rest`;
   - the digest of the landing's own changed-path list (`_changed_with_fork()` in `X`'s checkout) equals the attempt's `Changed:`.

   Then `gate <NNN> --land` runs `land_rest` in place of `check`, through `_run_check()`. It is told that list in `SDLC_CHANGED` and the base tip in `SDLC_FORK` (`ROUND_ENV`). Its attempt is marked `Scope: land_rest` and carries the `Reused:` line, and its JSON says `scope: land_rest` and `reused`. A red attempt is a red gate, read as today: bisected, then the change at fault ejected. Without `land_rest`, or with a different digest, `gate --land` runs `check` as today.

   Check: tests in `tests/test_train.py` fail if:
   - with `land_rest` set and the digests equal, the gate runs `check`;
   - with `land_rest` unset or the digest different, it runs `land_rest`;
   - a red `land_rest` attempt lets the change close.
5. **R5. Every other gate runs `check` as today.** That covers every gate the reading names that `reusable_gate()` doesn't settle. In a train of two or more, the tip's stack holds the earlier changes' code and folders, so its tree never matches.

   Check: a test in `tests/test_train.py` fails if a train of two reuses the tip's own round gate at the tip, even though that gate passed on the tip's own tree. The existing train-of-one tests, built with no `Worktree:` lines, pass unchanged.
6. **R6. The run says which gate was reused.**
   - The train reading that settles the tip by a reuse (R3), or finds its passing attempt was a `land_rest` run (R4), carries `gate_reused: {change, from, attempt, tree, ran}` once. `ran` is None, or the `land_rest` command.
   - `train --run` prints `train: gate reused from <from> on <change>` to stderr, and its exit JSON lists every one in `gates_reused`.
   - `runs/land-train.md` adds a `REUSED GATE: <from> attempt <i> tree <id12>` line, plus ` then <command>` for a `land_rest` run, after its `TIP GATE:` line. Its `GATE:` lines are unchanged, so core's `TRAIN_GATE_RE` reads them as before. It is amended into the change's commit with the gate record, as today.

   Check: a test in `tests/test_train.py` fails if any of these is missing for a reuse, or present for a train gated by `check`.
7. **R7. `land_rest` is a known key.** `[commands] land_rest` is in `sdlc.py`'s `CONFIG_KEYS["commands"]`, default None. The factory reads it only from the base branch (`_base_command()`), as it reads `round_check`.

   Check: a test in `tests/test_config_resolution.py` fails if a config naming `land_rest` gets an `unknown key` warning, or if the factory reads it from the change's checkout.
8. **R8. This repo's own remainder.**
   - `./check.sh --rest` runs pytest alone, told `--rest`.
   - Under `--rest`, `tests/conftest.py` selects exactly the tests `round_gate.deselect()` leaves out for the same `SDLC_CHANGED`.
   - When that set is empty, `--rest` exits 0 having run nothing.
   - `./check.sh` still refuses any other argument.
   - `.sdlc/config.toml` sets `land_rest = "./check.sh --rest"`.

   Check: tests in `tests/test_round_gate.py` fail if, for any `SDLC_CHANGED`, the tests `--round` keeps and the tests `--rest` selects overlap or don't add up to the whole suite, or if `--rest` with nothing left out exits non-zero.
9. **R9. The landing's question names the reuse.** When the batch is gated, the gate clause of the land question (`landing.py`, the builder of the question text) says two things: a change alone on the base whose build gate passed on the tree that lands has that gate reused, and what a round check left out runs. The words are a constant beside `BEHIND_SAID`. The question names it whenever it gates, since whether a reuse happens is decided after the yes, as the base moves.

   Check: a test in `tests/test_land.py` fails if a gated question lacks the constant, or an ungated one carries it.
10. **R10. Core reads the new attempts.**
    - `factory.py`'s `SCOPE_RE` and `scripts/factory_records.py`'s copy both read `round` and `land_rest`, pinned equal by `tests/test_hand_gate.py` and `tests/test_modules.py`.
    - Core's `read_gate_attempts()` reads a reused attempt with `seconds` None.
    - The retrospective's land gate seconds count only attempts that ran.

    Check: a test in `tests/test_retro.py` fails if a reused attempt adds seconds, or if a `land_rest` attempt reads as scope `full`.
11. **R11. Each landed change's commit records how it was gated.** At `land --close`, before the records are amended in, the change's `Sdlc-Landed:` line gets `gate=<kind>`, written last, replacing any `gate=` already there. It is a message-only amend, as `_relanded_by_person()` makes. `<kind>` is read from the passing attempt that covers the change: in a train, the newest PASS in `_train_took_part()`; outside one, the newest PASS in its own `build/land-<n>.gate.md`. The kinds:
    - `full`: `check` ran on the change's own stacked commit.
    - `reused`: the covering attempt is the change's own `Exit: reused` (R3).
    - `rest`: the covering attempt is the change's own `Scope: land_rest` (R4).
    - `train`: the covering attempt is on a later change's commit, an earlier gate at the train's tip.
    - `none`: the base branch names no `[commands] check`.

    With no covering attempt to read, the field is left out. A rerun of the close finds the field current and changes nothing. A close that goes back to `land` writes it again from the gate that then covers the change. `by=` rewrites keep it. The `Sdlc-Landed` format is extended, never redefined: `metrics.py`'s module docstring says that a reader names all five kinds, and that a line without `gate=` (every commit from before) is unknown, never a gate.

    Check: tests in `tests/test_land.py` fail if a closed change's commit lacks the right `gate=` in each of the five cases; if `_relanded_by_person()` drops it; or if a rerun of the close amends the message again. A test in `tests/test_metrics.py` fails if `parse_trailers()` doesn't return `landed["gate"]` as written, or returns any value for a line without it.
12. **R12. The retrospective counts how landings were gated, from history alone.** `factory_records.pipeline_counts()` also returns `train_size`, the `n` of the change's `runs/land-train.md` `TRAIN: k of n` line (None without one). `retro`'s `_pipeline()` `landing` part gains `gated`:
    - `kinds`: each of `full`, `reused`, `rest`, `train`, `none` and `unknown` counted over the changes a factory landing made (`landed.by` is one of the three values). `unknown` counts those whose `Sdlc-Landed` has no `gate=`. With `n`.
    - `alone`: the landed changes whose `train_size` is 1, of those with a train line.
    - `seconds`: the median seconds of the window's landing gate attempts that ran, `check` and `land_rest` apart.
    - `saved_s`: an estimate, labelled as one. It is `reused` times the median `check` landing gate, plus `rest` times that median less the `land_rest` median. It is null when a median it needs is unknown, never 0.
    - `ready_wait`: the median `ready_wait` and its `n` for changes that landed alone and for changes in trains of two or more, read from their `Sdlc-Lead`.

    The report prints one line from it under the landing figures. Every figure carries its `n` and is null with nothing to count, as `_pipeline()`'s are.

    Check: tests in `tests/test_retro.py` build a window of closed changes, some with each `gate=` kind, some without, and trains of one and of two. They fail if any count, `alone`, the seconds medians, `saved_s` or the `ready_wait` split differ from what the fixture holds; if a change without `gate=` counts anywhere but `unknown`; or if the report lacks the line.
13. **R13. The docs say what the landing gate now does and how it is counted.** Each of these names the reuse and drops "the landing always runs `check`" where that's no longer true:
    - `plugins/factory/README.md`: the gate bullet and *Records the script vouches for*;
    - `docs/REFERENCE.md`: *Three commands, three questions*, the config block's `land_rest` line, *Metrics* (the `gate=` field) and *Retrospectives* (the `gated` figures);
    - `plugins/factory/skills/land/SKILL.md`: the `gate` step;
    - `AGENTS.md`: the factory paragraph's "the gate run once at the tip";
    - `docs/CONTRIBUTING.md`: the `--round` paragraph;
    - `.sdlc/SDLC.md`: *The gate and the slow gate*, which already wrongly says a round's gate is `./check.sh` in full;
    - `.sdlc/config.toml`: the `round_check` comment;
    - `tests/round_gate.py`'s docstring and `check.sh`'s header comment.

    Check: the `checks.md` section *The docs name the reused landing gate*, whose `grep` commands fail if a named file lacks the new wording or still holds "The landing still runs `check`".

## Design

**What a round gate records (R1).** In `_gate_step()`, for a build round or patch round, `worktree_tree(root)` is taken right after `_git_forget()` inside the slot, beside `before = _landing_hashes(...)`. A PASS already requires that the check left every non-ignored path as it found it (`changed` empty), so the tree taken before the run is the tree that passed. `_round_command()` and `_patch_command()` already build the `SDLC_CHANGED` text. The attempt's `Changed:` line is its sha256, so the record never holds a list that can run to 16 KB. Old readers skip unknown lines.

**Why compare trees, not base moves (R2).** The gate tests a tree, so the reuse asks the one question that matters: is the tree that lands the tree that passed, but for the register and the change's own records? A `git diff-tree -r --name-only -z --no-renames <Worktree> <S>` listing every path as either `INBOX` or under `<work_rel>/<X>/` answers it. That listing:

- covers a base moved by the register alone, the intent's case;
- covers a commit and its revert, read as `register_only()` reads them ("their trees differ in INBOX or nowhere");
- refuses everything else: a base moved by code, an untracked file `land` left out of the commit, another change's folder in the stack, an `.sdlc/last-id` settled to another number.

So for Open question 2 the code gives the answer: only a change alone on the base can match. That is a train of one, a tip whose train mates were ejected, or a bisected prefix of 1. A resolved conflict and a due build are excluded by name (R2 b, c), as the intent's constraints ask, even where the tree would match.

**Which record counts (R2 d).** The newest attempt on the matching tree decides, so a later FAIL on the same tree (a flaky test) is never overruled by an older PASS. Patch rounds come after the build's rounds, so they are read first. Only vouched records are read. The hand gate's `build/gate.md` is never a source: it records no tree.

**Where the decision runs.** `reusable_gate()` lives in `landing.py`, next to `_reusable_build()`. Two callers use it:

- `_train_gate()`, before it names a `gate` step. For a full-scope attempt it writes the reused PASS (`_reuse_gate()`, shaped like `_reuse_build()`), re-reads the gates, and notes `gate_reused` in the state for the reading.
- `_gate_step()` with `--land`, to choose `land_rest` over `check` for a round-scope attempt. The reading's `gate` dict also says `rest: <command>`, so a step-by-step landing shows it before it runs.

`RUN_STEPS` is unchanged.

**The remainder (R4, R8).** `land_rest` is the host's contract: on the same tree and the same `SDLC_CHANGED`, `round_check` and `land_rest` together check everything `check` does. The digest comparison makes sure `land_rest` is told the same paths the round's check was. In this repo, `./check.sh --rest` gives pytest `--rest`, which keeps what `round_gate.deselect()` drops, and runs nothing else: the lint, the format check and the validate already passed on this tree in the round. pytest's exit 5 is read as a pass only under `--rest`, and only when `left_out()` is empty. Plain `./check.sh` keeps its no-tolerance rule.

**What the run leaves behind (R6, R10).** The reused or `land_rest` attempt and the `REUSED GATE:` line are amended into the change's commit by `_amend_record()`. A reused attempt has no `Seconds:`, so the board's and the retrospective's land gate seconds count only gates that ran.

**Tracking whether it paid off (R11, R12).** The record lives on the change's own commit, where `Sdlc-Landed` already says who landed it, so a later retrospective reads it from history with no state file.

- **Why the value is written at close, not at `land`.** `land` writes the line before any gate runs, so `gate=` can only be known at `land --close`, once the train's gates are settled.
- **How it is written there.** A message-only amend, the way `_relanded_by_person()` rewrites `by=`. The two can share one amend.
- **How the kind is read.** From the same covering PASS that `train_record()` names as `TIP GATE:`. For the change's own attempt, `Exit: reused` means `reused`, `Scope: land_rest` means `rest`, and anything else means `full`. An attempt on another change's commit means `train`. An ungated train means `none`.

On the retrospective side, `pipeline_counts()` gains the train's size from the committed `TRAIN: k of n` line. `_pipeline()` counts the kinds, sets the gate seconds by scope beside them, and splits `ready_wait` between changes that landed alone and changes in trains. A retrospective after the change can then say three things against the one before it: how often the reuse fired, about how much gate time it saved, and whether changes landed alone sooner.

`alone` counts `TRAIN: 1 of 1`. A train begun with two whose mate was ejected reads `1 of 2` and isn't counted as alone; the docs say so. That is a known undercount.

**Edge cases.**

- If the tree object was pruned by `git gc`, `diff-tree` fails and the gate runs.
- If `worktree_tree()` failed at the round, there is no `Worktree:` line and the gate runs.
- A reused attempt is never itself a source (`Exit: reused` attempts are skipped, as `_reused_attempts()` skips builds).
- A red `land_rest` at a train of one is the first red prefix: the change is ejected, as with a red `check`.
- If the message amend for `gate=` fails, the close stops and says why, as `_relanded_by_person()`'s failure does, before anything merges.

## Contracts touched

- **"Nothing lands less checked" changes wording, and this is the person's decision.** `docs/REFERENCE.md` (*Three commands, three questions*) and this repo's `.sdlc/config.toml` comment promise that the landing's gate "still run[s] `check`". After this change, a landing may run no command, or only `land_rest`. The guarantee becomes: nothing lands unless `check`, or `round_check` plus `land_rest`, passed on its tree as it lands, but for the register and its own folder. Approving this spec approves that edit.
- **Metrics trailers: extend, never redefine** (`scripts/metrics.py`'s docstring). `gate=` is a new field, last on the existing `Sdlc-Landed` line. `by=`, `impact=`, `proposed=` and `unreviewed=` keep their meaning and order. A line without `gate=` is unknown, never a gate. `parse_trailers()` is unchanged. Nothing is added to the `Close` commit's trailers.
- **Retrospectives are read-only, and unmeasured is never unused.** `gated` is computed from commits alone. A change without the field counts as `unknown`. `saved_s` is labelled an estimate and is null, never 0, when it can't be computed.
- **Records ledger** (`vouched()`, `RECORDS_LEDGER`). A reuse stands only on a vouched source record, and the reused attempt is vouched before it is written.
- **Writes before a WAIT.** None added. Every write, the message amend included, happens after the landing's yes, inside the train's reading, `gate --land` or `land --close`.
- **The factory runs a host's command only through `_run_check()`.** `land_rest` runs there, from the base branch's config alone.
- **Mechanism vs. policy.** The plugin knows only the `land_rest` key and its contract. `./check.sh --rest` is this repo's own value.
- **Landing is the one place the factory commits; `RUN_STEPS` bounds the loop.** The message amend sits in `landing.py` beside `_relanded_by_person()`. No step is added.
- **Core reads the factory's records only through pinned copies in `factory_records.py`.** `SCOPE_RE` widens in both. `train_size` reads with core's existing `TRAIN_RE`. `REUSED GATE:` doesn't match `TRAIN_GATE_RE`.
- **Two versions of the plugin's code in one run** (REVIEW.md). An older `landing.py` never reads `Worktree:` and writes no `gate=`, so it gates as today and its landings read as `unknown`. The new reader on old records finds no `Worktree:` and gates.
- **Windows** (`tests/test_windows.py`). The new git calls go through `_git_z()`, `_git_call()` or `_git_run()` (UTF-8, no shell). Record lines are written with `newline="\n"`.
- **`[review] sensitive`.** `landing.py` and `check.sh` are on this repo's list, so the change gets the full review depth.

## Alternatives rejected

- **Remove the landing gate** (the subtraction). This would land changes whose base moved by code, untested together. Where rounds run `round_check`, it would land tests no gate ever ran.
- **Remove `round_check`.** That gives back about 160 s a round to save about 240 s a landing.
- **Chain `register_only()` from a fork recorded at the round.** A base moved by the register alone doesn't prove the landed tree is the tested one, since `land` may not commit the round's tree whole. A tree comparison does prove it, directly.
- **Never reuse a round-scope gate (no new key).** Every round in this repo runs `round_check`, so the reuse would almost never apply where the intent's figures come from. It stays the behaviour for a host that sets `round_check` and no `land_rest`.
- **Reuse across a train of several.** No gate ever ran those changes together.
- **A new `rest` step in `RUN_STEPS`.** That widens the loop's fixed command list for a choice `gate --land` can make itself.
- **Track reuses from the train log or a counter in the git common dir.** That is outside history: lost with the clone, never in a host's commits, and not something a retrospective may read for a window. The change's commit is.
- **A new `Sdlc-Gate` trailer, or a field on the `Close` commit.** `Sdlc-Landed` already belongs to the landing and is already read beside the landing figures. A new line means a new parser branch, and the `Close` commit is written by core's close, which never reads a gate record.
- **Write `gate=` at `land`.** `land` runs before the gate, so the value isn't known yet.
- **Count reuses from the gate records alone, with no trailer.** A change whose train's tip was another change has no gate record of its own to say `train`, and the intent asks for each landing's kind.
- **The hand gate's `build/gate.md` as a source.** It records no tree.

## Verification

- `./check.sh`: ruff, the format check, the full suite and both `claude plugin validate --strict` runs, all green.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train.py tests/test_land.py -k "gate"`: the reuse, remainder, no-reuse, reporting and `gate=` tests pass (R2–R6, R9, R11).
- `uv run --group dev pytest -q tests/test_factory_gate.py tests/test_round_gate.py tests/test_config_resolution.py tests/test_modules.py tests/test_hand_gate.py tests/test_metrics.py tests/test_retro.py`: R1, R7, R8, R10, R11's parsing and R12 pass.
- `SDLC_CHANGED=README.md ./check.sh --rest`: runs only the `tmp_path` tests of `test_train.py`, `test_land.py` and `test_retro.py`, and exits 0.
- `SDLC_CHANGED=$'tests/test_train.py\ntests/test_land.py\ntests/test_retro.py' ./check.sh --rest`: runs no test and exits 0.
- `./check.sh --bogus`: prints the usage line and exits 2.
- `uv run --quiet --script scripts/sdlc.py config`: lists `commands.land_rest` as `./check.sh --rest`, with no `unknown key` warning.
- `uv run --quiet --script scripts/sdlc.py retro --metrics`: the report's landing figures show the `gated` line. Every change in the current window reads `unknown`, since none carries `gate=` yet.
- The `checks.md` section *The docs name the reused landing gate* passes under `accept` (R13).
- The person's, after the change lands:
  - Land the next factory change alone, on a base moved only by a filed seed. Its `build/land-<n>.gate.md` should show a `Scope: land_rest` attempt with `Reused:`. Its `runs/land-train.md` should show `REUSED GATE:`. `git log -1 --format=%B` on its commit should show `Sdlc-Landed: by=… gate=rest`.
  - At the next retrospective, compare `gated`'s `reused` and `rest` counts, `saved_s`, `alone`, and the `ready_wait` split against this one's.

