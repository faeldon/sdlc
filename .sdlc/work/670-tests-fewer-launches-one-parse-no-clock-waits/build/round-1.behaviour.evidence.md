# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fc84e4c9-f19d-4b35-927c-d815a897b035
Task: review

### Call 1

Command:
    cd .sdlc/work/670-*; ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -40; cat checks.md 2>/dev/null; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1)..HEAD | tail -20
Exit: 0
Output:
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
    3c47abd0 File 2026-12-29-5, 2026-12-29-6
    30bb39fc File 2026-12-29-1, 2026-12-29-2, 2026-12-29-3, 2026-12-29-4
    2a4fada8 Close 666-close-refuses-when-github-is-unreachable
    449c9d51 A close that can't reach GitHub stops instead of landing unarchived
    2934a74c Close 667-next-up-box-skips-held-seeds
     .sdlc/work/inbox.md | 69 +++++++++++++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 69 insertions(+)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits; git status --short | head -30; git branch --show-current; git merge-base HEAD main; git diff --stat main -- scripts plugins/factory/scripts tests/conftest.py check.sh; git diff --stat main | tail -5
Exit: 0
Stages: 0 0
Output:
     M tests/test_factory_tune.py
     M tests/test_gate_queue.py
     M tests/test_hand_gate.py
     M tests/test_host_cases.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_pr_reading.py
     M tests/test_pull_request.py
     M tests/test_remote_gate.py
     M tests/test_retro.py
     M tests/test_skills.py
    670-tests-fewer-launches-one-parse-no-clock-waits
    3c47abd044ed5fa19b02693f9d6b09303a399035
     tests/test_static_gate.py       |  10 ++-
     tests/test_train.py             |  13 +--
     tests/test_windows.py           |  58 ++++++++----
     tests/train_driver.py           |  32 ++++++-
     35 files changed, 747 insertions(+), 320 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits; sed -n '/^Part (c)/,/^## Verification/p' .sdlc/work/670-*/spec.md | head -120
Exit: 0
Stages: 0 0
Output:
    **Part (a).** The mode already exists and is proven in `tests/test_train.py` and
    `tests/test_land.py`. `in_process.in_process()` swaps three things:
    - `factory._sdlc` for `sdlc_stand_in()`, which runs `sdlc.main()` under the argv, directory and
      environment the child would get, with `RESET`'s caches emptied;
    - the train loop's two step runners;
    - `subprocess.Popen` for `_Guarded`, which refuses a script process.

    The seed and spike files take `factory` and `sdlc` from `tests/factory_helpers.py`. Those come
    from the clone's own paths, so `factory.sdlc_path()` names the loaded `sdlc` module's file, which
    `sdlc_stand_in()` requires. The autouse fixture is a copy of `test_land.py`'s, four lines in each
    file. Putting it in `factory_helpers.py` would turn the mode on for every factory file at once.

    Kept real (R2): the CLI tests start `factory.py` itself; the spike check's command starts `sdlc.py`
    as the host's check would; `test_spike_runs_only_git_and_sdlc` replaces `Popen` itself, and the
    mode's swap would hide what it counts. `test_open_seed_writes_the_approved_intent` keeps one whole
    open through `uv run --script`. That way the seed path's process boundary is still proven in its own
    file, not only by `test_autopilot_run_lands_a_seed_through_real_subprocesses`.

    Edge cases the conversion meets:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits; N=${SDLC_CPUS:-2}; timeout 800 uv run --group dev pytest -q -n $N --dist worksteal tests/test_factory_seed.py tests/test_factory_spike.py tests/test_modules.py tests/test_suite_shape.py tests/test_evals.py tests/test_windows.py 2>&1 | tail -8
    echo ---; grep -n "in_process.in_process(monkeypatch, factory, sdlc)" tests/test_factory_seed.py tests/test_factory_spike.py; grep -n "def _in_process(request, monkeypatch)" tests/test_factory_seed.py tests/test_factory_spike.py
    echo ---; git diff main --stat -- scripts plugins/factory/scripts tests/conftest.py check.sh | wc -l
    git grep -c "real_processes" -- tests/test_factory_seed.py tests/test_factory_spike.py
Exit: 0
Output:
    ........................................................................ [ 50%]
    ........................................................................ [ 58%]
    ........................................................................ [ 67%]
    ........................................................................ [ 75%]
    ........................................................................ [ 84%]
    ........................................................................ [ 92%]
    ...............................................................          [100%]
    855 passed in 85.31s (0:01:25)
    ---
    tests/test_factory_seed.py:45:        in_process.in_process(monkeypatch, factory, sdlc)
    tests/test_factory_spike.py:31:        in_process.in_process(monkeypatch, factory, sdlc)
    tests/test_factory_seed.py:42:def _in_process(request, monkeypatch) -> None:
    tests/test_factory_spike.py:28:def _in_process(request, monkeypatch) -> None:
    ---
           0
    tests/test_factory_seed.py:3
    tests/test_factory_spike.py:4

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits; 
    for f in test_patch_round test_factory_gate test_autopilot test_factory_loop test_factory_decisions; do echo $f $(grep -cF 'in_process.in_process(monkeypatch' tests/$f.py); done
    grep -n "sdlc_stand_in" tests/test_factory_tune.py | head -3
    grep -n "def run_main" tests/in_process.py
    echo evals; grep -cF '"--script"' tests/test_evals.py; grep -cF 'in_process.run_main(factory, sdlc, sdlc.main' tests/test_evals.py; grep -cF 'in_process.run_main(factory, sdlc, factory.main' tests/test_factory_agent.py; grep -cF '_module_empties(' tests/test_land.py
    echo docs; grep -cF 'test_train.py and test_land.py otherwise run in-process' pyproject.toml; grep -cF 'test_factory_seed.py and test_factory_spike.py otherwise run in-process' pyproject.toml; grep -cF '`tests/test_factory_spike.py` turn it on' tests/in_process.py; grep -cF 'in the two files' tests/test_land.py; grep -cF 'no stand-in for `_sdlc`' tests/test_autopilot.py; grep -cF 'factory._sdlc()`, as' tests/test_factory_seed.py tests/test_factory_spike.py
    echo parse; grep -cE 'ast\.parse\(.*read_text\(' tests/test_modules.py; grep -cF '@functools.cache' tests/test_modules.py; grep -c get_source_segment tests/test_modules.py tests/test_hand_gate.py tests/test_factory_sweep.py
    echo clocks; for f in test_factory_gate test_hand_gate test_factory_park test_land test_host_cases test_pr_reading; do grep -cE 'time\.(monotonic|time)\(\) - [A-Za-z_]+ *<' tests/$f.py; done
    grep -cF '0.3 > found' tests/test_remote_gate.py; grep -cF '_busy_for(root, 6, ' tests/test_machine.py; grep -cF 'time.sleep(0.8)' tests/test_gate_queue.py; grep -cF 'time.process_time()' tests/test_retro.py; grep -cF '"SETUP_TIMEOUT", 0.5' tests/test_factory_seed.py; grep -cF 'threading.Event().wait(0.1)' tests/test_windows.py; grep -cF children_user tests/test_static_gate.py
    grep -cF '"SLOT_GRACE"' tests/test_machine.py; grep -cF '"SLOT_WAIT", 0.3)' tests/test_machine.py; grep -cF '"SLOT_WAIT", 0.26)' tests/test_machine.py
    echo names; git diff main -- tests | grep -oE '^-def test_[A-Za-z0-9_]+' | cut -c6- | sort -u > /tmp/r.$$; git diff main -- tests | grep -oE '^[+]def test_[A-Za-z0-9_]+' | cut -c6- | sort -u > /tmp/a.$$; comm -23 /tmp/r.$$ /tmp/a.$$; rm /tmp/r.$$ /tmp/a.$$
Exit: 0
Output:
    tests/test_hand_gate.py:0
    tests/test_factory_sweep.py:0
    clocks
    0
    0
    0
    0
    0
    0
    0
    0
    0
    2
    0
    0
    1
    0
    0
    32
    names

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/670-tests-fewer-launches-one-parse-no-clock-waits; grep -czE 'test_land.py`[[:space:]]+run[[:space:]]+the[[:space:]]+landing' docs/CONTRIBUTING.md; grep -cF '`tests/test_factory_seed.py`' docs/CONTRIBUTING.md; grep -czE 'test_factory_spike.py`[[:space:]]+run[[:space:]]+in-process' docs/CONTRIBUTING.md
Exit: 0
Output:
    0
    1
    1

