# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 765027d2-7e58-4b97-821e-8544fe84796f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/587-pin-what-no-test-proves .sdlc/work/587-pin-what-no-test-proves/build 2>&1 | head -30; git diff --stat 21164f61cb48f957e76faad0d4cd10b6e0da060f...HEAD | tail -20
Exit: 0
Output:
     .../runs/land-times.jsonl                          |    1 +
     .../runs/machine-use.jsonl                         |   74 +
     .../runs/machine-waits.jsonl                       |    8 +
     .../587-pin-what-no-test-proves/runs/mend-causes   |    1 +
     .sdlc/work/587-pin-what-no-test-proves/runs/mended |    1 +
     .../work/587-pin-what-no-test-proves/runs/owed.md  |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    7 +
     .../work/587-pin-what-no-test-proves/runs/step.md  |    6 +
     scripts/register_github.py                         |   56 +-
     tests/conftest.py                                  |    8 +-
     tests/test_pull_request.py                         |   33 +-
     tests/test_register_github.py                      |   38 +
     tests/test_train.py                                |   62 +-
     41 files changed, 2340 insertions(+), 43 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/587-pin-what-no-test-proves/.sdlc/work/587-pin-what-no-test-proves && cat intent.md; head -30 build/round-1.gate.md; cat checks.md 2>&1 | head; cd ../../..; git diff 21164f61cb48f957e76faad0d4cd10b6e0da060f...HEAD -- scripts tests
Exit: 0
Output:
    +    _reviewed(folder)
    +    text = factory.gate_path(folder, 1).read_text(encoding="utf-8")
    +    assert f"Command: {remote}\nScope: round\n" in text and "From: check" in text, text
    +    [changed] = [x[len("Changed: ") :] for x in text.splitlines() if x.startswith("Changed: ")]
    +    _file_an_idea(root, capfd, 1)
    +    _begin(root, capfd)
    +    readings = drive_train(factory, root, capfd)
    +    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    +    [gate] = [r for r in readings if r["next"] == "gate"]
    +    assert gate.get("rest") == rest, gate
    +    assert f"Command: {rest}\nScope: land_rest\n" in _landed_gate_text(root, tree.name)
    +    told = land_told.read_text(encoding="utf-8")
    +    assert told == round_told.read_text(encoding="utf-8"), told
    +    assert "aa.txt" in told.split("\n") and ".sdlc/work/" not in told, told
    +    assert factory.changed_digest(told) == changed
    +
    +
     @needs_uv
     @pytest.mark.parametrize("case", ["unset", "other-digest"])
     def test_a_round_scope_gate_runs_check_without_its_remainder(tmp_path, capsys, case) -> None:

### Call 3

Command:
    grep -E "^(GATE|Verdict|Scope|Exit)" .sdlc/work/587-*/build/round-1.gate.md; N=${SDLC_CPUS:-2}; uv run --group dev pytest -q -p no:cacheprovider tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is tests/test_train.py::test_a_remote_round_gate_taken_before_the_report_runs_land_rest 2>&1 | tail -8
Exit: 0
Output:
    GATE: PASS
    Verdict: PASS
    Scope: round
    Exit: 0
    Verdict: PASS
    Scope: round
    Exit: 0
    ...........................                                              [100%]
    27 passed in 18.48s

