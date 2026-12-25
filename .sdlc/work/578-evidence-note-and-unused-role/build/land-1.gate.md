GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh --remote
Remote: land_remote
Build: 86e31a32b442b91a
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 559.6
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    ........................................................................ [ 91%]
    ........................................................................ [ 94%]
    .....s.................................................................. [ 96%]
    ........................................................................ [ 99%]
    ...........                                                              [100%]
    =================================== FAILURES ===================================
    __________ test_prose_counts_the_factory_s_skills_where_it_is_in_play __________
    [gw1] linux -- Python 3.14.4 /home/<name>/work/<checkout>/.venv/bin/python
    
    tmp_path = PosixPath('/tmp/pytest-of-runner/pytest-0/popen-gw1/test_prose_counts_the_factory_0')
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x7fe78a37b540>
    
        def test_prose_counts_the_factory_s_skills_where_it_is_in_play(tmp_path: Path, monkeypatch) -> None:
            """508 R10: `prose.factory_skills` sizes each of the factory's skills as `skills` does its
            core's, `script_calls` counting `factory.py`, only where the factory is in play
            (`_factory_in_play()`), and leaves `prose.skills` as it was."""
            root = _repo(tmp_path)
            monkeypatch.setattr(sdlc, "_own_repo", lambda home: False)
            monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
            without = _retro(root)["prose"]
            assert "factory_skills" not in without, "the factory isn't in play"
            monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
            prose = _retro(root)["prose"]
            assert prose["skills"] == without["skills"]
            folder = ROOT / "plugins" / "factory" / "skills"
            assert set(prose["factory_skills"]) == {p.parent.name for p in folder.glob("*/SKILL.md")}
            build = prose["factory_skills"]["build"]
            assert build["bytes"] == (folder / "build" / "SKILL.md").stat().st_size
            assert build["est_tokens"] == build["bytes"] // 4 and build["script_calls"] >= 20
            assert set(build["branches"]) == {"seed.md", "patch-round.md", "hold.md", "rerun.md",
                                              "park.md", "answers.md", "words.md"}  # fmt: skip
    >       assert set(prose["factory_skills"]["land"]["branches"]) == {"cases.md", "resume.md"}
    E       AssertionError: assert {'cases.md', ..., 'resume.md'} == {'cases.md', 'resume.md'}
    E
    E         Extra items in the left set:
    E         'pr.md'
    E
    E         Full diff:
    E           {
    E               'cases.md',
    E         +     'pr.md',
    E               'resume.md',
    E           }
    
    tests/test_retro.py:817: AssertionError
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
    E           AssertionError: sdlc-factory:land's SKILL.md is 33014 bytes, past its 33000
    E           assert 33014 <= 33000
    
    tests/test_skills.py:1804: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play - AssertionError: assert {'cases.md', ..., 'resume.md'} == {'cases.md', 'resume.md'}
    
      Extra items in the left set:
      'pr.md'
    
      Full diff:
        {
            'cases.md',
      +     'pr.md',
            'resume.md',
        }
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33014 bytes, past its 33000
    assert 33014 <= 33000
    2 failed, 2600 passed, 1 skipped in 445.37s (0:07:25)
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_retro.py::test_prose_counts_the_factory_s_skills_where_it_is_in_play - AssertionError: assert {'cases.md', ..., 'resume.md'} == {'cases.md', 'resume.md'}
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33014 bytes, past its 33000
    Remote gate red (red at gate (2): pytest): run 51800877180
