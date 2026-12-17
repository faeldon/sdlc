# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9253226a-01f8-4877-bc52-376ebb3ba893
Task: land-review

### Call 1

Command:
    git diff --stat 84db9ff0019d846f74664b827defa9db8a82c5ca...HEAD; ls .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews -R
Exit: 1
Output:
     plugins/factory/agents/reviewer-test.md            |   6 +
     tests/conftest.py                                  |   9 +
     tests/test_factory_decisions.py                    |   3 +
     tests/test_factory_edits.py                        |   7 +
     tests/test_factory_loop.py                         |   1 +
     tests/test_land.py                                 |  21 +
     35 files changed, 1367 insertions(+), 1 deletion(-)
    ls: -R: No such file or directory
    .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews:
    build
    checks.md
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs

### Call 2

Command:
    git diff 84db9ff0019d846f74664b827defa9db8a82c5ca...HEAD -- plugins tests
Exit: 0
Output:
    +    tells `_train_stop()` it is committed: no undo is offered, and its work stays put."""
    +    L = factory.landing
    +    root = _repo(tmp_path)
    +    tree = _ready(root, "stale", "stale's one")
    +    _behind_by(root, 25, start=1)
    +    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    +    assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
    +    code, out = _run(capsys, L.cmd_land, tree, "001", "person")
    +    assert (code, out["state"]) == (0, "committed"), out
    +    mine = factory.read_train(root)["changes"][tree.name]
    +    assert not mine.get("pre") and mine["moved"].get("undo"), "only the landing commit says so"
    +    code, out = _run(capsys, L.cmd_train, root, stop=True)
    +    assert code == 0 and out["state"] == "stopped", out
    +    assert "moved_undo" not in out["put_back"][0], out
    +    assert _git(tree, "show", "HEAD:README.md").startswith("stale's one\n"), "its work stays"
    +
    +
     def test_the_behind_bound_is_the_base_branchs(tmp_path) -> None:
         """289 R2: `[land] behind` is read from the base branch alone, a whole number above 0,
         default 20; a change's own is never read, and a bad value warns and leaves the default."""

### Call 3

Command:
    env SDLC_FACTORY_AGENT_SESSION=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_agent.py -k "tell or told or direction or persons_write or agent_session or test_land"
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed, 468 deselected in 39.78s

### Call 4

Command:
    env SDLC_FACTORY_AGENT_SESSION=1 uv run --group dev pytest -v -p no:cacheprovider tests/test_land.py -k "test_a_stop_straight_after_land_offers_no_undo or test_a_stop_offers_no_undo_that_would_drop_a_landed_commit"
Exit: 0
Output:
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.10, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/.venv/bin/python
    rootdir: <path-to-clone>/.claude/worktrees/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 278 items / 276 deselected / 2 selected

    tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit PASSED [ 50%]
    tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo PASSED [100%]

    ====================== 2 passed, 276 deselected in 3.28s =======================

### Call 5

Command:
    grep -rn "AGENT_SESSION_ENV\|SDLC_FACTORY_AGENT_SESSION" tests plugins/factory/scripts
Exit: 0
Output:
    tests/test_factory_agent.py:2094:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_factory_agent.py:2096:    assert seen[-1].get(factory.AGENT_SESSION_ENV) == "1"
    tests/test_factory_agent.py:2103:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_machine.py:1595:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_machine.py:1597:    marker = factory.AGENT_SESSION_ENV
    tests/test_autopilot.py:3171:    """378 R4: no host command the factory starts is given `AGENT_SESSION_ENV`, even while it is
    tests/test_autopilot.py:3173:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_autopilot.py:3174:    assert factory.AGENT_SESSION_ENV not in factory.child_env()
    tests/test_autopilot.py:3175:    assert factory.AGENT_SESSION_ENV not in factory.child_env(2)
    tests/test_autopilot.py:3176:    assert factory.os.environ[factory.AGENT_SESSION_ENV] == "1", "it never edits this environment"
    plugins/factory/scripts/factory.py:4780:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    plugins/factory/scripts/factory.py:4788:    """`AGENT_SESSION_ENV` as this process has it, to give back to an agent's own command, which
    plugins/factory/scripts/factory.py:4790:    value = os.environ.get(AGENT_SESSION_ENV)
    plugins/factory/scripts/factory.py:4791:    return {AGENT_SESSION_ENV: value} if value else {}
    plugins/factory/scripts/factory.py:6628:    `AGENT_SESSION_ENV`, which an agent's own commands get back (`session_marker()`, 378 R4); with
    plugins/factory/scripts/factory.py:6638:        AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD, AGENT_SESSION_ENV,
    plugins/factory/scripts/factory.py:7273:    an agent's session (`AGENT_SESSION_ENV`, R4), at any stage but `build`, with no words, words
    plugins/factory/scripts/factory.py:7276:    if os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:7277:        why = f"tell is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/factory.py:8037:    told[AGENT_SESSION_ENV] = "1"

### Call 6

Command:
    git status --porcelain
Exit: 0
Output:
     M .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/build/land-accept.md
     M .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/runs/land-step.md
     M .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/runs/land-times.jsonl
     M .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/runs/machine-use.jsonl
     M .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/runs/machine-waits.jsonl
     M .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/build/land-1.gate.md

### Call 7

Command:
    env SDLC_FACTORY_AGENT_SESSION=1 uv run --group dev pytest -v -p no:cacheprovider tests/test_factory_agent.py -k "agent_session or tell"
Exit: 0
Output:
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.10, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews/.venv/bin/python
    rootdir: <path-to-clone>/.claude/worktrees/426-tell-tests-run-in-a-session-stop-test-pinned-real-reply-reviews
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 163 items / 161 deselected / 2 selected

    tests/test_factory_agent.py::test_start_says_it_cannot_tell_the_shell_on_windows PASSED [ 50%]
    tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one PASSED [100%]

    ====================== 2 passed, 161 deselected in 0.57s =======================

