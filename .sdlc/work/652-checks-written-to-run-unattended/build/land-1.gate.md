GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --failed --remote
Scope: bisect
Bisects: 653-chromium-on-the-browser-shard/build/land-1.gate.md attempt 1
Remote: bisect_remote
Build: d2b5d569df41ab0f
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 306.0
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.0 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $124 would carry it there
    Pushed the scratch commit to the gate mirror (20261228T035726Z-b0246220)
    Remote gate run 52220592756 dispatched
    SDLC-REMOTE-CHECK: 15.0
    ##[group]Run uv run --group dev python tests/remote_gate.py shard "$SHARD" 4
    ^[[36;1muv run --group dev python tests/remote_gate.py shard "$SHARD" 4^[[0m
    shell: /usr/bin/bash -e {0}
    env:
      REF: a3181abfc4b6c883b7941f6268bb97f21e91cec9
      SHARD: 4
      CHANGED:
      CHANGED_SET: false
      UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
    ##[endgroup]
    bringing up nodes...
    bringing up nodes...
    
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
    [gw1] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
            """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
            supervisor runs them many times a session, so what only some runs need goes in a side file
            and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
            38,696; the split left 50,565 and 32,892."""
            for name, ceiling in FACTORY_BUDGETS.items():
                size = BY_ID[name].stat().st_size
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:build's SKILL.md is 31716 bytes, past its 31700
    E           assert 31716 <= 31700
    
    tests/test_skills.py:1903: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:build's SKILL.md is 31716 bytes, past its 31700
    assert 31716 <= 31700
    1 failed in 13.76s
    remote-gate-time 0.010 tests/test_skills.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:build's SKILL.md is 31716 bytes, past its 31700
    Remote gate red (red at gate (4): pytest): run 52220592756
    check.sh --failed: running pytest alone, on the 1 test id attempt 1 of the red gate names
