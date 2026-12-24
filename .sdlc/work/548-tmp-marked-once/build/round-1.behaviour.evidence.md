# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 76755654-9377-45f5-a4bd-ef5a2d955cfe
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/548-tmp-marked-once; ls .sdlc/work/548-tmp-marked-once .sdlc/work/548-tmp-marked-once/build .sdlc/work/548-tmp-marked-once/reviews; git log --oneline -6; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
    build
    intent.md
    runs

    .sdlc/work/548-tmp-marked-once/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    8fddd359 File 2026-12-24-8
    a08be7bb Close 544-failed-scratch-move-stays-home
    be073e6e A failed call into a scratch directory leaves the session at home
    6dde8e8a Close 536-pr-state-on-board-and-status
    de14a80d The board and status show each pull request as GitHub has it, and teammates' open ones
    d4822e21 Retrospective 2026-12-24
     M scripts/run_records.py
     M tests/test_evidence_record.py
     M tests/test_factory_gate.py
    ?? .sdlc/work/548-tmp-marked-once/
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/548-tmp-marked-once; git diff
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

### Call 3

Command:
    TMPDIR=/tmp uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.34s

### Call 4

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_factory_gate.py::test_a_path_is_marked_only_as_a_whole_path tests/test_factory_gate.py::test_a_path_right_after_a_mark_is_not_marked_again tests/test_factory_gate.py::test_a_temp_folder_with_two_spellings_is_marked_once tests/test_factory_gate.py::test_a_redirect_s_path_is_still_marked
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 1.58s

### Call 5

Command:
    TMPDIR=/tmp uv run --quiet --group dev python -B -c '
    import subprocess, sys, tempfile, types
    from pathlib import Path
    new = Path("scripts/run_records.py").read_text(encoding="utf-8")
    old = subprocess.run(["git", "show", "HEAD:scripts/run_records.py"], capture_output=True, encoding="utf-8", check=True).stdout
    text = "cd /private/tmp/tmp.a1/host; cd /tmp/tmp.a1/host; echo x >/tmp/f; /var/tmp/g /tmpfoo <tmp>/pytest-of-<user>/tmp.a1 <path-to-clone>/tmp/x <home>/tmp/x\n"
    root = Path.cwd()
    print("tempdir", tempfile.gettempdir(), Path(tempfile.gettempdir()).resolve())
    for name, src in (("base", old), ("change", new)):
        mod = types.ModuleType("rr_" + name)
        mod.__file__ = str(root / "scripts/run_records.py")
        sys.modules[mod.__name__] = mod
        exec(compile(src, mod.__file__, "exec"), mod.__dict__)
        once = mod.placeholders(text, root, root)
        print(name, "once ", once, end="")
        print(name, "twice", mod.placeholders(once, root, root), end="")
    '
Exit: 0
Output:
    tempdir /tmp /private/tmp
    base once  cd <tmp><tmp>.a1/host; cd <tmp>/tmp.a1/host; echo x ><tmp>/f; /var/tmp/g /tmpfoo <tmp>/pytest-of-<user><tmp>.a1 <path-to-clone><tmp>/x <home><tmp>/x
    base twice cd <tmp><tmp>.a1/host; cd <tmp><tmp>.a1/host; echo x ><tmp>/f; /var/tmp/g /tmpfoo <tmp>/pytest-of-<user><tmp>.a1 <path-to-clone><tmp>/x <home><tmp>/x
    change once  cd <tmp>/tmp.a1/host; cd <tmp>/tmp.a1/host; echo x ><tmp>/f; /var/tmp/g /tmpfoo <tmp>/pytest-of-<user>/tmp.a1 <path-to-clone>/tmp/x <home>/tmp/x
    change twice cd <tmp>/tmp.a1/host; cd <tmp>/tmp.a1/host; echo x ><tmp>/f; /var/tmp/g /tmpfoo <tmp>/pytest-of-<user>/tmp.a1 <path-to-clone>/tmp/x <home>/tmp/x

