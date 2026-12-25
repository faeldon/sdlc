---
id: 572
slug: landing-gate-runs-remote
kind: spec
created: 2026-12-25
updated: 2026-12-25
---

# 572 — A landing gate that runs on GitHub · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

1. **R1. Two new keys, the core's.** `[commands] land_remote` and `[commands] bisect_remote` are in `sdlc.py`'s `CONFIG_KEYS["commands"]`, beside `round_remote`. Each is null by default and unset, the string when set, and never a warning. The factory reads each from the base branch alone (`_base_command()`), so a key set only in a change's own checkout never runs. `.sdlc/setup.json` lists both, written by `sdlc.py record`. Checks:
   - `test_land_remote_is_a_commands_key` and `test_bisect_remote_is_a_commands_key` (tests/test_config_resolution.py);
   - `test_land_remote_is_read_from_the_base_branch_alone` and `test_bisect_remote_is_read_from_the_base_branch_alone`;
   - `test_this_repos_setup_record_is_current` (tests/test_defaults.py) fails until the record is written.
2. **R2. The landing's full gate tries `land_remote` first.** This is where `gate <NNN> --land`, without `--build`, would run `check`: the gate is not leak-red, has no `land_rest` remainder, and is no bisected prefix. With `land_remote` set on the base branch, the gate runs it first through `_held_run()`. While it runs, the gate holds one agent slot (`kind: agent`, `step: remote-gate`, weight 1) at the landing's level (`land`), and the command is told an agent's share in `SDLC_CPUS`, never a gate's. Check: `test_a_remote_landing_gate_holds_one_agent_slot` (tests/test_factory_gate.py).
3. **R3. A bisected prefix tries `bisect_remote` first.** This is where the landing would run `bisect_check`, at a prefix below a red tip that `train.bisect_for()` gives. With `bisect_remote` set on the base branch, the gate runs it first, told the same `BISECT_ENV` (`SDLC_RED_GATE`, the tip's red record by absolute path, and `SDLC_RED_ATTEMPT`). It holds the same single agent slot at level `land`. Check: `test_a_remote_bisect_holds_one_agent_slot_and_is_told_the_red` (tests/test_train.py, beside 564's bisect tests).
4. **R4. A remote's own exit decides, but for 75.** On any exit of `land_remote` or `bisect_remote` but 75, the local command (`check` or `bisect_check`) never runs. The attempt records:
   - `Command:` the remote, its own `Exit:`;
   - its scope as it would have been: none for the landing's full gate, `Scope: bisect` with its `Bisects:` line for a prefix;
   - a line `Remote: <key>` (`land_remote` or `bisect_remote`);
   - PASS only on 0 with the tree as it found it.

   The gate's JSON carries `remote: <key>` and no `why`. Checks: `test_a_remote_landing_gate_decides_on_its_own_exit` and `test_a_remote_bisect_decides_on_its_own_exit`, each run on exits 0, 1 and 3.
5. **R5. Exit 75 falls back here, in the same attempt.** On either remote's 75 with the tree as it found it, the agent slot is let go and the local command runs on a gate's share (`kind: gate`, `step: gate`): `check` after `land_remote`, `bisect_check` after `bisect_remote`. The result is one attempt:
   - the local command's `Command:` and `Exit:`, and no `Remote:` line;
   - `Seconds:` and `Waited:` the two runs' sums;
   - a tail holding the remote's output first;
   - a `why` naming the remote key, 75 and the local key.

   Edge cases:
   - A 75 that changed the tree fails, and the local command doesn't run.
   - With `[park] exit = 75`, a remote's 75 never parks.
   - A fallback whose gate slots stay held past `SLOT_WAIT` parks on `SLOT_BUSY`, recording no attempt.

   Checks: `test_a_remote_landing_fallback_is_one_attempt_of_check`, `test_a_remote_landing_gate_that_edits_the_tree_fails`, `test_a_remote_landing_75_never_parks` and `test_a_remote_landing_fallback_that_waits_past_the_slot_wait_parks` (tests/test_factory_gate.py); `test_a_remote_bisect_fallback_runs_bisect_check_here` (tests/test_train.py).
6. **R6. Each remote runs only where its local command would.**
   - `land_remote` never runs in a build or patch round, under `gate --land --build`, at a landing that runs `land_rest`, at a bisected prefix, at a leak-red gate, under `factory.py check`, or under `sdlc.py gate`.
   - `bisect_remote` never runs at a train's tip, at a prefix the reuse rules settle, where `bisect_check` is unset, or anywhere `land_remote` doesn't.
   - `round_remote` still never runs at a landing.

   Checks: `test_land_remote_runs_only_where_a_landing_runs_check` and `test_bisect_remote_runs_only_where_bisect_check_would`, parametrized over those cases, and the existing `test_round_remote_never_runs_outside_a_round_check`.
7. **R7. One rule for every remote: the attempt it decided says so.** A round attempt decided by `round_remote` also carries `Remote: round_remote`, written by the same code. A fallback attempt of any kind carries none. `Remote:` is the last line before `Build:`, so no line any reader expects after `Command:` or `Scope:` moves. The existing 567 tests still pass. Check: `test_a_remote_round_gate_decides_on_its_own_exit`, extended to assert the line.
8. **R8. Every reader of a gate attempt reads the new line, and no reader of `Scope:` changes.**
   - `run_records.REMOTE_RE` (`^Remote: (round_remote|land_remote|bisect_remote)$`) is read by `read_gate_attempts()` as the attempt's `remote` (None without the line). It is listed in `RECORD_NAMES` (tests/test_modules.py).
   - `pipeline_counts()` passes `remote` through with each gate.
   - In a train, a PASS on `land_remote` covers the tip (`covers()`), and the landed change's `Sdlc-Landed:` says `gate=full`.
   - A FAIL on it is the tip's red (`_tip_red()`). Each prefix below it is bisected by `bisect_remote`, told that record.
   - A remote bisect's red next to a green ejects the change at fault, with a reason naming `bisect_check`, as a local one does.

   Checks: `test_a_remote_tip_gate_covers_the_train_and_lands_gate_full`, `test_a_red_remote_tip_is_bisected_remotely` and `test_a_remote_bisect_red_ejects_as_a_local_one` (tests/test_train.py); `_attempt_kind()`'s parametrized test in tests/test_land.py gains a full attempt with `Remote: land_remote`, giving `full`; a `read_gate_attempts()` case for each of the three keys.
9. **R9. The retrospective keeps remote landing gates apart.** `retro._gated()`'s `seconds` carries a third figure, `land_remote`: the median and count of the full landing attempts whose `remote` is `land_remote`. `check`'s median leaves out every attempt with a `remote`, so `saved_s` stays an estimate made from local runs. Bisects stay in neither figure, as now. The report's line names the new figure. Check: a case added to the landing-gate test in tests/test_retro.py, asserting the three figures and the line.
10. **R10. Two new forms of `check.sh`.** Any other form is still refused before a step runs (`--remote --round`, `--remote --failed`, `--rest --remote`, `--failed --remote --remote`), and the usage line names both new forms.
    - **`./check.sh --remote` alone** runs `tests/remote_gate.py run --full`. On 0, only the two validates run. On 75 it exits 75 with nothing after the helper. On any other exit it fails with nothing after.
    - **`./check.sh --failed --remote`**:
      - asks `tests/failed_gate.py` first, as `--failed` does;
      - when that names ids, it runs `tests/remote_gate.py run --failed` and returns its exit, with no other step, as `--failed` with ids runs pytest alone;
      - when it names none, it runs `run --full` and the validates, as `--failed` without ids runs every step;
      - 75 is handed back either way.

    Checks: tests/test_round_gate.py's `test_check_full_remote_passes_with_the_validates_alone`, `test_check_full_remote_red_runs_nothing_else`, `test_check_full_remote_hands_75_back`, `test_check_failed_remote_with_ids_runs_the_helper_alone` and `test_check_failed_remote_without_ids_runs_the_full_remote`. `["--remote"]` leaves `test_check_refuses_an_unknown_argument`'s refused list, and the new refused forms join it.
11. **R11. The helper's two new modes.** Both share every other step with `run`: the private-mirror check before any push, the refs under `refs/gates/<login>/`, the sweep, `BUDGET`, cleanup on every way out, signal handling and the redaction.
    - **`run --full`** dispatches `changed=""` and `changed_set=false`, whatever `SDLC_CHANGED` holds.
    - **`run --failed`**:
      - reads the ids here, through `failed_gate.named()` on `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT`, since the red record is on this machine and never on a runner;
      - writes them into the scratch commit's message, one `Failed: <id>` line each after the `gate <id>` subject;
      - dispatches `changed=""` and `changed_set=false`;
      - when the record names no ids, exits 75 with why, pushing nothing.
    - **Fallback lines** name the gate to run here: `./check.sh` for `--full`, `./check.sh --failed` for `--failed`, and still `./check.sh --round` for `run`.
    - **`main()`** accepts `run`, `run --full`, `run --failed` and `shard <i> <n>`, and exits 2 on anything else.

    Checks: tests/test_remote_gate.py's `test_a_full_run_dispatches_with_nothing_changed` (with `SDLC_CHANGED` set in the caller's env), `test_a_failed_run_carries_the_ids_in_the_scratch_commit`, `test_a_failed_run_with_no_ids_pushes_nothing`, `test_each_mode_falls_back_naming_its_local_gate` and `test_main_refuses_any_other_arguments`; the existing `test_the_budget_fits_the_gate_timeout`, unchanged.
12. **R12. The runner runs what each mode asks.**
    - **Full mode** (no `Failed:` line in `HEAD`'s message, `CHANGED_SET=false`): the four shards together hold every test file pytest would collect, each once, none weighed as left out, and pytest told `--round` with no `SDLC_CHANGED` deselects nothing.
    - **Failed mode** (`Failed:` lines in `HEAD`'s message): each shard runs its files with pytest told `--failed` in place of `--round`, and `SDLC_FAILED_IDS` set to the ids, one a line. `conftest.py`'s `_failed_ids()` reads that variable, through `failed_gate.py`'s `IDS_ENV`, when it is set, and the red record otherwise.
    - So a runner deselects as `--failed` does here. A shard holding none of the ids exits 5, which `--failed` reads as a pass, and an id no longer in the tree is never an error.

    Checks: `test_a_full_run_s_shards_hold_the_whole_suite` and `test_a_failed_run_s_shards_run_the_named_ids_alone` (tests/test_remote_gate.py); `test_failed_ids_come_from_sdlc_failed_ids_when_set` (tests/test_round_gate.py, beside 564's `--failed` tests).
13. **R13. `gate.yml` is untouched.** `.github/workflows/gate.yml` is byte for byte the base branch's, so the mirror's copy needs no update and no remote gate falls back while it waits for one. Check: the `checks.md` section *gate.yml is the base branch's*.
14. **R14. This repo names both remotes, and its config says what they do.** `.sdlc/config.toml` sets `land_remote = "./check.sh --remote"` and `bisect_remote = "./check.sh --failed --remote"`. Its `[commands]` comments say three things: each is tried first on the gate mirror, holding one agent slot; each falls back here on 75 (to `check` and to `bisect_check`); and nothing then runs the whole suite on macOS before a change lands. They no longer say every landing runs `check` in full on this machine. Check: the `checks.md` section *This repo's landing gates run remote first*.
15. **R15. The docs say where a landing gate and a bisect run.** Each of these names `land_remote`, `bisect_remote`, their 75 fallbacks and the `Remote:` line:
    - `docs/REFERENCE.md`: the `[commands]` block, *Three commands, three questions*, the retrospective's `seconds`, and the `gate=` kinds, where `full` includes a `land_remote` pass;
    - `plugins/factory/README.md`'s round and landing paragraphs;
    - `plugins/factory/skills/land/SKILL.md`'s `gate` bullet;
    - `docs/CONTRIBUTING.md`'s *The gate* and *The round gate off this machine*, whose *What still runs here* no longer lists every landing's `./check.sh` or a bisect's `./check.sh --failed`;
    - `.sdlc/SDLC.md`'s *The gate and the slow gate*;
    - the header comment of `check.sh`, and the docstrings of `tests/remote_gate.py` and `tests/failed_gate.py`.

    `docs/CONTRIBUTING.md` and `.sdlc/SDLC.md` say that nothing runs the whole suite on macOS before a change lands. `.sdlc/SDLC.md` no longer says nothing lands gated on Linux alone, and its *Checks only a person runs* names `./check.sh --remote` and `./check.sh --failed --remote` against the real mirror. Check: the `checks.md` section *The docs say where a landing gate runs*.

## Design

**The keys and who owns them.** `land_remote` is `check` run elsewhere, and `bisect_remote` is `bisect_check` run elsewhere. They pair with their local commands as `round_remote` pairs with `round_check`. Both join `CONFIG_KEYS["commands"]` in scripts/sdlc.py beside `round_remote`, `land_rest` and `bisect_check`, each with a comment of the same form. That answers the intent's question of whose key it is: the core's, as its siblings are, since `load_config()` is the one reader of config and the core warns on unknown keys, reports drift and documents every key. The factory reads them through `_base_command()`, the base branch's alone. Each is the host's contract, as `round_remote` is:
- the remote checks what its local command checks, told the same environment;
- it exits 75 only when it couldn't run, never having judged the build;
- `bisect_remote` reads the red record at `SDLC_RED_GATE` where it is, on this machine, since the path is absolute and the file is in another worktree.

**The bisect gets a key of its own.** The intent's first question asked whether the bisect takes the landing's key or one of its own, and the person decided it goes remote. With `land_remote` at a prefix, the remote would run the whole suite, never the narrowed one, and its 75 would fall back to `check`, not `bisect_check`. A host could not have one without the other.

**The factory: `_gate_step()` alone.** Today a single line picks the remote: `round_remote` when `scope == "round"`, else none. It becomes a choice of one of three:
- `round_remote` for `scope == "round"`;
- `land_remote` for `land and not build and not leaks and scope == "full"`, the scope left as `"full"` only where neither `land_rest_for()` nor `bisect_for()` took the gate;
- `bisect_remote` for `scope == "bisect"`, told the same `extra` (`BISECT_ENV`).

Everything after the choice is the round's path, unchanged: the agent-slot hold (`kind: agent`, `step: remote-gate`, share `machine_share(1, slots)`), the 75 test that `runs[0]["changed"]` is empty, the second `_held_run()` on a gate's share, one attempt with summed seconds and waits, and the busy reading of the deciding run only. The pool's `level` is already `"land"` for both landing kinds, so the remote's ticket queues ahead of build rounds. Two things become general:
- **The fallback's `why`:** `[commands] <remote key> couldn't run (exit 75), so [commands] <local key> ran here`.
- **When the remote decided** (one run): `command = remote`, a `Remote: <key>` line appended last to the attempt's lines before `Build:`, and `remote: <key>` in the JSON.

`_unvouched_refusal()` runs before and after, as today. `train.py` and `landing.py` need no code change, because `Scope:` keeps its values. `covers()`, `_tip_red()`, `_named_gate()`'s bisect filter, `_gate_reused()`, `_attempt_kind()` and landing.py's `own` filter all read a remote attempt exactly as the local one it stands for. R8's tests pin each.

**The record.** A landing decided remotely, and a remote bisect:

```text
Command: ./check.sh --remote
Remote: land_remote
Build: …
Exit: 0
…

Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 009-x/build/land-1.gate.md attempt 2
Remote: bisect_remote
Build: …
```

A fallback's attempt is the local command's, with the remote's lines first in its tail and no `Remote:`. A `Remote:` line rather than the previous draft's `Scope: land_remote` keeps the two facts apart. `Scope:` says what part of the check ran, which every train, landing and retrospective reader keys on. `Remote:` says where. So no reader of `Scope:` meets a new value, and the one rule covers all three remotes. That includes `round_remote`, whose decided attempts gain the line from the same code (R7).

**`gate=` stays `full`.** `Sdlc-Landed:`'s `gate=` says what was run against the tree that lands. A `land_remote` pass is all of `check`, by the key's contract. The retrospective reads `Remote:` (R9), so a remote run's wall time, mostly waiting on GitHub, never moves `check`'s median or the `saved_s` estimate made from it.

**`check.sh`.** The `case` gains `1:--remote:` (full, remote) and `2:--failed:--remote` (failed, remote). The `--failed` branch asks `failed_gate.py` first, as now. With ids and `--remote` it runs `remote_gate.py run --failed` and exits with its status. Without `--remote` it runs pytest `--failed` here, as now. With no ids it falls through to the plain steps, whose remote block now runs `run --full` (or `run` under `--round`): 0 leaves the validates alone to run here, and any other exit is returned as it is.

**The helper.** `remote_gate.run()` takes a mode: round, full or failed. Full and failed dispatch `changed=""` and `changed_set="false"`, ignoring the caller's `SDLC_CHANGED`. Failed mode reads the ids with `failed_gate.named()`, importing it as `remote_gate.py` already imports `round_gate`. `scratch_commit()` then gives `commit-tree` a message of the `gate <id>` subject, a blank line and one `Failed: <id>` line per id. The message travels only to the private mirror under the gate's ref, which cleanup deletes. A second and third constant beside `LOCAL_GATE` name the local gate each mode hands back.

**The runner, `remote_gate.shard()`.** It reads the checkout's `HEAD` message (`git log -1 --format=%B`; `actions/checkout`'s single commit is the scratch commit):
- **With `Failed:` lines,** pytest runs the shard's files told `--failed`, with `SDLC_FAILED_IDS` set and `SDLC_CHANGED` unset. `conftest.py`'s `_failed_ids()` takes those lines when the variable is set, through `failed_gate.IDS_ENV`, the one name both read, so the deselection and the exit-5 pass are the ones `--failed` has here.
- **Without them,** the shard runs as today. `changed_set=false` leaves `SDLC_CHANGED` unset, `round_gate.left_out(None)` is `[]`, and `--round` deselects nothing, so the four shards run the whole suite.

The lint and format check run on shard 1 in every mode. A remote bisect therefore also runs `ruff check` and `ruff format --check` on the prefix, which `--failed` with ids skips here. A lint red at a prefix is a real fault of that stack, read and ejected as any bisect red.

**The workflow is untouched.** Both new modes ride on `gate.yml`'s existing inputs and on code from the scratch commit (`shard`, `conftest.py`, `failed_gate.py`), so the mirror's copy, the one copy every remote gate runs, needs no update (R13). Its header comment still says what it is, the round's gate run off the machine, and is not reworded: the change of a single byte would make every gate fall back until a person pushed the mirror's copy.

**Reading a red tip's remote record.** A bisect reads the tip's red record here, in `check.sh` and the helper alike, whichever ran the tip. A remote red's tail ends with each red shard's lines, pytest's count among them, then the helper's `FAILED` summary and the run's number:
- With one red shard, the count and the ids match, and only the ids run.
- With two or more, `failed_gate.py`'s last-count rule sees fewer failures than ids, so the prefix runs the full check: remotely now, through `run --full`.

**Time and cost.** `BUDGET` (15 minutes from the push) and the validates fit inside `GATE_TIMEOUT` (30 minutes), pinned by `test_the_budget_fits_the_gate_timeout`. A fallback's local run gets a whole `GATE_TIMEOUT` of its own. No figure in the repo yet says how long the full suite takes on the mirror's four runners. A remote bisect's prefix costs four runners' setup for what may be a few tests, the price of no prefix holding cores here.

**Overlap.** Change 571 (open, at build) edits `cmd_check()` and `take_check()` in `factory.py`, and tests in tests/test_factory_gate.py. This change edits `_gate_step()` and adds tests in the same file, so whichever lands second rebases across the other. If 571 lands first, an attempt its `take_check()` writes from a `round_remote` run has no `Remote:` line, which R7's rule would want.

### Boundaries

- **Always:**
  - with the keys unset, every landing and bisect gates exactly as today: same commands, records, slots and `gate=`;
  - with them set, a 75 that left the tree alone runs the local command here in the same attempt;
  - a red from the remote is a red, read by the same rules.
- **Ask first:** changing the shard count, `BUDGET` or `gate.yml`, each of which needs the mirror updated by a person.
- **Never:**
  - run a remote outside its local command's place (R6);
  - change `Scope:`'s values or `gate=`'s;
  - touch `check.yml`, `land_rest` or `factory.py check`;
  - send a red record or anything but test ids to a runner;
  - push anywhere but the private mirror's `refs/gates/<login>/`.

## Contracts touched

- **`_run_check()` is the one place the factory runs a host's command** (AGENTS.md, *The factory*). Both remotes run through `_held_run()`, which calls `_run_check()` with `child_env()`, its own process group and its timeout.
- **Every heavy step holds its weight of `[machine] slots`.** A remote holds an agent's weight (1) under `step: remote-gate`, whose rows never size a gate that runs here. A fallback holds a gate's weight. All of them queue at `level: land`.
- **A gate record is a verdict only while the records ledger vouches for it.** The attempt is written by the same `_add_attempt()`, with `_unvouched_refusal()` before the run and again before the write. A `Remote:` line is the script's, never an agent's.
- **Commands are read from the base branch alone** (`_base_command()`). A change that sets either key in its own config is never gated by it (R1). This change's own landing gates by the base branch's config, without the keys, so it runs here.
- **A new config key gets its default in `load_config()`'s `CONFIG_KEYS` and its entry in REFERENCE.md** (AGENTS.md, *Mechanism vs. policy*, *Setup*). Adding a key is no `breaking` entry. `drift` reports both as `new` until `sdlc.py record` runs, which the gate requires.
- **Nothing public names the agent, and the mirror stays private.**
  - Both modes reuse the helper's private-repo check before any push, its redaction of every mention of the mirror (a record's tail is committed and reaches the public repo at close), and its refs under the login alone.
  - The ids in the scratch commit's message are this repo's own test ids, and they reach the private mirror only.
  - The spec and docs name no mirror.
- **One reader of a run's records** (`run_records.py`). `REMOTE_RE` is defined there, joins `RECORD_NAMES`, and is never copied. `SCOPE_RE` is unchanged.
- **The `Sdlc-Landed` trailer is a contract: extend, never redefine** (scripts/metrics.py). `gate=` keeps its five values. The retrospective's `gated.seconds` is extended by one key, and no existing key changes meaning.
- **"A new rule blind to a kind already there"** (.sdlc/REVIEW.md). The `remote` field is read by `retro._gated()` alone, over every attempt kind: round, full landing, `land_rest`, bisect, reused, leak and patch. Attempts without the line read `remote: None`, as every attempt from before does. R8 and R9 test each kind it can meet.
- **The scripts run on Windows.** `remote_gate.py`'s new git call names `encoding="utf-8"`, as its others do. Its new tests use the fake `gh` and are not `portable`, as the existing ones aren't.
- **`[review] sensitive`.** `check.sh` and `tests/remote_gate.py` are on the list, so the change gets the deep review. `train.py` and `landing.py` are not edited.

No invariant needs to change.

## Alternatives rejected

- **GitHub's macOS runners, the full suite on macOS.** On a private repo they bill at about ten times Linux's minutes, about 200 billed minutes a landing. Turned down when the shape was chosen.
- **A self-hosted runner on a second Mac.** Free, and macOS, but it gates only while that machine is up.
- **The split first recommended: the long scratch-repo tests on Linux, a curated macOS remainder here.** Someone would have to keep deciding which tests are platform-bound, and that list drifts.
- **A remote `land_rest` alone.** It helps only a change landing alone on an unmoved base. A train's tip is a tree no round ran.
- **Removing the landing gate in favour of `check.yml`'s run after the push.** This is the subtraction. That run gates nothing.
- **Reusing `round_remote` at the landing.** A key named for the round would run at the landing, its 75 would fall back to `round_check`, a host couldn't set one without the other, and the record couldn't tell a round from a landing.
- **Taking `land_remote` for the bisect too.** A prefix would run the whole suite rather than the failed ids, and fall back to `check` rather than `bisect_check`.
- **Keeping the bisect here** (the previous draft). The person decided it goes remote.
- **Sending the ids as a new `gate.yml` input.** It changes the workflow every remote gate runs, so every gate falls back until the mirror's copy is updated by hand.
- **Packing the ids into `changed` and `changed_set`.** It muddles the round's contract, and the runner's reading of it, for an unrelated use.
- **Writing the ids to a file in the scratch tree.** The runner's tests would then run on a tree holding a file the change never had.
- **Running the ids as pytest's positional arguments on the runner.** An id gone from the prefix's tree is an error there, where `--failed` here deselects it and passes.
- **Copying the red record to the runner.** It is another worktree's file on this machine. The ids are all the runner needs, and the reader already runs here.
- **`Scope: land_remote`** (the previous draft). It puts where a gate ran into the field every reader reads as what ran, so each would have to learn it. `Remote:` leaves those readers as they are.
- **A `gate=remote` kind on `Sdlc-Landed:`.** `gate=` says what ran, not where. A new value changes `LANDED_GATES` in two pinned copies and every count over it.
- **More shards or a larger `BUDGET` now.** No remote run has been timed yet, and either means editing `gate.yml`.
- **Rewording `gate.yml`'s header comment.** The same mirror update, for a comment that stays true.
- **A periodic local full run on macOS to make up for the accepted gap.** Not asked for. The constraint is that the docs say it (R14, R15).

## Verification

Run with no person present:

```bash
./check.sh                                              # healthy: ruff, format, pytest, both validates pass
uv run --group dev pytest -q tests/test_factory_gate.py tests/test_remote_gate.py tests/test_round_gate.py \
  tests/test_config_resolution.py -k "remote or full or failed"   # healthy: all pass, none skipped
uv run --group dev pytest -q tests/test_train.py tests/test_land.py tests/test_retro.py \
  -k "remote or bisect or gate_kind or gated"
uv run --quiet --script scripts/sdlc.py config          # healthy: land_remote and bisect_remote under commands, no warning
uv run --quiet --script scripts/sdlc.py drift           # healthy: nothing reported
```

The `checks.md` sections run through ship's and the landing's acceptance step:
- *gate.yml is the base branch's*: `git diff --quiet "$(git merge-base HEAD main)" -- .github/workflows/gate.yml`.
- *This repo's landing gates run remote first*: greps `.sdlc/config.toml` for both key lines, and that "every landing runs `check` in full on this machine" is gone, lines joined first.
- *The docs say where a landing gate runs*: greps each doc R15 names for `land_remote` and `bisect_remote`, CONTRIBUTING.md and SDLC.md for the macOS sentence, and SDLC.md's *Checks only a person runs* for both commands.

The person's, since each spends the mirror's runner minutes (*Checks only a person runs*):
1. From a clean worktree with `gate.mirror` set, run `./check.sh --remote` once. Healthy output, in order: `Pushed the scratch commit…`, `Remote gate run N dispatched`, `Remote gate passed: run N`, then the two validates, exit 0. It should take well under the 15-minute budget. Note the time: it decides whether the shards or `BUDGET` need a follow-up.
2. Run `SDLC_RED_GATE=<absolute path to a red gate record> SDLC_RED_ATTEMPT=<n> ./check.sh --failed --remote` once, against a record whose tail names failed ids. Healthy output: `failed_gate.py`'s line saying it runs pytest alone on those ids, the same push and dispatch lines, then a pass or red for those tests alone, with no validates after.
3. Watch the first factory landing after this lands. Its `build/land-<n>.gate.md` attempt should say `Command: ./check.sh --remote` and `Remote: land_remote`, with `Seconds:` under 900 plus the validates. While it runs, the pool should show one `remote-gate` hold of weight 1 at level `land`, not a gate's 10 of 18. Its commit should say `gate=full`.
4. At the next red train tip, its prefixes' attempts should say `Scope: bisect` and `Remote: bisect_remote`. Note the billed minutes of a bisect against its few tests.

