# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f741c7cb-72b9-4fa4-a4c6-af205dc24ddd
Task: review

### Call 1

Command:
    cd .sdlc/work/654-session-starts-written-whole && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Build: c8cbf17395fb144e
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 434.0
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/654-session-starts-written-whole && git diff $(git merge-base HEAD main) --stat | tail -8; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    +    so a reader without the lock only meets a vouched version (654)."""
         path = folder / run_records.SESSION_STARTS
    -    before = path.read_text(encoding="utf-8") if path.is_file() else ""
    -    text = before + ("\n" if before and not before.endswith("\n") else "") + json.dumps(row) + "\n"
    -    _vouch(root, folder, path, text)
    -    path.parent.mkdir(parents=True, exist_ok=True)
    -    path.write_text(text, encoding="utf-8", newline="\n")
    +    rel = path.relative_to(folder).as_posix()
    +    with _records_locked(root) as where:
    +        before = path.read_text(encoding="utf-8") if path.is_file() else ""
    +        if path.is_file() and not vouched_text(root, folder, rel, before):
    +            raise OSError(f"{rel} isn't a record the script wrote")
    +        sep = "\n" if before and not before.endswith("\n") else ""
    +        text = before + sep + json.dumps(row) + "\n"
    +        _ledger_append_held(where, _ledger_line(folder.name, rel, text))
    +        path.parent.mkdir(parents=True, exist_ok=True)
    +        _write_atomic(path, text)


     def session_start(root: Path, folder: Path, session: str) -> dict | None:

### Call 3

Command:
    grep -n "def vouched_text\|def _write_atomic\|^from contextlib\|^import contextlib" plugins/factory/scripts/factory.py | head; git diff $(git merge-base HEAD main) -- tests | grep '^+def test\|^+.*def test'; SDLC_CPUS=2 uv run --group dev pytest tests/test_factory_agent.py -q -k "session_start or unvouched or edited" -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Output:
    143:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    5811:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    6944:def _write_atomic(path: Path, text: str) -> None:
    +def test_session_starts_recorded_at_once_lose_no_row(tmp_path) -> None:
    +def test_a_reader_never_refuses_session_starts_being_written(tmp_path) -> None:
    +def test_a_session_start_is_never_added_to_an_edited_file(tmp_path) -> None:
    .....                                                                    [100%]
    5 passed, 169 deselected in 3.33s

### Call 4

Command:
    SDLC_CPUS=2 uv run --group dev pytest tests/test_factory_agent.py -q -k "lose_no_row or never_refuses or never_added" -p no:cacheprovider 2>&1 | tail -4; git diff $(git merge-base HEAD main) -- tests/test_autopilot.py; sed -n 6944,6960p plugins/factory/scripts/factory.py
Exit: 0
Output:
         envs = sorted(seen.iterdir())
         assert len(envs) >= 2, "the loop's gate and the train's tip gate each ran the check"
    def _write_atomic(path: Path, text: str) -> None:
        """Write `text` to `path` through a temp file in its directory and `os.replace()`, so a reader
        never meets it half written."""
        fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".sdlc-factory-tmp-")
        os.close(fd)
        try:
            Path(tmp).write_text(text, encoding="utf-8", newline="\n")
            os.replace(tmp, path)
        except BaseException:
            Path(tmp).unlink(missing_ok=True)
            raise


    def _record_write(path: Path, text: str, append: bool = False) -> None:
        """Write one of the machine's records: replaced atomically, or with `append` added to the end
        of `path`, its folder made first. Raises what the write raises; every caller drops `OSError`.
        An append never follows a symlink (409): a record in a change's tree is the builder's to

### Call 5

Command:
    SDLC_CPUS=2 uv run --group dev pytest tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses -q -p no:cacheprovider 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 15.27s

