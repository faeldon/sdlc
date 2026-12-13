---
id: 365
slug: land-probe
kind: spec
created: 2026-12-13
updated: 2026-12-13
---

# 365 — Let a host check a change before the landing's gate · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code: `land_signals()` (`plugins/factory/scripts/landing.py`) builds each change's signals, and both `cmd_land_check()` and `_land_readiness()` (the `land --by auto` recheck) call it. `[land]` is read from the base branch's `.sdlc/factory.toml` alone, by `_land()` through `_base_factory()`. Autopilot holds a change only on the `cases` and `person` signal kinds, and weighs every other kind against its risk budget (`autopilot.land_batch()`, `RISK_OTHER`), so the intent's "autopilot lands only a batch with no signal" isn't true today, and R10 adds the hold. `[cases] scope` runs from a fresh base tree in `sdlc.py` (`_base_tree()`, `_host_scope()`, `_kill_group()`), which `factory.py` can't import.

R1. **The key.** The base branch's `.sdlc/factory.toml` may set `[land] probe = "<command>"`, a non-blank string. `_land()` reads it, `DEFAULTS["land"]["probe"]` is `None`, and the change's own `factory.toml` is never read for it. A non-string or blank value is a warning in `load_config()`'s list and counts as unset. Tests in `tests/test_land.py`: a change whose own `factory.toml` sets or edits `probe` still gets the base branch's (or none), and `probe = 3` warns and runs nothing.

R2. **Unset changes nothing.** With no `[land] probe`, no process is started for it, and `land-check`'s JSON for a batch is byte-for-byte what it was before this change. A test stubs `subprocess.Popen` in landing.py, asserts it never sees a probe, and compares `land-check`'s output with the key unset against a fixture.

R3. **It runs the base branch's code.** The probe runs with its working directory in a fresh checkout of the base branch's tip, made from a throwaway index under the system temp dir (landing.py's copy of `_base_tree()`, LFS unfetched). It writes nothing into the change's worktree, the main checkout, any index or the worktree list, and the tree is removed whatever the probe did. Tests:
- a change that edits the script its probe names still gets the base branch's answer;
- after a pass, a refusal, a non-zero exit and a timeout, no `sdlc-cases-*` folder is left;
- `git status --porcelain` of the worktree and of the main checkout, and `git worktree list`, read the same before and after.

R4. **What it is given.** `{checkout}` becomes the change's worktree (absolute, POSIX) and `{base}` the merge base of the change's branch and the base branch, each shell-quoted (sdlc.py's quoting `_fill()`, copied, never factory.py's unquoted `_fill()`). A probe that names no `{checkout}` runs nothing and is an unread signal (R6) saying `the base branch's [land] probe names no {checkout}`. Tests: a worktree path holding a space reaches the probe as one argument, and the no-`{checkout}` case starts no process.

R5. **How a refusal reads.** The script reads the probe's answer only when it exits 0, and only from its last non-empty stdout line:
- `SDLC-PROBE: pass` adds no signal;
- `SDLC-PROBE: refuse: <reason>`, with a non-empty reason, adds one signal of kind `probe`, `the host's probe refuses it: "<reason>"`, with the reason quoted and cut to 200 characters (landing.py's copy of `_their_words()`), so it never poses as the plugin's words.

A parametrised test covers both lines, trailing blank lines and `\r\n` endings.

R6. **A probe that doesn't answer never passes.** Each of these adds one signal of kind `probe`, `the host's probe didn't read: <why>`:
- a non-zero exit, with its last stderr or stdout line quoted;
- a timeout after `PROBE_TIMEOUT` (60 s), which kills the probe's whole process group (landing.py's copy of `_kill_group()`);
- an `OSError` starting it;
- a last line that is neither answer, or a refusal with an empty reason;
- no merge base;
- a base tree git couldn't check out.

A parametrised test asserts each gives that signal and never an empty list. A timeout test (the same shape as `test_a_timed_out_scope_takes_its_children_with_it`) asserts a child the probe started is gone.

R7. **Once per change per reading, and where the recheck needs it.** `land_signals()` runs the probe once for its change when `cfg["land"]["probe"]` is set, after preflight has read and before the `nits` signal. A new parameter `probe: bool = True` lets `_land_readiness()` pass `by == "auto"`, so `land --by auto` refuses a change the probe refuses or can't read (`the gate is the person's: …`). `land --by person` and `--by autopilot` start no probe inside the train. Tests:
- `land-check` over two changes runs the probe twice, each with its own `{checkout}`;
- `_land_readiness(..., by="auto")` refuses with the probe's words;
- `by="person"` starts no probe.

R8. **A signal only.** A probe's signal never enters `excluded`, `over_limit` or the batch's order, and never ejects, drops or reorders a change. `SIGNAL_KINDS` gains `probe` right after `cases`, and a batch carrying one has `clear: false`. A test: with a refusing probe, `land-check`'s `batch` holds the same changes in the same order as with the key unset, `signal_kinds` holds `probe`, and `clear` is false.

R9. **The question shows it.** For a change with a `probe` signal, `land_shown()` adds a line `  Host's probe: <the signal's text>` under it. `land_question()` adds the clause `its host probe's refusals approved as shown` when any change in the batch has a `probe` signal, after the skills' cases clauses. Neither appears without one. `plugins/factory/skills/land/SKILL.md` names the probe signal in Step 1's signal list and adds the clause to Step 2's fullest form. Tests:
- `tests/test_land.py` asserts the line and the clause appear with a probe signal and are absent without;
- `tests/test_skills.py` asserts the land skill's quoted fullest form holds the clause.

R10. **Autopilot holds it.** `autopilot.land_batch()` holds a change whose `land-check` entry carries a `probe` kind, `the host's probe flagged it: <signal text>`, as it holds `cases` and `person`, so autopilot never lands it unseen. `[autopilot.risk_weights] probe` is then a known key, from `SIGNAL_KINDS`. A test in `tests/test_autopilot.py`: a batch whose `land-check` gives one change a `probe` signal begins its train without that change and records the hold.

R11. **Its environment.**
- The probe gets `factory.child_env()`, so neither `AUTOPILOT_RUN_ENV` nor `TRAIN_RUN_ENV` reaches it, nor the plugin's own virtual environment.
- stdin is `DEVNULL`, and output is read with `encoding="utf-8", errors="replace"` through `factory._sh()`.
- It holds no `[machine] slots` weight: it is offline and quick by the host's contract, like `[cases] scope`.

A test runs a probe under both markers that prints its environment, and asserts neither appears.

R12. **Copies pinned, and Windows.** landing.py's copies of sdlc.py's `_base_tree()`, `_git_env()`, `_remove_workspace()`, `_kill_group()`, `_their_words()` and `_fill()` (with the constants they name) are each pinned to sdlc.py's source by a test. The test compares function bodies after removing landing.py's `factory.` qualifier, as `_sh` and `_utf8_streams` are pinned in `tests/test_windows.py`. `signal` is imported only inside the copy of `_kill_group()`, which `tests/test_windows.py`'s existing import scan checks. The parsing tests of R5 and R6 are marked `portable`.

R13. **The docs say it.** `plugins/factory/README.md` puts a commented `# probe = "…"` line in its `[land]` block and describes the probe in its landing section, which lists every host command it runs. `docs/REFERENCE.md`'s landing paragraph names `[land] probe`, its `{checkout}`/`{base}`, the `SDLC-PROBE:` lines and the 60 s limit. In `AGENTS.md`'s factory paragraph, the list of where the factory runs a host's command names `land-check`'s probe, and the `[cases] scope` sentence no longer calls scope "the one host command a `READ_ONLY` command runs" without naming the probe beside it. A new `test_the_docs_name_the_landing_probe` in `tests/test_factory_docs.py` asserts the README, REFERENCE.md and AGENTS.md each hold `[land] probe` and `SDLC-PROBE:`.

R14. `./check.sh` passes: ruff, the format check, pytest (the tests above included) and `claude plugin validate --strict`.

## Design

**Config.** `DEFAULTS["land"]` gains `"probe": None`. `_land()` takes `probe` when it is a `str` with non-blank text and warns otherwise. Its catch-all warning becomes `land.<key> must be auto = true|false, batch, moves or behind = a whole number, or probe = a command`. `factory.py config` already prints `cfg["land"]`, so the land skill sees whether a probe is set.

**Running it: `run_probe(folder, worktree, command) -> tuple[str, str] | None`** in landing.py. It returns `None` for a pass, or `(state, text)` with `state` either `refused` or `unread`.
1. `base = factory._base(worktree)`. With none, or no `merge-base base HEAD`, it is unread.
2. With no `{checkout}` in the command, it is unread (R4) and nothing runs.
3. `commit = rev-parse refs/heads/<base>` from the main checkout (`factory.main_root()`). Then `with _base_tree(home, commit) as tree:`, and a `None` tree is unread (`couldn't check out the base branch at <sha12>`).
4. Run `Popen(factory._sh(_fill(command, base=fork, checkout=worktree.resolve().as_posix())), cwd=tree, env=factory.child_env(), stdin=DEVNULL, stdout=PIPE, stderr=PIPE, encoding="utf-8", errors="replace")`, in a process group of its own (`start_new_session` on POSIX, `CREATE_NEW_PROCESS_GROUP` on Windows), and wait with `communicate(timeout=PROBE_TIMEOUT)`. The structure is `_host_scope()`'s, including the `BaseException` arm that kills the group before the tree is removed.
5. Read the result per R5 and R6 with `PROBE_RE = re.compile(r"^SDLC-PROBE: (pass|refuse: (.*\S))\s*$")` on the last non-empty stdout line. Matching is on the line alone, so output above it is free text.

The copied helpers live in landing.py under sdlc.py's names. landing.py is its own module, so its `_fill` never shadows `factory._fill`. The temp prefix stays `sdlc-cases-`, since the copy is pinned verbatim. `PROBE_TIMEOUT = 60` matches `CASE_SCOPE_TIMEOUT`: the same contract, offline and quick.

**Signals.** In `land_signals()`, after the `cases` block and before `nits`:
`if probe and (command := cfg["land"].get("probe")) and (got := run_probe(folder, worktree, command)): add("probe", f"the host's probe refuses it: {got[1]}" if got[0] == "refused" else f"the host's probe didn't read: {got[1]}")`.
`SIGNAL_KINDS` gets `"probe"` after `"cases"`. `cmd_land_check()` needs no change beyond what `land_signals()` returns. `_land_readiness()` passes `probe=(by == "auto")`, because only the `auto` refusal reads its `signals`.

**Showing it.** The `land-check` entry gains `"probe": <signal text or None>` beside `signals`. `land_shown()` prints `  Host's probe: <text>` after the cases lines. `land_question()` adds `its host probe's refusals approved as shown` when `any(c.get("probe") for c in batch)`.

**Autopilot.** In `land_batch()`, beside the `cases` and `person` arms: `elif any(k == "probe" for k, _ in pairs): held[...] = "the host's probe flagged it: " + <its text>`. The hold is cleared the way every autopilot hold is, by the person landing or shipping it, so no new state is left behind on an off-path end.

**Edge cases.**
- A change already excluded still gets its probe signal, which is harmless and shown with its exclusion.
- `over_limit` changes are probed too: land-check reads every picked change before it caps the batch.
- The land skill runs `land-check` twice around the cases run, so the probe runs twice. It is free by contract, and the second reading is the one the question carries.

**Boundaries.**
- **Always:** the probe is read from the base branch, runs from a fresh base tree, and is shown with the host's words quoted.
- **Ask first:** nothing new. The batch's existing WAIT is the yes, and a probe signal only stops it from approving itself.
- **Never:**
  - write in a checkout;
  - run under a slot;
  - run a paid step;
  - eject, drop or reorder a change;
  - run when the key is unset;
  - read the change's own `factory.toml`.

## Contracts touched

- **⚠ Where the factory runs a host's command (AGENTS.md, *The factory*).** Today that is `gate` and `check` through `_run_check()`, plus `open-seed`'s `_run_setup()` and `shots()`. This adds a fourth place, `land-check`'s probe (and `land --by auto`'s recheck). `land-check` is granted by the land skill's `allowed-tools` with no prompt, so like `[cases] scope` this host command runs with no prompt, by the host's contract that it is offline and free. Before, scope was the one such command. **This widens a stated contract and is the person's decision**: approving this spec approves it, and R13 rewrites the map to match. It stays inside the reasons scope was allowed: the code that runs is the base branch's, and it is read-only towards every checkout.
- **A config key read from the base branch, never the change's (`_base_factory()`).** `probe` comes through `_land()`, which reads only the base branch. Pinned by R1.
- **`child_env()` for every host command the factory starts.** R11, so no loop marker reaches the probe or anything it starts.
- **The land skill's WAIT and what its yes approves.** The question stays the script's (`land_question()`). The new clause and the `shown` line mean a yes approves landing over a refusal it has seen. `clear` turns false on any probe signal, so the WAIT never approves itself over one, and `land --by auto` refuses it in the script, not only the skill.
- **Autopilot never lands what only a person may weigh.** R10 adds `probe` to the kinds it holds rather than letting it spend risk budget.
- **The scripts run on Windows.** Covered by R12: the process-group kill copied with its `taskkill /T` arm, `encoding="utf-8"`, `as_posix()` for `{checkout}`, no top-level `signal` import, and no `shell=True` (only `_sh()`).
- **`factory.py` never imports `sdlc.py`; copies are pinned.** R12 pins the copied helpers by test, as `_sh` is.
- **Nothing public names a project.** Test fixtures use neutral data (`reopen-drafts`).

## Alternatives rejected

- **`[commands] probe` in `.sdlc/config.toml`.** Core would carry a key only the factory reads, through its `config`, `READS_CONFIG` and drift machinery. `[land]` in `factory.toml` already holds the landing's base-branch-only settings, and `[ui] serve`/`shoot` set the precedent of a host command in `factory.toml`.
- **Running it in the change's worktree, as `round_check` runs.** The change could then edit the script its probe names and decide its own answer, against the intent's constraint. 325 made `[cases] scope` run from the base tree for the same reason.
- **Running it on the base with the change merged into a temp tree.** That needs a merge (objects written, a conflict to handle), half-repeats the landing's own stacking, and still isn't the train's tip. Given `{checkout}` and `{base}`, a host that wants the merged view can build it.
- **Once over the whole batch.** Signals are per change, and a batch-wide answer would make the host say which change it means. Per change is also what `leave one out` acts on.
- **Exit code alone.** A crash and a refusal both exit non-zero. The person would see no reason, and the intent asks for the host's words.
- **Excluding or ejecting a refused change.** The intent forbids it: a signal only, and the person decides.
- **Running it inside `sdlc.py preflight`.** Ship by hand would run it too, which is outside the intent, and core would read a `factory.toml` key.
- **Shelling out to a new `sdlc.py` command for the base tree.** That is a command in core for a factory key, and it would tie the probe to whichever `sdlc` version is installed. Pinned copies are the repo's pattern.
- **Holding a machine slot.** The probe is light by contract, like `scope`, which holds none. A slot would make `land-check`, a reading, wait on gates.
- **Running it on every `land` in the train.** Only `land --by auto` reads the signals, so the train starts no probe for `person` or `autopilot`.

## Verification

Run unattended (the factory's gate):

```
./check.sh
uv run --group dev pytest -q tests/test_land.py -k probe
uv run --group dev pytest -q tests/test_autopilot.py -k probe
uv run --group dev pytest -q tests/test_windows.py tests/test_factory_docs.py tests/test_skills.py
uv run --group dev pytest -q -m portable
```

Healthy: every command exits 0. `-k probe` selects the R1–R11 tests and all pass. `-m portable` includes the R5/R6 parsing tests, and the pinned-copy test for R12 passes. `claude plugin validate --strict` reports no error.

A person's check, not a requirement's: on a scratch host with the factory enabled, set `[land] probe = "sh {checkout}/../probe.sh"` (a script that prints `SDLC-PROBE: refuse: table empty for widget-x`) on the base branch, bring one change to `stage: test`, and run `/sdlc-factory:land`. The batch should not approve itself. Step 1 should list `the host's probe refuses it: "table empty for widget-x"`, the dialog's preview should show `Host's probe:` under the change, and the question should hold `its host probe's refusals approved as shown`. Then set the probe to `exit 3` and see `the host's probe didn't read: exit 3`. Then unset it and see no probe line. Also run the factory's own landing in this repo once with no probe set, and confirm its question reads as before.

