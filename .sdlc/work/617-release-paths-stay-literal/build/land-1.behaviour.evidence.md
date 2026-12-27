# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 78385f58-084e-44f3-835b-5e01d598d728
Task: land-review

### Call 1

Command:
    cat .sdlc/work/617-release-paths-stay-literal/intent.md; ls .sdlc/work/617-release-paths-stay-literal .sdlc/work/617-release-paths-stay-literal/build; cat .sdlc/work/617-release-paths-stay-literal/checks.md; git diff 077f01f6eded007818638a551ec8819a008f987b...HEAD --stat
Exit: 0
Output:
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   7 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  51 ++
     .../617-release-paths-stay-literal/runs/owed.md    |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .../617-release-paths-stay-literal/runs/step.md    |   6 +
     scripts/closing.py                                 |  10 +-
     scripts/sdlc.py                                    |  16 +-
     tests/test_release.py                              |  73 +++
     tests/test_release_pull_request.py                 |  18 +
     tests/test_train.py                                |  23 +
     36 files changed, 1328 insertions(+), 12 deletions(-)

### Call 2

Command:
    cat .sdlc/work/617-release-paths-stay-literal/build/round-1.gate.md; git diff 077f01f6eded007818638a551ec8819a008f987b...HEAD -- scripts tests
Exit: 0
Output:
    +    root = _plain_repo(tmp_path)
    +    real = subprocess.Popen
    +    said = '{"done": [], "refusals": [], "files": ["caf\\udce9.lock"]}'
    +
    +    def popen(argv, *args, **kwargs):
    +        if Path(str(argv[0])).stem == "git":
    +            return real(argv, *args, **kwargs)
    +        return _FakeChild(said)
    +
    +    monkeypatch.setattr(sdlc.closing.subprocess, "Popen", popen)
    +    capsys.readouterr()
    +    sdlc.closing._handoff(root, ["001"], "merged", {"change": "001", "refusals": [], "done": []})
    +    printed = capsys.readouterr().out
    +    assert '"caf\\udce9.lock"' in printed, printed
    +    assert json.loads(printed)["files"] == ["caf\udce9.lock"]
    +
    +
     @pytest.mark.portable
     def test_the_handoff_asks_for_the_release_only_on_its_own_hold(tmp_path, monkeypatch) -> None:
         """451 R1: `LOCK_RELEASE_ENV` goes beside `LOCK_HELD_ENV` only when the caller gave a

### Call 3

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_release.py::test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8 tests/test_release.py::test_a_committed_name_that_isn_t_utf_8_is_never_unready tests/test_release.py::test_a_file_named_as_a_glob_is_released_alone tests/test_release.py::test_putting_back_a_file_named_as_a_glob_leaves_the_rest tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ......                                                                   [100%]
    6 passed in 2.80s

