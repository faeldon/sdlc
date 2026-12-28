GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Fallback: the static tests are red here, so the remote wasn't started
Build: 253671bde098c19c
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 4.8
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ......F.                                                                 [100%]
    =================================== FAILURES ===================================
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
    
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
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 7 passed, 724 deselected in 3.13s
    The remote gate couldn't run: the static tests are red here, so the remote wasn't started. The gate to run here: ./check.sh.
    All checks passed!
    583 files already formatted
    ......F.                                                                 [100%]
    =================================== FAILURES ===================================
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
    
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
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 7 passed, 724 deselected in 1.35s
