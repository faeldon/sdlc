# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a94cb47d-02dc-4491-90f1-66e8bb6a3ceb
Task: review

### Call 1

Command:
    ls .sdlc/work/324-test-gaps-gate-popen .sdlc/work/324-test-gaps-gate-popen/build && git status --short && git log --oneline -5 && git diff main --stat
Exit: 0
Output:
    build
    intent.md
    runs

    .sdlc/work/324-test-gaps-gate-popen/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M tests/test_land.py
     M tests/test_windows.py
    ?? .sdlc/work/324-test-gaps-gate-popen/
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
    9557a43a Close 310-gate-faster
    d3a7487f The train reads git once per question, and the slow and drifted tests are pruned
    23e893be File 2026-12-08-19
     tests/test_land.py    | 25 +++++++++++++++++++++++++
     tests/test_windows.py | 43 ++++++++++++++++++++++++++++++++++++-------
     2 files changed, 61 insertions(+), 7 deletions(-)

### Call 2

Command:
    git diff main
Exit: 0
Output:
         assert bad == [], f"{script.name}: shell= at {bad}"


    +def test_a_popen_breaking_a_rule_is_caught() -> None:
    +    """Seed 2026-12-08-21: the encoding and `shell=` scans read `subprocess.Popen` as they read
    +    `subprocess.run`, so a new `Popen` in text mode with no encoding, or with `shell=`, fails."""
    +    source = (
    +        "subprocess.Popen(argv, text=True)\n"
    +        'subprocess.Popen(argv, text=True, encoding="utf-8")\n'
    +        "subprocess.Popen(argv, stdout=out_f)\n"
    +        'subprocess.Popen("echo hi", shell=True)\n'
    +        "Popen(argv, universal_newlines=True)\n"
    +    )
    +    assert _unencoded_text_calls(source) == [1, 5]
    +    assert _shell_calls(source) == [4]
    +
    +
     def _unlf_writes(source: Path | str) -> list[int]:
         """The lines of each text write that names no `newline=`: a `write_text`, or an `open` in a
         text mode that writes (`w`, `a`, `x` or `+`, no `b`), builtin or `Path.open`. `os.open` takes

### Call 3

Command:
    uv run --group dev pytest -q tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_land.py::test_an_unvouched_pass_is_not_passed tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 45%]
    ........................................................................ [ 91%]
    ..............                                                           [100%]
    158 passed in 81.77s (0:01:21)

### Call 4

Command:
    grep -n -A22 '^def _calls' tests/test_windows.py; grep -n 'pytestmark\|^SCRIPTS' -A2 tests/test_windows.py; grep -rn 'Popen\|_unvouched_refusal' scripts plugins/factory/scripts
Exit: 0
Output:
    313-        isinstance(node, ast.Assign)
    314:        and any(isinstance(t, ast.Name) and t.id == "pytestmark" for t in node.targets)
    315-        and "portable" in ast.unparse(node.value)
    316-        for node in tree.body
    --
    386:    assert _unencoded("pytestmark = pytest.mark.portable\ndef test_c(p):\n    p.read_text()\n") == [
    387-        3
    388-    ]
    plugins/factory/scripts/landing.py:1427:        why = factory._unvouched_refusal(root, folder, path)
    plugins/factory/scripts/landing.py:3334:            proc = subprocess.Popen(
    plugins/factory/scripts/factory.py:4766:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    plugins/factory/scripts/factory.py:5763:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:5773:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:5810:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:8517:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:8549:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:9986:def _stop(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/factory.py:10086:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    plugins/factory/scripts/factory.py:10111:) -> tuple[subprocess.Popen | None, int | None]:
    plugins/factory/scripts/factory.py:10142:            proc = subprocess.Popen(

### Call 5

Command:
    mktemp -d /tmp/behaviour324.XXXXXX
Exit: 0
Output:
    /tmp/behaviour324.dBPq8Z

### Call 6

Command:
    rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees ./ /tmp/behaviour324.dBPq8Z/ && python3 -I - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/behaviour324.dBPq8Z/plugins/factory/scripts/factory.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    assert "_unvouched_refusal(root, folder, path)" in lines[5809]
    lines[5809] = lines[5809].replace("_unvouched_refusal(root, folder, path)", "None")
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    q = Path("/tmp/behaviour324.dBPq8Z/plugins/factory/scripts/landing.py")
    q.write_text(q.read_text(encoding="utf-8") + '\n\ndef _planted():\n    subprocess.Popen("x", text=True, shell=True)\n', encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    uv run --project /tmp/behaviour324.dBPq8Z --group dev pytest -q -p no:cacheprovider --rootdir /tmp/behaviour324.dBPq8Z -c /tmp/behaviour324.dBPq8Z/pyproject.toml /tmp/behaviour324.dBPq8Z/tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write /tmp/behaviour324.dBPq8Z/tests/test_windows.py::test_every_text_subprocess_names_its_encoding /tmp/behaviour324.dBPq8Z/tests/test_windows.py::test_no_shell_true_anywhere
Exit: 1
Output:
    ___________________ test_no_shell_true_anywhere[landing.py] ____________________

    script = PosixPath('/private/tmp/behaviour324.dBPq8Z/plugins/factory/scripts/landing.py')

        @pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
        def test_no_shell_true_anywhere(script: Path) -> None:
            """R7: a host's commands go through `_sh()`, never `shell=True`, which is `cmd.exe` there."""
            bad = _shell_calls(script)
    >       assert bad == [], f"{script.name}: shell= at {bad}"
    E       AssertionError: landing.py: shell= at [4127]
    E       assert [4127] == []
    E
    E         Left contains one more item: 4127
    E         Use -v to get more diff

    tests/test_windows.py:254: AssertionError
    =========================== short test summary info ============================
    FAILED ../../../../../../../tmp/behaviour324.dBPq8Z/tests/test_windows.py::test_every_text_subprocess_names_its_encoding[landing.py]
    FAILED ../../../../../../../tmp/behaviour324.dBPq8Z/tests/test_windows.py::test_no_shell_true_anywhere[landing.py]
    2 failed, 41 passed in 14.91s

### Call 8

Command:
    grep -n 'factory.py\|^FACTORY\|spec_from_file\|^REPO\|^factory\b\|^factory =' /tmp/behaviour324.dBPq8Z/tests/test_land.py | head -20; grep -n -B3 -A8 'if why := _unvouched_refusal\|if why := None' /tmp/behaviour324.dBPq8Z/plugins/factory/scripts/factory.py | sed -n '/58[01][0-9]/p'
Exit: 0
Output:
    2298:    """199 R1, R7: `factory.py accept` puts each version of `build/land-accept.md` in the ledger
    2382:    """103 R5, 156 R11: `factory.py cases` runs `sdlc.py run-cases` for one change and writes the
    2572:    refused("factory.py accept 001")
    2575:    refused("factory.py accept 001")
    2579:    refused("factory.py cases 001")
    3194:    yes through `factory.py` alone: every change closed on main, the carried seed in the
    3354:    script = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    4324:    assert "eject" not in plain and "factory.py resolve" not in plain, plain
    5807-    verdict = "PASS" if code == 0 and not changed else "FAIL"
    5808-    # Checked again after the slot wait and the run, before the earlier record is read: one
    5809-    # rewritten by hand meanwhile would be vouched along with this attempt.
    5810:    if why := None:
    5811-        why = why.replace("nothing was run", "this attempt was not recorded")
    5812-        return emit({"change": folder.name, "refusals": [why]}, 1)
    5813-    attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
    5814-    output = _placeholders(output, root)
    5815-    tail = "".join(f"    {line}\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
    5816-    tail = tail or "    (no output)\n"
    5817-    tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
    5818-    section = (

### Call 9

Command:
    grep -n '' plugins/factory/scripts/factory.py | sed -n '5750,5780p'
Exit: 0
Output:
    5761:            return emit({"refusals": ["no landing round is under way: run land first"]}, 1)
    5762:        path = (land_build_path if build else land_gate_path)(folder, n)
    5763:        if why := _unvouched_refusal(root, folder, path):
    5764:            return emit({"change": folder.name, "refusals": [why]}, 1)
    5765:        built = landed_build(root)
    5766:        # Before the tree is hashed, so the gate finds it as the record leaves it.
    5767:        _record_land(root, folder, "gate")
    5768:    else:
    5769:        n = build_round(folder)
    5770:        if n == 0:
    5771:            return emit({"refusals": ["no builder report yet: build/round-1.md comes first"]}, 1)
    5772:        path, built = gate_path(folder, n), build_hash(folder, n)
    5773:        if why := _unvouched_refusal(root, folder, path):
    5774:            return emit({"change": folder.name, "refusals": [why]}, 1)
    5775:    cfg = load_config(root)[0]
    5776:    # A landing's gate goes ahead of every build round's (309 R5).
    5777:    level = "land" if land else "normal"
    5778:    try:
    5779:        with gate_slot(root, cfg["gate_jobs"], folder.name, level) as (slot, waited):
    5780:            before = _tree_hashes(root, base)

### Call 10

Command:
    cp plugins/factory/scripts/factory.py /tmp/behaviour324.dBPq8Z/plugins/factory/scripts/factory.py && python3 -I - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/behaviour324.dBPq8Z/plugins/factory/scripts/factory.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    assert lines[5762] == "        if why := _unvouched_refusal(root, folder, path):", lines[5762]
    lines[5762] = "        if why := None:"
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --project /tmp/behaviour324.dBPq8Z --group dev pytest -q -p no:cacheprovider --rootdir /tmp/behaviour324.dBPq8Z -c /tmp/behaviour324.dBPq8Z/pyproject.toml /tmp/behaviour324.dBPq8Z/tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
Exit: 1
Output:
            _git(root, "add", "elsewhere.txt")
            _git(root, "commit", "-q", "-m", "main moves on")
            out = _stack(root, tree, capsys)
            assert (out["state"], out["round"]) == ("stacked", 1), out
            record = factory.land_gate_path(_folder(tree), 1)
            _forge(record, "GATE", factory.landed_build(tree))
            forged = record.read_bytes()
            code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
            assert code == 1, out
            assert "build/land-1.gate.md isn't a record the script wrote" in out["refusals"][0], out
    >       assert not marker.exists(), "the check never ran"
    E       AssertionError: the check never ran
    E       assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-4002/test_gate_land_refuses_a_landi0/ran').exists

    tests/test_land.py:2258: AssertionError
    =========================== short test summary info ============================
    FAILED ../../../../../../../tmp/behaviour324.dBPq8Z/tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
    1 failed in 5.41s

### Call 12

Command:
    rm -rf /tmp/behaviour324.dBPq8Z && git status --short
Exit: 0
Output:
     M tests/test_land.py
     M tests/test_windows.py
    ?? .sdlc/work/324-test-gaps-gate-popen/

