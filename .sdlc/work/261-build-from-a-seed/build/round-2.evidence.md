# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4fb9a9ec-4bbc-4c44-96fa-ec99e34e0f9a
Task: rework

### Call 1

Command:
    sed -n 95p docs/FEATURES.md; grep -n "def _refusal_case\|def _opened\|^def test_open_seed_refuses_a_draft" tests/test_factory_seed.py
Exit: 0
Output:
    - **`/sdlc-factory:build`**: adds a change to the supervisor: the builder plans and builds it, reviewers check it in rounds, and an approver decides. Specified: `plugins/factory/skills/build/SKILL.md`. Depends on: `plan.md`, `decisions.md`,
    130:def _refusal_case(root: Path, case: str) -> tuple[Path, str]:
    514:def _opened(tmp_path: Path, capsys, monkeypatch, tier: int = 1, seed: str = IDEA) -> tuple:
    559:def test_open_seed_refuses_a_draft_changed_since_shown(tmp_path, capsys, monkeypatch) -> None:

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    anchor = "@needs_uv\ndef test_seeded_spec_differs_from_the_shown_draft"
    assert t.count(anchor) == 1
    new = '''@needs_uv
    def test_open_seed_refuses_a_seed_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
        """Design, edge cases: another change takes the seed between `start` and the yes, so
        `open-seed` reads `next_up` again and refuses, running no `new` and keeping the folder."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
        _refusal_case(root, "taken")
        ran = []
        real_sdlc = factory._sdlc

        def sdlc_spy(args, cwd):
            ran.append(args[0])
            return real_sdlc(args, cwd)

        monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and "no longer an open seed" in out["refusals"][0], out
        assert "new" not in ran and ran == ["status"], ran
        assert not (folder / "opened").exists() and (folder / "intent.md").is_file()


    '''
    p.write_text(t.replace(anchor, new + anchor))
    f = Path("docs/FEATURES.md")
    t = f.read_text()
    old = "adds a change to the supervisor: the builder plans and builds it,"
    assert old in t
    f.write_text(t.replace(old, "adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it,"))
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k taken_since
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 30 deselected in 12.65s

### Call 3

Command:
    cp plugins/factory/scripts/factory.py /tmp/factory-261.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = "            if why or not any(i.get(\"id\") == seed for i in items):"
    assert old in t
    p.write_text(t.replace(old, "            if False:"))
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k taken_since 2>&1 | tail -1; cp /tmp/factory-261.bak plugins/factory/scripts/factory.py && grep -c 'if why or not any(i.get("id") == seed for i in items):' plugins/factory/scripts/factory.py
Exit: 0
Output:
    1 failed, 30 deselected in 3.23s
    1

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_seed.py tests/test_feature_map.py tests/test_suite_shape.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...........................................                              [100%]
    43 passed in 10.12s

### Call 5

Command:
    uv run --group dev ruff check tests/test_factory_seed.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 6

Command:
    uv run --group dev ruff format --check tests/test_factory_seed.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

## Run 2

Session: 4fb9a9ec-4bbc-4c44-96fa-ec99e34e0f9a
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k taken_since
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 30 deselected in 0.95s

