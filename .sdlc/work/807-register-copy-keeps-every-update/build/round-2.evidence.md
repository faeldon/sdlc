# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e7299652-2fa1-4bb6-a8c5-0385fc4db1d2
Task: rework

### Call 1

Command:
    python3 - <<'EOF'
    p="tests/test_register_github.py"; s=open(p).read()
    old='''def test_a_lock_that_can_t_be_made_leaves_the_copy_as_today(tmp_path, gh) -> None:
        """807: with no lock file to be had, the copy is still saved and nothing fails."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        (sdlc.git_common_dir(root) / rg.REGISTER_LOCK).mkdir()
    '''
    new='''@pytest.mark.parametrize("how", ["no lock file", "a lock refused"])
    def test_a_lock_that_can_t_be_made_leaves_the_copy_as_today(tmp_path, gh, monkeypatch, how):
        """807: with no lock file to be had, or a lock the filesystem refuses (`ENOLCK` on NFS), the
        copy is still saved and nothing fails."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        if how == "no lock file":
            (sdlc.git_common_dir(root) / rg.REGISTER_LOCK).mkdir()
        else:

            def refused(fd: int) -> None:
                raise OSError(37, "No locks available")

            monkeypatch.setattr(sdlc.closing, "_lock", refused)
    '''
    assert s.count(old)==1; open(p,"w",newline="\n").write(s.replace(old,new))
    EOF
    uv run --group dev ruff format tests/test_register_github.py >/dev/null; uv run --group dev pytest -q tests/test_register_github.py -k "can_t_be_made" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the write's mark is saved
    E       assert False
    E        +  where False = is_file()
    E        +    where is_file = PosixPath('<tmp>/pytest-of-<user>/pytest-7853/test_a_lock_that_can_t_be_made1/repo/.git/sdlc-register.json').is_file
    [This command modified 1 file you've previously read: tests/test_register_github.py. Call Read before editing.]

### Call 2

Command:
    uv run --group dev ruff format --check scripts tests && uv run --group dev ruff check scripts/register_github.py tests/test_register_github.py && uv run --group dev pytest -q tests/test_register_github.py -k "can_t_be_made or two_updates or waits_on_no_landing or int_cant_read" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    263 files already formatted
    All checks passed!
    11 passed, 191 deselected in 3.03s

