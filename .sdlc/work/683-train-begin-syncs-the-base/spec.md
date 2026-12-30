---
id: 683
slug: train-begin-syncs-the-base
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 683 — A train's begin syncs the base instead of asking for a hand pull · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-30-12

Every test below runs against a scratch repo whose `origin` is a local bare repo, or a fake `gh`. None reaches a real remote.

1. R1. `sdlc.py pull-base` exists. It asks `trunk_refusal()` first. Then it calls `closing.pull_base()` on the main checkout, from whatever checkout it was run in, and prints `{"pull": <the report, or null where [release] remote isn't a remote here>, "line": <sdlc.pull_line() of it, or null>}`. It exits 0 for every state (`current`, `pulled`, `ahead`, `left`) and exits 1, with `why`, only on a trunk refusal. A test in `tests/test_base_pull.py` covers each of these cases and fails if any differs:
   - behind: pulled to the remote's tip;
   - current;
   - ahead: left as it is;
   - diverged: `left`;
   - a dirty main checkout: `left`;
   - no remote: `pull` null;
   - run from a change's worktree: the main checkout's base is pulled.
2. R2. `pull-base` adds no pull logic of its own. A test that stands in for `closing.pull_base()` fails if the command's `pull` isn't the stand-in's report unchanged. The same test asserts that `pull-base` is in `COMMANDS` and in none of `READ_ONLY`, `ALLOW_RULES` or `OWN_SCRIPT_CMDS`.
3. R3. Where the base branch says `land = "pr"`, `factory.py train --begin` runs `pull-base` through `factory._sdlc()` before `pr_refusals()` and before it reads the base's tip. When the local base is only behind, the train begins with no refusal. `base_tip` and `expected` are then the remote's tip, and `moves` is 0. `tests/test_land_pr.py`, starting from `_behind_theirs`, fails if begin refuses, if the local base isn't the remote's tip, or if a move is counted.
4. R4. Begin pulls nothing while a train is under way, or while `--by` is refused. The under-way check (read from `TRAIN_LIFECYCLE["begins"]`, as now) and the `--by` checks come before the pull. A test with a live train and a moved remote fails if the local base moved after the refused begin.
5. R5. Where the base lands locally, begin runs no `pull-base`. `test_a_local_train_runs_close_alone`'s list of `sdlc.py` calls fails if it holds `pull-base`.
6. R6. Begin's JSON `pull` list starts with begin's own pull: an entry with `change: null`, the report and its `line`, present when the state is `pulled` or carries a `why`. Each bring-up's entry follows, as today. A refusal's JSON carries `pull` too. A test fails if a pulled base's begin output lacks the entry, or if a `current` pull adds one.
7. R7. A base the pull leaves alone is refused by `pr-check`'s `base branch` line as today. That covers a base that is ahead or diverged, a main checkout that is dirty or has another branch out, and a remote that can't be read. The refusal is then followed by the pull's `line`, which carries its `why` and any hand command. No train state is written. A test parametrized over diverged and dirty-main fails if the refusal lacks the pull's `why`, if the local base moved, or if `read_train()` isn't None.
8. R8. If `pull-base` can't run or prints no JSON, begin is not refused for that alone. It records a `pull` entry with `state` `left` and `why` saying so, then goes on to `pr_refusals()`. A test stands in for `factory._sdlc` on `pull-base` returning `(1, None, "…")`. It fails if begin refuses while the base is current, or begins while the base is behind.
9. R9. When the local base is only behind, `pr-check`'s `base branch` line carries `"behind": true`. Its `do` names `sdlc.py pull-base` as the way on, with `git pull --ff-only` as the plain-git one. No other base line carries the key. A test in `tests/test_pull_request.py` fails if a behind base lacks the key, or if an ahead base, a remote with no such branch, or an unreadable remote has it.
10. R10. `land-check` doesn't refuse on a base line marked `behind`. It gives its batch and question, and its `shown` gains one line saying `<base>` is behind `<remote>`'s and that `train --begin` pulls it first. Every other unmet or unknown prerequisite still refuses as now, and land-check without `--asking` still writes nothing. `test_an_unmet_prerequisite_refuses_before_the_question` keeps its other three cases. The `_behind_theirs` case moves to a test that fails if land-check refuses, if its `shown` lacks the line, if `git status` or the refs changed, or if the begin that follows doesn't pull and begin.
11. R11. An autopilot landing whose base is only behind begins its train. `autopilot.land_batch()` runs its `land-check` and `train --begin --by autopilot` with the base behind under `land = "pr"`. A test in `tests/test_autopilot.py` fails if the batch is held for a `train --begin` refusal or the base isn't pulled. The loop after begin may be stood in for.
12. R12. The docs say what the code now does. `checks.md`, section *The docs name the train's pull*, prints a matching line from each of these places, and finds no claim left that the train or land-check refuses a base only behind:
    - `docs/REFERENCE.md`'s *Starting from the remote's base* and *A factory landing*;
    - `plugins/factory/README.md`'s line on `fresh` and the pull;
    - `AGENTS.md`'s sentence on the pull of the local base;
    - `plugins/factory/skills/land/SKILL.md`'s `pull` paragraph, which now also relays a refusal's `pull`;
    - `pr.md`'s *Before the question*.
13. R13 (nit 2026-12-30-12). `sdlc.py survey` takes bare paths as `--paths`. `survey tests/test_train.py` gives the same JSON as `survey --paths tests/test_train.py`, and bare paths given beside `--paths` are joined to them. A test in `tests/test_retro.py` parses both forms through `sdlc._parser()` and fails if they differ. The skill's `argument-hint` shows `[<path>…]`, checked by the `checks.md` section *Survey's hint shows a bare path*.

## Design

**The command.** `pull-base` is registered in `sdlc.py` next to `base` in `HELP_ORDER`. Its body is four steps:
- `main_root(root)`;
- `load_config()`;
- `trunk_refusal()`, as every command that writes asks first;
- `closing.pull_base(main, cfg)`, printed with `pull_line()`'s text.

It adds no rule about when the base may move. That stays `pull_base()`'s alone:
- forward only, and only to what the remote holds;
- only from a clean main checkout that has the base out;
- by `merge --ff-only` under `_main_lock()`;
- in the plugin's own repo, a range touching `RUNNING_CODE` is left for the person.

The pull's own outcomes are never a refusal, so the exit is 0 whatever the state. The name follows the function it runs. `sync` is taken by mirroring a change to its issue.

**The train's begin.** `_train_begin()` is reordered and runs these steps in order:
1. `by_refusal()`.
2. The under-way check from `TRAIN_LIFECYCLE["begins"]`, and the `--by` value check. Both move up, so nothing moves while a train is live.
3. Where `landing.through_pr(main)`, `factory._sdlc(["pull-base"], main)`. Its report becomes begin's own `pull` entry (`change: null`, plus `line`). Unreadable output becomes a `left` entry with the reason (R8).
4. `landing.pr_refusals(main, pull=report)`, strict. A refusal emits `{"refusals", "pull"}`.
5. The base and the ready batch, as today.
6. The tip read at the existing `rev-parse`, which now follows the pull.

The tip is recorded after the pull, so the pull is never a counted move. `_bring_up_behind()` and its own pulls are unchanged. Their entries follow begin's in `pull`, and the re-read of the tip after them stays. The factory still makes no network git call of its own: the pull is core's, reached through `_sdlc()`, as `pr-check` already is.

**pr-check and land-check.** `closing._base_line()` already tells "behind" apart: the remote differs and the local base has no commits the remote lacks. That line now carries `"behind": true`, and its `do` names `sdlc.py pull-base`. `landing.pr_refusals(root, *, behind_ok=False, pull=None)` behaves as follows:
- `behind_ok`: skips a line marked `behind`. Only `cmd_land_check()` passes it, so autopilot's `land_batch()` gets it too through its own `land-check`.
- `pull`: when the pull left the base as it was or found it ahead, the `base branch` refusal gets the pull's `line` appended.

Everything that pulls nothing keeps calling it strictly: begin after its pull, autopilot's `preview()` and `begin_refusals()`, and `land --close`.

The marker comes from an `ls-remote` against a possibly stale remote-tracking ref, so it can call a diverged base "behind". That is safe: land-check only lets the base through to the question, and begin's strict `pr-check` after `pull_base()` has the final word. Land-check's `shown` names the pull, so the person's yes and `LAND_SHOWN` see it.

**Known limit.** Each change's far-behind signal is read against the local base as it stands at the question. A change that the pull pushes past `[land] behind` is brought up at begin without the question having named it, as can already happen when the base moves between the question and begin. Raised in the questions.

**The nit.** `cli_survey` gains a positional `path` with `nargs="*"`, and passes `[*(args.paths or []), *args.path] or None` to `retro.cmd_survey()`. The skill passes its arguments as given, and its `Bash(… survey *)` rule already covers a bare path. Only the `argument-hint` text changes.

**Boundaries.**
- Always: begin pulls only through `pull-base`, only under `land = "pr"`, and only once no train is live.
- Asks first: nothing new. The pull runs behind the landing's yes, or the person's own command.
- Never:
  - a stash, merge, rebase, reset or push;
  - a pull from `land --close`, a rerun of `train --run`, or autopilot's preview or run begin;
  - any change to `pull_base()` itself.

## Contracts touched

- **Writes before a WAIT.** The pull is 681's named exception, unchanged. Here it runs after the landing's yes, which covers it, so the count of eleven doesn't change. `AGENTS.md`'s sentence on the pull gains `pull-base` and the train's begin (R12).
- **`READ_ONLY` and `ALLOW_RULES`.** `pull-base` writes a branch, so it is in neither. It isn't in `OWN_SCRIPT_CMDS` either, since ship never runs it from a change's worktree (R2).
- **The factory runs no network git call and never imports `sdlc.py`.** It reaches the pull through `factory._sdlc()` and reads JSON only. The `line` is core's text, relayed and never parsed.
- **No git call names `main`.** The base comes from `cfg["git"]["base"]` and `factory._base()`.
- **A command that writes asks `trunk_refusal()` first.** `pull-base` does.
- **Lifecycle tables.** Begin's guard is still read from `TRAIN_LIFECYCLE["begins"]`, only earlier.
- **Sensitive paths.** `closing.py` (`_base_line()`) and `train.py` (`_train_begin()`) are under `[review] sensitive`, so the review is the heavier one. `pull_base()` isn't edited, and `test_modules`' pin on it still holds.
- **The scripts run on Windows.** No new subprocess outside `_sdlc()` and `pull_base()`, both already UTF-8. Paths come only from `pull_base()`'s own `as_posix()`.
- **Two versions of the code in one run.** Begin calls the factory's own version of `sdlc.py` (`sdlc_path()`), as it already does for `pr-check`. In this repo read in place, `pull_base()` leaves code under the running plugin to the person.
- **A stand-in with the old signature.** `tests/test_train_lifecycle.py` stands in for `pr_refusals` as `lambda root: []`, which the plan updates to take the new keywords.

## Alternatives rejected

- **Removing the `base branch` line from `pr-check`** (the subtraction). A base that is ahead or diverged must still refuse. Setup's landing question and `land --close` also read the line.
- **Letting `pr-check` pull.** It reads the remote and GitHub and changes nothing, and setup and close rely on that.
- **Letting `land-check` pull before the question.** Its plain run is Step 0's reading and autopilot's, so every reading, a no included, would move the base. It would stop being read-only but for `--asking`. Telling begin's coming pull in `shown` gives the yes the same information without the write.
- **Reusing `sync`.** It mirrors a change to its issue: another job, and another command's contract.
- **The factory fetching and fast-forwarding itself.** It would be a network call of the factory's own, and a second copy of `pull_base()`'s rule.
- **Getting the pull through `sdlc.py base` on a change.** That moves the change's branch. A pull alone must move nothing else.
- **Pulling at every train step, or on a rerun after a stop for a moved remote base.** A pull while a train is live is a move, counted and re-gated. `land --close`'s stop for that is the honest reading. Begin only, as the intent recommends.
- **Pulling at begin where the base lands locally.** Under `land = "local"`, `pr_refusals()` asks nothing, and seed 2026-12-30-5 is about a local landing reading the remote before its merge. Doing it here as well would give that seed's question two answers.

## Verification

Run, from the change's worktree:

```bash
uv run --group dev pytest tests/test_base_pull.py tests/test_land_pr.py tests/test_pull_request.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_retro.py -q -n auto --dist worksteal
./check.sh
```

Healthy: every test passes, `./check.sh` ends green, and `sdlc.py drift` reports nothing. Then each section of `checks.md` through `sdlc.py accept`.

Only a person runs these:
- The skills' cases for `plugins/factory/skills/land/` (`sdlc.py run-cases`), a paid run, since the land skill's text changes.
- On a host whose base branch has `land = "pr"`, with a teammate's commit on the remote's base: `/sdlc-factory:land`. Healthy means:
  - the question doesn't refuse, and its preview says the base is behind and begin pulls it;
  - after the yes, begin reports `pulled   <base> to <remote>'s: …` and the train begins;
  - with the main checkout dirty instead, begin refuses on `base branch` with the pull's `left` line beside it.

