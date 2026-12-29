# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
> limit and leaves the working tree as it found it, so any command failing outside an `if` or
> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
> a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
> reads each section's name, that line and that block, nothing else.

## Seed and spike run in-process

R1: removing the autouse fixture would leave both files green, only slower.

```sh
grep -qF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_factory_seed.py
grep -qF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_factory_spike.py
grep -qF 'def _in_process(request, monkeypatch)' tests/test_factory_seed.py
grep -qF 'def _in_process(request, monkeypatch)' tests/test_factory_spike.py
```

## Named tests run in-process

R4 to R7: a named test, tune's fixture or a converted launch going back to a real process passes
as before, only slower, and so does a second `_module_empties()` call. Each count is the named
tests' calls, the one shape each file holds.

```sh
grep -cF 'in_process.in_process(monkeypatch, trains.factory, trains.sdlc)' tests/test_patch_round.py | grep -qx 1
grep -cF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_factory_gate.py | grep -qx 3
grep -cF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_autopilot.py | grep -qx 3
grep -cF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_factory_loop.py | grep -qx 7
grep -cF 'in_process.in_process(monkeypatch, factory, sdlc)' tests/test_factory_decisions.py | grep -qx 6
grep -qF 'stand_in = in_process.sdlc_stand_in(factory, sdlc)' tests/test_factory_tune.py
grep -qF 'def run_main(factory, sdlc, main, argv' tests/in_process.py
grep -cF '"--script"' tests/test_evals.py | grep -qx 0
grep -cF 'in_process.run_main(factory, sdlc, sdlc.main' tests/test_evals.py | grep -qx 1
grep -cF 'in_process.run_main(factory, sdlc, factory.main' tests/test_factory_agent.py | grep -qx 1
grep -cF '_module_empties(' tests/test_land.py | grep -qx 2
```

## The docs name the in-process files

R8: a doc saying again that only the train and landing files run in-process passes every test.

```sh
grep -cF 'test_train.py and test_land.py otherwise run in-process' pyproject.toml | grep -qx 0
grep -qF 'test_factory_seed.py and test_factory_spike.py otherwise run in-process' pyproject.toml
grep -czE 'test_land.py`[[:space:]]+run[[:space:]]+the[[:space:]]+landing' docs/CONTRIBUTING.md | grep -qx 0
grep -qF '`tests/test_factory_seed.py`' docs/CONTRIBUTING.md
grep -qzE 'test_factory_spike.py`[[:space:]]+run[[:space:]]+in-process' docs/CONTRIBUTING.md
grep -qF '`tests/test_factory_spike.py` turn it on' tests/in_process.py
grep -cF 'factory._sdlc()`, as' tests/test_factory_seed.py | grep -qx 0
grep -cF 'factory._sdlc()`, as' tests/test_factory_spike.py | grep -qx 0
grep -cF 'in the two files' tests/test_land.py | grep -qx 0
grep -cF 'no stand-in for `_sdlc`' tests/test_autopilot.py | grep -qx 0
```

## Each file parses a script once

R10, R12: a parse of a file's text outside the memo, or `ast.get_source_segment` back, passes
every test, only slower.

```sh
grep -cE 'ast\.parse\(.*read_text\(' tests/test_modules.py | grep -qx 1
grep -qF '@functools.cache' tests/test_modules.py
grep -cF 'get_source_segment' tests/test_modules.py | grep -qx 0
grep -cF 'get_source_segment' tests/test_hand_gate.py | grep -qx 0
grep -cF 'get_source_segment' tests/test_factory_sweep.py | grep -qx 0
```

## No clock bound in the named tests

R15, R16: a bound on elapsed time put back passes on a quiet machine, and fails only on a busy one.

```sh
grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' tests/test_factory_gate.py | grep -qx 0
grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' tests/test_hand_gate.py | grep -qx 0
grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' tests/test_factory_park.py | grep -qx 0
grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' tests/test_land.py | grep -qx 0
grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' tests/test_host_cases.py | grep -qx 0
grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' tests/test_pr_reading.py | grep -qx 0
grep -cF '0.3 > found' tests/test_remote_gate.py | grep -qx 0
grep -cF '_busy_for(root, 6, ' tests/test_machine.py | grep -qx 0
grep -cF 'time.sleep(0.8)' tests/test_gate_queue.py | grep -qx 0
grep -qF 'time.process_time()' tests/test_retro.py
grep -cF '"SETUP_TIMEOUT", 0.5' tests/test_factory_seed.py | grep -qx 0
grep -cF 'threading.Event().wait(0.1)' tests/test_windows.py | grep -qx 0
grep -qF 'children_user' tests/test_static_gate.py
```

## Slot waits keep their grace

R18: a test patching `SLOT_GRACE`, or an expiring wait back at 0.3 s, still passes.

```sh
grep -cF '"SLOT_GRACE"' tests/test_machine.py | grep -qx 0
grep -cF '"SLOT_WAIT", 0.3)' tests/test_machine.py | grep -qx 0
grep -qF '"SLOT_WAIT", 0.26)' tests/test_machine.py
```

## Every test is still there

R21: a test renamed or removed is a test less, which no run of the suite notices.

```sh
git diff "$SDLC_BASE" -- tests > /dev/null
removed=$(git diff "$SDLC_BASE" -- tests | grep -oE '^-def test_[A-Za-z0-9_]+' | cut -c6- | sort -u)
added=$(git diff "$SDLC_BASE" -- tests | grep -oE '^[+]def test_[A-Za-z0-9_]+' | cut -c6- | sort -u)
for name in $removed; do
  printf '%s\n' "$added" | grep -qx "$name"
done
```

## No script changes

R22: the scripts, the tests' `conftest.py` and `check.sh` stay as the base branch has them.

```sh
git diff --quiet "$SDLC_BASE" -- scripts plugins/factory/scripts tests/conftest.py check.sh
```
