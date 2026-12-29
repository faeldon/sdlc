# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7794ce94-503d-46d6-9c29-1df4f37f1d3d
Task: review

### Call 1

Command:
    cd .sdlc/work/673-tidy-after-in-process-tests && ls -R . | head -50 && cat intent.md && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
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
     scripts/sdlc.py            | 16 +++++-----------
     tests/in_process.py        | 14 ++++++++++----
     tests/test_factory_tune.py |  6 ++++--
     tests/test_host_cases.py   | 17 +++++++++++++++--
     tests/test_land.py         | 31 +++++++++++++++++++++++++++++++
     5 files changed, 65 insertions(+), 19 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/673-tidy-after-in-process-tests && git diff $(git merge-base HEAD main) -- scripts tests | head -250
Exit: 0
Output:
    +
    +@needs_uv
    +def test_a_boundary_test_whose_child_runs_sdlc_through_sh_is_refused_unmarked(tmp_path) -> None:
    +    """673: the spike's check, whose `sh -c` child runs `sdlc.py`, fails under the in-process
    +    mode with its `real_processes` mark taken off, so its mark is held by the guard as well as by
    +    `REAL_PROCESS_TESTS`."""
    +    (tmp_path / "unmark673.py").write_text(UNMARK, encoding="utf-8", newline="\n")
    +    name = "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record"
    +    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTEST_")}
    +    env["PYTHONPATH"] = str(tmp_path)
    +    done = subprocess.run(
    +        [sys.executable, "-m", "pytest", "-q", "-p", "unmark673", "-p", "no:cacheprovider",
    +         f"tests/{name}"],
    +        cwd=ROOT, env=env, capture_output=True, encoding="utf-8", errors="replace",
    +    )  # fmt: skip
    +    assert done.returncode == 1 and "1 failed" in done.stdout, done.stdout[-2000:]
    +    assert "InProcessRefused: a script process outside the boundary set" in done.stdout
    +
    +
     # ---------------------------------------------------------------- the message

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_host_cases.py::test_a_timed_out_scope_takes_its_children_with_it tests/test_land.py::test_a_script_process_outside_the_boundary_set_fails tests/test_land.py::test_a_boundary_test_whose_child_runs_sdlc_through_sh_is_refused_unmarked tests/test_land.py::test_the_boundary_set_is_named 2>&1 | tail -8; grep -n "def test_open_seed_writes_the_approved_intent" -B4 tests/*.py | head; grep -n "REAL_SDLC" tests/test_factory_tune.py | head -20
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed in 1.90s
    tests/test_factory_seed.py-871-
    tests/test_factory_seed.py-872-
    tests/test_factory_seed.py-873-@needs_uv
    tests/test_factory_seed.py-874-@pytest.mark.real_processes
    tests/test_factory_seed.py:875:def test_open_seed_writes_the_approved_intent(tmp_path, capsys, monkeypatch) -> None:
    24:REAL_SDLC = factory._sdlc
    105:    monkeypatch.setattr(factory, "_sdlc", REAL_SDLC)

### Call 4

Command:
    d=$(mktemp -d) && printf 'def pytest_collection_modifyitems(items):\n    for item in items:\n        item.own_markers[:] = [m for m in item.own_markers if m.name != "real_processes"]\n' > $d/unmark673.py && env -i HOME=$HOME PATH=$PATH PYTHONPATH=$d uv run --group dev python -m pytest -q -p unmark673 -p no:cacheprovider tests/test_factory_seed.py::test_open_seed_writes_the_approved_intent 2>&1 | tail -6; sed -n 95,110p tests/test_factory_tune.py
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.23s


    # ---------------------------------------------------------------- the output and the keys


    def test_tune_prints_a_key_a_line_and_writes_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
        """R1: one JSON object, its parts `window`, `keys`, `core`, `core_why`, `overall`, `max_runs`
        and `warnings`, a key or an `overall` row a line, read from the main checkout from any
        checkout; nothing in the checkout, the git common dir or the refs changes, the one run of
        `sdlc.py tune` included (631)."""
        monkeypatch.setattr(factory, "_sdlc", REAL_SDLC)
        root = _repo(tmp_path)
        _factory(root, "001-reopen-drafts", _run_files())
        _close(root, "002-draft-titles")
        elsewhere = tmp_path / "elsewhere"
        _git(root, "worktree", "add", "-q", "-b", "002-other", str(elsewhere))

### Call 5

Command:
    d=$(mktemp -d) && printf 'def pytest_collection_modifyitems(items):\n    for item in items:\n        item.own_markers[:] = [m for m in item.own_markers if m.name != "real_processes"]\n' > $d/unmark673.py && for t in test_factory_seed.py::test_open_seed_writes_the_approved_intent test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record; do env PYTHONPATH=$d python3 -m pytest -q -p unmark673 -p no:cacheprovider tests/$t 2>&1 | tail -3; done; sed -n 870,930p tests/test_factory_seed.py | grep -n "sdlc\|_sh\|Popen\|run(" 
Exit: 0
Output:
    <home>/.local/share/mise/installs/python/latest/bin/python3: No module named pytest
    <home>/.local/share/mise/installs/python/latest/bin/python3: No module named pytest
    1:    return tree, tree / ".sdlc" / "work" / name
    11:    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    33:def test_open_seed_refuses_a_draft_changed_since_shown(tmp_path, capsys, monkeypatch) -> None:
    39:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    43:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    46:    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    52:def test_open_seed_refuses_a_seed_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    58:    real_sdlc = factory._sdlc
    60:    def sdlc_spy(args, cwd):

### Call 6

Command:
    d=$(mktemp -d) && printf 'def pytest_collection_modifyitems(items):\n    for item in items:\n        item.own_markers[:] = [m for m in item.own_markers if m.name != "real_processes"]\n' > $d/unmark673.py && for t in test_factory_seed.py::test_open_seed_writes_the_approved_intent test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record; do env PYTHONPATH=$d uv run --group dev python -m pytest -q -p unmark673 -p no:cacheprovider tests/$t 2>&1 | tail -3; done; grep -n "worktree_setup\|_sh(" tests/test_factory_seed.py | sed -n 1,10p
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.50s
    =========================== short test summary info ============================
    FAILED tests/test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record
    1 failed in 0.53s
    327:    assert (out["closes"], out["origin"], out["worktree_setup"]) == ([12, 15], "self", None)
    376:def test_seed_with_worktree_setup_runs_nothing(tmp_path, capsys) -> None:
    377:    """285 R4: a repo with `commands.worktree_setup` is no refusal: `seed` names it and runs
    381:    root = _host(tmp_path, f'[commands]\nworktree_setup = "{command}"\n')
    384:    assert out["worktree_setup"] == command and not marker.exists()
    1234:        '[commands]\nworktree_setup = "make deps"\n', encoding="utf-8"
    1239:    assert code == 1 and any("worktree_setup" in r for r in out["refusals"]), out
    1260:    return f'[commands]\nworktree_setup = "{command}"\n'
    1264:def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
    1314:def test_a_failed_worktree_setup_is_reported_not_a_stop(tmp_path, capsys, monkeypatch) -> None:

### Call 7

Command:
    sed -n 873,900p tests/test_factory_seed.py; grep -n "Popen\|def _sh\|worktree_setup" scripts/factory.py | head -20
Exit: 0
Stages: 2 0
Output:
        name = out["change"]
        number = name.split("-")[0]
        assert name.endswith("-keep-drafts")
        tree, change = _change_of(root, name)
        assert Path(out["worktree"]).resolve() == tree.resolve()
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert text.startswith(f"---\nid: {number}\nslug: keep-drafts\ntier: 1\n"), text
        meta = factory.run_records.frontmatter(text)
        assert (meta["idea"], meta["closes"], meta["serves"], meta["origin"]) == (
            FILED,
            "[12, 15]",
            "none",
            "self",
        )
        assert "fixes" not in meta and "opened_by" not in meta, "an idea fixes nothing"
        assert meta["stage"] == "plan" and meta["opened"], "new's own lines kept"
        assert _body(text) == _body(draft).replace("# NNN — ", f"# {number} — ", 1)


    ugrep: warning: scripts/factory.py: No such file or directory

