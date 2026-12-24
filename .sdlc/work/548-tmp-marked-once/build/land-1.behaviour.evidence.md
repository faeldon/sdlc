# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f53111fd-29c3-4d49-a0dc-8a0332426cc7
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/548-tmp-marked-once; ls -R .sdlc/work/548-tmp-marked-once; git diff 19e9ce812ba95a3bfb24e1ed83c7a205b2670b83...HEAD --stat; echo $SDLC_CPUS
Exit: 75
Output:
    548-tmp-marked-once: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/548-tmp-marked-once; ls -R .sdlc/work/548-tmp-marked-once; git diff 19e9ce812ba95a3bfb24e1ed83c7a205b2670b83...HEAD --stat; echo $SDLC_CPUS
Exit: 0
Output:
     .../548-tmp-marked-once/reviews/round-1/code.md    |  25 ++
     .../548-tmp-marked-once/reviews/round-1/docs.md    |  23 ++
     .../548-tmp-marked-once/runs/approver.sessions     |   1 +
     .../work/548-tmp-marked-once/runs/builder.sessions |   1 +
     .sdlc/work/548-tmp-marked-once/runs/costs.jsonl    |   5 +
     .sdlc/work/548-tmp-marked-once/runs/land-step.md   |   6 +
     .../548-tmp-marked-once/runs/machine-use.jsonl     |  34 ++
     .../548-tmp-marked-once/runs/machine-waits.jsonl   |   8 +
     .sdlc/work/548-tmp-marked-once/runs/owed.md        |   5 +
     .../548-tmp-marked-once/runs/ready-waits.jsonl     |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../548-tmp-marked-once/runs/session-start.jsonl   |   3 +
     .sdlc/work/548-tmp-marked-once/runs/step.md        |   6 +
     scripts/run_records.py                             |   6 +-
     tests/test_evidence_record.py                      |  11 +-
     tests/test_factory_gate.py                         |  43 +++
     27 files changed, 978 insertions(+), 4 deletions(-)
    1

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/548-tmp-marked-once; W=.sdlc/work/548-tmp-marked-once; cat $W/intent.md $W/decision.md $W/findings.md $W/build/land-1.gate.md; ls $W/checks.md; git diff 19e9ce812ba95a3bfb24e1ed83c7a205b2670b83...HEAD -- scripts tests
Exit: 0
Output:
    +    """548: on a Mac with `TMPDIR=/tmp`, `/tmp` is a link to `/private/tmp`: a path marked by the
    +    longer spelling isn't marked again by the shorter."""
    +    root = _temp_at_tmp(tmp_path, monkeypatch, "/private/tmp")
    +    text = "/private/tmp/tmp.a1 and /tmp/tmp.a1\n"
    +    assert factory._placeholders(text, root) == "<tmp>/tmp.a1 and <tmp>/tmp.a1\n"
    +
    +
    +def test_a_redirect_s_path_is_still_marked(tmp_path, monkeypatch) -> None:
    +    """548: only a mark's own `>` keeps the path after it: a redirect's doesn't, nor does a line's
    +    start, a space, a quote or an `=`."""
    +    root = _temp_at_tmp(tmp_path, monkeypatch, "/tmp")
    +    text = "/tmp/a >/tmp/b 2>>/tmp/c '/tmp/d' \"/tmp/e\" F=/tmp/f /var/tmp/g /tmpfoo\n"
    +    assert factory._placeholders(text, root) == (
    +        "<tmp>/a ><tmp>/b 2>><tmp>/c '<tmp>/d' \"<tmp>/e\" F=<tmp>/f /var/tmp/g /tmpfoo\n"
    +    )
    +
    +
     def test_every_reply_is_filed_without_this_machine_s_paths(
         tmp_path, capsys, claude, monkeypatch
     ) -> None:

### Call 4

Command:
    TMPDIR=/tmp uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 2.11s

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py::test_a_path_right_after_a_mark_is_not_marked_again tests/test_factory_gate.py::test_a_temp_folder_with_two_spellings_is_marked_once tests/test_factory_gate.py::test_a_redirect_s_path_is_still_marked tests/test_factory_gate.py::test_a_path_is_marked_only_as_a_whole_path tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 50.33s

### Call 6

Command:
    TMPDIR=/tmp python3 -B -c "
    import importlib.util, tempfile
    from pathlib import Path
    s = importlib.util.spec_from_file_location('rr', 'scripts/run_records.py')
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    print(tempfile.gettempdir(), Path('/tmp').resolve())
    root = Path.cwd()
    for t in ['/tmp/tmp.a1/host', '<tmp>/tmp.a1/host', '/private/tmp/tmp.a1', 'echo x >/tmp/f']:
        once = m.placeholders(t, root, root)
        print(repr(t), '->', repr(once), '->', repr(m.placeholders(once, root, root)))
    "
Exit: 0
Output:
    /tmp /private/tmp
    '/tmp/tmp.a1/host' -> '<tmp>/tmp.a1/host' -> '<tmp>/tmp.a1/host'
    '<tmp>/tmp.a1/host' -> '<tmp>/tmp.a1/host' -> '<tmp>/tmp.a1/host'
    '/private/tmp/tmp.a1' -> '<tmp>/tmp.a1' -> '<tmp>/tmp.a1'
    'echo x >/tmp/f' -> 'echo x ><tmp>/f' -> 'echo x ><tmp>/f'

