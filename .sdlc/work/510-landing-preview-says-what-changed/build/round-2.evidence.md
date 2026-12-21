# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8e3ff8d-e9c5-4492-aa0a-88dbcac94ac7
Task: rework

### Call 1

Command:
    grep -n "def entry(e)" -A3 plugins/factory/scripts/landing.py; grep -n "^def _entry" -A30 tests/test_land.py | head -40
Exit: 75
Output:
    510-landing-preview-says-what-changed: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    grep -n "def entry(e)" -A3 plugins/factory/scripts/landing.py; grep -n "^def _entry" -A30 tests/test_land.py | head -40
Exit: 0
Output:
    1360-        "committed, stacked in this order on main, gated once at the tip (a change alone on the "
    1361-        "base reusing its round gate where that passed on the tree that lands, running only "
    1362-        "what a round check left out; a red tip bisected, the change at fault left out with why "
    1363-        "and the rest landed; a conflict resolved by one landing agent and reviewed again), "
    1364-        "brought up to date as often as main moves while "
    1365-        "landing, up to 3 times (a move that touches only the register rebased as each "
    1366-        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
    1367-        "says? "
    1368-        "(yes / yes, with a change / leave one out / no)"
    1369-    )
    1370-    moving = factory.landing.land_question([_entry("001-a")], "main", 5)
    1371-    assert "as often as main moves while landing, up to 5 times" in moving, "the base's land.moves"
    1372-    check = {"name": "x", "command": "true"}
    1373-    cases = {"scope": ["ship-basic"], "cap_usd": 5}
    1374-    full = factory.landing.land_question(
    1375-        [
    1376-            _entry("001-a", checks=[check], cases=cases, recover=["a/: b"]),
    1377-            _entry(
    1378-                "002-b",
    1379-                cases=cases,

### Call 3

Command:
    cat >> tests/test_land.py <<'EOF'


    @needs_uv
    @pytest.mark.usefixtures("as_the_person")
    def test_land_check_names_a_line_gone_and_one_changed(tmp_path, capsys) -> None:
        """510 R4: a note removed between two questions is a `−` line under its part's head, and one
        reworded is one gone and one added, each counted on the change's line."""
        root = _repo(tmp_path)
        tree = _signalled(root, "gone")
        _note(tree, "the copy reads flat", "a test may flake")
        record, _ = _shown_files(root)
        code, out = _asked(capsys, root)
        assert code == 0 and out["changed"] is None, out
        asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
        decision = _folder(tree) / "decision.md"
        said = decision.read_text(encoding="utf-8")
        decision.write_text(said.replace("- SHOWN: a test may flake\n", ""), encoding="utf-8")
        code, out = _asked(capsys, root)
        assert out["changed"] == "\n".join([
            factory.landing.SHOWN_CHANGED,
            f"- {tree.name} (shown {asked}): 0 added, 1 gone",
            "  − Shown at landing: a test may flake",
        ]), out["changed"]  # fmt: skip
        asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
        said = decision.read_text(encoding="utf-8")
        decision.write_text(said.replace("reads flat", "reads well"), encoding="utf-8")
        code, out = _asked(capsys, root)
        assert out["changed"] == "\n".join([
            factory.landing.SHOWN_CHANGED,
            f"- {tree.name} (shown {asked}): 1 added, 1 gone",
            "  + Shown at landing: the copy reads well",
            "  − Shown at landing: the copy reads flat",
        ]), out["changed"]  # fmt: skip


    @pytest.mark.portable
    def test_two_copies_of_an_item_count_as_two() -> None:
        """510 R4: multiples count: an item shown twice and now once is one gone, never unchanged;
        shown once and now three times, two added, each under its head."""
        block = ["001-a", "  Impact: major (its approver's)", "  How to recover:"]
        twice = [*block, "  - revert it", "  - revert it"]
        record = {"asked": "T0", "batch": ["001-a"],
                  "changes": {"001-a": {"asked": "T0", "lines": twice}}}  # fmt: skip
        once = "\n".join([*block, "  - revert it"])
        assert factory.landing.shown_changes(["001-a"], [once], record).splitlines()[1:] == [
            "- 001-a (shown T0): 0 added, 1 gone",
            "  − How to recover: revert it",
        ]
        thrice = "\n".join([*block, "  - revert it", "  - revert it", "  - revert it"])
        record["changes"]["001-a"]["lines"] = once.splitlines()
        assert factory.landing.shown_changes(["001-a"], [thrice], record).splitlines()[1:] == [
            "- 001-a (shown T0): 2 added, 0 gone",
            "  + How to recover: revert it",
            "  + How to recover: revert it",
        ]


    @pytest.mark.portable
    def test_every_single_line_land_blocks_writes_is_an_item_of_its_own() -> None:
        """510 R4: `SINGLE_LINE_RE` names every line `land_blocks()` writes with no head above it, so
        each is its own item after a list, never the last item's continuation."""
        entry = _entry(
            "001-a",
            intent={"title": "a title"},
            impact="major",
            person=["upload the build"],
            cases={"scope": ["one"], "cap_usd": 5, "failed": [{"case": "one", "graders": []}]},
            probe="refused: the probe said no",
            deploy="make deploy",
            cleanup="make clean",
        )
        lines = factory.landing.land_blocks([entry])[0].splitlines()
        singles = [ln for ln in lines if ln.startswith("  ") and not ln.startswith("  - ")
                   and not ln.endswith(":")]  # fmt: skip
        assert [s.split(":")[0].split(" (")[0].strip() for s in singles] == [
            "Impact", "Skills' cases", "Host's probe", "Deploy after its close",
            "Cleanup after its close",
        ], singles  # fmt: skip
        items = factory.landing.block_items(lines)
        for single in singles:
            assert (None, single.strip()) in items, (single, items)
        assert ("Person's steps", "upload the build") in items, items
        assert ("Skills' cases", "failed: one") in items, items
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "broken_shown or gone_and_one_changed or two_copies or every_single_line" 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -12
Exit: 0
Output:
    E       AttributeError: 'list' object has no attribute 'get'
    FAILED tests/test_land.py::test_a_broken_shown_record_is_a_warning_never_a_refusal
    1 failed, 3 passed, 304 deselected in 27.44s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_land.py -k "broken_shown or gone_and_one_changed or two_copies or every_single_line"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 304 deselected in 33.73s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py -k "broken_shown" 2>&1 | grep -E "^E |^>|passed|failed" | head -4
Exit: 75
Output:
    510-landing-preview-says-what-changed: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py -k "broken_shown" 2>&1 | grep -E "^E |^>|passed|failed" | head -4
Exit: 0
Output:
    >           assert found is None and said and factory.landing.LAND_SHOWN in said, (wrong, found)
    E           AssertionError: ('{"asked": "2026-12-20T10:00:00Z", "batch": ["001-broken"], "changes": {"001-broken": {"asked": "2026-12-20T10:00:00Z...asked': '2026-12-20T10:00:00Z', 'batch': ['001-broken'], 'changes': {'001-broken': {'asked'
    E           assert ({'asked': '2026-12-20T10:00:00Z', 'batch': ['001-broken'], 'changes': {'001-broken': {'asked': '2026-12-20T10:00:00Z'}}} is None)
    1 failed, 307 deselected in 2.13s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py -k "gone_and_one_changed" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: What changed since each change's last landing question (its full terms below):
    E         - 001-gone (shown 2026-12-21T13:57:40Z): unchanged
    E       assert 'What changed...Z): unchanged' == 'What changed...est may flake'
    E

### Call 8

Command:
    uv run --group dev pytest -q tests/test_land.py -k "two_copies" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert ['- 001-a (sh...): unchanged'] == ['- 001-a (sh...r: revert it']
    E
    E         At index 0 diff: '- 001-a (shown T0): unchanged' != '- 001-a (shown T0): 0 added, 1 gone'
    E         Right contains one more item: '  − How to recover: revert it'

### Call 9

Command:
    uv run --group dev pytest -q tests/test_land.py -k "every_single_line" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
                cases={"scope": ["one"], "cap_usd": 5, "failed": [{"case": "one", "graders": []}]},
    E           AssertionError: ("  Host's probe: refused: the probe said no", [(None, '001-a — a title'), (None, "Impact: major (its approver's)"), (...' cases", "failed: one Host's probe: refused: the probe said no"), (None, 'Deploy after its
    E           assert (None, "Host's probe: refused: the probe said no") in [(None, '001-a — a title'), (None, "Impact: major (its approver's)"), ("Person's steps", 'upload the build'), (None, "...s' cases", "failed: one Host's probe: refused:
    1 failed, 307 deselected in 0.26s

### Call 10

Command:
    sed -n 336,348p AGENTS.md; grep -n "are the three writes made with no WAIT" -A8 AGENTS.md
Exit: 0
Output:
    takes `evals/` first, `has_cases()`, 313). No command name holds `eval`, which the harness refuses
    from a worktree session. Every run is a paid model call (by the host's contract, for a host's), so
    `run-cases`, the only caller of a host's `run`, is never in `ALLOW_RULES`, a skill's
    `allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    `land-check` runs the same way (365), the only host commands a read-only reading
    (`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325; REFERENCE.md,
    *Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
    `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
    breaks one fails the gate, not a paid run.
    296:`review_rounds_of()`), are the three writes made with no WAIT outside the eight above, since each is
    297-state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    298-keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes.
    299-`status` reads only the update cache (`update_nudge()`),
    300-and reaches the tracker for CI at most once in `CI_EVERY` per tip; a copy read in place
    301-(`in_place()`, its root has `.git`) is never checked or told. `update` writes and reaches the
    302-network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script
    303-lists behind its WAIT, and setup stops on `update --installed`'s `restart_first`.
    304-REFERENCE.md, *After an update*.

### Call 11

Command:
    grep -rn "three writes\|the only host commands a read-only" tests/ | head
Exit: 0
Output:
    tests/test_modules.py:2705:    assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land.py -k "without_asking or terms_are_the_same or broken_shown or asking_records or keeps_each_change or line_gained or joined_and or leads_with or carries_its_parts_head or refused_to_an_agent or gone_and_one_changed or two_copies or every_single_line"
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 295 deselected in 14.10s

### Call 13

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 55%]
    ........................................................................ [ 64%]
    ........................................................................ [ 74%]
    ........................................................................ [ 83%]
    ........................................................................ [ 92%]
    ........................................................                 [100%]
    776 passed in 33.70s

### Call 14

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 15

Command:
    grep -q "sdlc-factory-land-shown" plugins/factory/README.md && grep -q "land-check\`'s \`preview\`" AGENTS.md && ! grep -q "land-check\`'s \`shown\`), and as text" AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

