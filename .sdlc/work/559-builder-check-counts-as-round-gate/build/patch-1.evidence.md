# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fe803416-7c07-42bf-9cd9-ae9df4f50995
Task: patch

### Call 1

Command:
    ls .sdlc/work/559-builder-check-counts-as-round-gate/build/; cat .sdlc/work/559-builder-check-counts-as-round-gate/build/patch-1*.md 2>/dev/null | head -40; grep -n '"timed_out": None' tests/*.py | head; grep -rn '"reused": None, "timed_out"\|"untracked": 0, "reused"' tests/ | head
Exit: 0
Output:
    land-3.gate.md
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    DIRECTION: R1
    BASE-TREE: aed12270a2540443cd3407c7df7df3971c3e8e40
    tests/test_land.py:2855:         "worktree": None, "changed": None, "untracked": 0, "reused": None, "timed_out": None,
    tests/test_land.py:2855:         "worktree": None, "changed": None, "untracked": 0, "reused": None, "timed_out": None,

### Call 2

Command:
    sed -n 2835,2862p tests/test_land.py; grep -n "Exit: \|Verdict\|test_\|attempt" .sdlc/work/559-builder-check-counts-as-round-gate/build/land-3.gate.md | head -30; tail -40 .sdlc/work/559-builder-check-counts-as-round-gate/build/land-3.gate.md
Exit: 0
Output:
                build = factory.accept_build(tree, folder)
                code, out = _run(capsys, factory.cmd_accept, tree, "001")
                assert (code, out["verdict"]) == (0, "PASS") and out["to"].endswith("build/land-accept.md")
                assert out["passed"] is True, "accept's own JSON passes through"
                record = folder / "build" / "land-accept.md"
                assert record.read_text(encoding="utf-8").startswith("ACCEPT: PASS\n")
        >       assert factory.read_gate_file(record)["attempts"] == [
                    {"verdict": "PASS", "build": build, "exit": None, "command": None, "scope": "full",
                     "worktree": None, "changed": None, "untracked": 0, "reused": None, "timed_out": None,
                     "tail": []}
                ]  # fmt: skip
        E       AssertionError: assert [{'verdict': ...': None, ...}] == [{'verdict': ...': None, ...}]
        E
        E         At index 0 diff: {'verdict': 'PASS', 'build': '4682424d35651262', 'exit': None, 'command': None, 'scope': 'full', 'worktree': None, 'changed': None, 'untracked': 0, 'reused': None, 'timed_out': None, 'source': None, 'tail': []
        E         Use -v to get more diff

        tests/test_land.py:2853: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict
        1 failed, 9420 passed, 89 skipped in 394.93s (0:06:34)

### Call 3

Command:
    grep -rnE '"tail": ?\[|"timed_out":|"waited": ?(None|[0-9])|"scope": ?"(full|round)"' tests/ | grep -v "^tests/test_land.py:2855\|^tests/test_land.py:2856"; echo ===; grep -rnE "read_gate_file\(|read_gate_attempts\(|gate_attempts\(|run_state\.read_gate\(" tests/ | grep -E "== *\[|== *\{|\)\[0\] *==|\) *==" | head -40
Exit: 0
Output:
    tests/test_land.py:7877:    gates = [{"change": "002-bb", "verdict": "PASS", "exit": "0", "scope": "full"}]
    tests/test_land.py:7883:    gates.append({"change": "001-aa", "verdict": "PASS", "exit": "reused", "scope": "full"})
    tests/test_land.py:7884:    gates.append({"change": "002-bb", "verdict": "FAIL", "exit": "1", "scope": "full"})
    tests/test_board.py:4447:    wait = {"place": 2, "kind": "gate", "weight": 3, "waited": 30, "cause": "slots"}
    tests/test_board.py:6064:           "dependents": 1, "waited": 125, "cause": "memory"}]  # fmt: skip
    tests/test_board.py:6327:         "waited": 7500, "waited_from": "held"},
    tests/test_board.py:6329:         "waited": None, "waited_from": None},
    tests/test_board.py:6653:         "waited": 3 * 86400 + 7200, "waited_from": "created"},
    tests/test_board.py:6655:         "waited": 125, "waited_from": "opened"},
    tests/test_board.py:6671:         "next": "waits on 005", "waited": 7500, "waited_from": "held"},
    tests/test_board.py:6673:         "next": "waits on 005", "waited": 125, "waited_from": "held"},
    tests/test_board.py:6675:         "waited": None, "waited_from": None},
    tests/test_board.py:7174:        {"place": 1, "kind": "gate", "weight": 3, "waited": 125, "cause": "memory"},
    tests/test_board.py:7175:        {"place": 2, "kind": "agent", "weight": 1, "waited": 30, "cause": "odd"},
    ===
    tests/test_factory_gate.py:93:    assert [a["verdict"] for a in factory.run_state.read_gate(folder, 1)["attempts"]] == [
    tests/test_factory_gate.py:279:        assert [a["scope"] for a in factory.read_gate_file(path)["attempts"]] == [scope]
    tests/test_factory_gate.py:280:        assert [a["scope"] for a in sdlc.run_records.gate_attempts(path)] == [scope]
    tests/test_land.py:2853:    assert factory.read_gate_file(record)["attempts"] == [
    tests/test_land.py:3173:    assert len(factory.read_gate_file(record)["attempts"]) == 2

### Call 4

Command:
    grep -rnE '"kind": ?"(round|land)", ?"seconds"|pipeline_counts\(' tests/ | head; sed -n 2610,2617p tests/test_archive.py
Exit: 0
Output:
    tests/test_retro.py:6146:    never 0, and `pipeline_counts()` says the change wasn't scoped."""
    tests/test_retro.py:6156:    counts = sdlc.run_records.pipeline_counts(
    tests/test_land.py:3152:    accept stops (`pipeline_counts()`'s `accepts`) count only the landing's: one precheck attempt
    tests/test_land.py:3169:    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 0
    tests/test_land.py:3174:    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 1
    tests/test_land.py:3210:    assert sdlc.run_records.pipeline_counts(show, listing)["accepts"] == 1
    TRAINS = (
        '{"began": "2026-10-01T11:51:00Z"}\n'
        '{"began": "2026-10-01T11:51:00Z", "ended": "2026-10-01T11:55:00Z"}\n'
        '{"began": "2026-10-01T09:00:00Z", "ended": "2026-10-01T09:30:00Z"}\n'
    )
    ASKED = {"ts": datetime(2026, 10, 1, 11, 52, tzinfo=UTC), "kind": "answer", "reply": "approve",
             "waited": 120.0}  # fmt: skip

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_modules.py::test_both_gate_readers_read_the_command_and_tail_alike
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed in 19.51s

### Call 6

Command:
    sed -n 6150,6170p tests/test_retro.py
Exit: 0
Output:
            "runs/ejections.jsonl": _ejected("gate"),
        })  # fmt: skip
        out = _pipeline(root)
        assert out["round_check"] == {"changes": 0, "missed": 0, "ejections": 0, "rate": None, "n": 0}
        assert out["gates"]["window"]["round_check"]["seconds"]["n"] == 0
        counts = sdlc.run_records.pipeline_counts(
            lambda rel: {"decision.md": READY, "runs/ejections.jsonl": _ejected("gate", "review")}.get(
                rel
            ),
            lambda rel: "",
        )
        assert (counts["scoped"], counts["gate_ejections"]) == (False, 1)
        assert "- Round-check misses: 0 of 0 changes (rate —)." in _part(_report(root), "Quality")


    def test_pipeline_depth_share(tmp_path: Path) -> None:
        """175 R7: the share of factory runs whose last step record says `DEPTH: full`; a run from
        before the line is missing, never light."""
        root = _repo(tmp_path)
        step = "STEP: approve\nROUND: 1\nLIMIT: 3\nREVIEWERS: code\nSINCE: 2026-10-01T10:00:00Z\n"

