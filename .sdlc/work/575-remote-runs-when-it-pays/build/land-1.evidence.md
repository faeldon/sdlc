# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 38a2f037-6c58-469f-a37a-07cdff7ce44b
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md tests/test_machine.py
Exit: 0
Output:
    plugins/factory/README.md:483:<<<<<<< HEAD
    plugins/factory/README.md:486:=======
    plugins/factory/README.md:490:>>>>>>> 99888fc9 (A remote runs only when it pays)
    tests/test_machine.py:5052:<<<<<<< HEAD
    tests/test_machine.py:5125:=======
    tests/test_machine.py:5253:>>>>>>> 99888fc9 (A remote runs only when it pays)

### Call 2

Command:
    git show 99888fc9d8571f1c8f6e6709a4cc03b4fb4ce221 --stat | head -30
Exit: 0
Output:
        - A gate under 2 s never writes a local figure (`HISTORY_MIN_WALL`), so it stays remote as today. The spec notes this rather than changing it.
        - The builder's last check ran with the main checkout's factory, which doesn't write the new history fields yet. The overhead side can be seen live only after this lands. The `SDLC-REMOTE-CHECK: 320.0` line was seen in that run.

        Changed since its last review: docs/REFERENCE.md

        Refs #575
        Sdlc-Landed: by=person unreviewed=1

     .sdlc/SDLC.md                                      |    5 +-
     .sdlc/config.toml                                  |   12 +-
     .../build/land-accept.md                           |   19 +
     .../build/round-1.behaviour.evidence.md            |   88 +
     .../build/round-1.evidence.md                      | 2574 ++++++++++++++++++++
     .../build/round-1.files                            |   11 +
     .../build/round-1.gate.md                          |  116 +
     .../575-remote-runs-when-it-pays/build/round-1.md  |   63 +
     .sdlc/work/575-remote-runs-when-it-pays/checks.md  |   29 +
     .../work/575-remote-runs-when-it-pays/decision.md  |   26 +
     .sdlc/work/575-remote-runs-when-it-pays/entries.md |   11 +
     .../work/575-remote-runs-when-it-pays/findings.md  |   62 +

### Call 3

Command:
    sed -n 475,495p plugins/factory/README.md; sed -n 5045,5060p tests/test_machine.py; sed -n 5115,5135p tests/test_machine.py; sed -n 5245,5256p tests/test_machine.py
Exit: 0
Output:
    =======
    # ---------------------------------------------------------------- a remote runs when it pays (575)


    def _gate_rows(root: Path, step: str) -> list[dict]:
        return [r for r in _history(root) if r["step"] == step]


    @pytest.mark.parametrize("where", ["round", "land", "check"])
    def test_a_gate_row_records_its_seconds_and_scope(tmp_path, capfd, monkeypatch, where) -> None:
        """575 R5: the history row of a held gate or check block that ran its command carries the
        rows += [far("round_remote", float(n), ("normal", "land")[n % 2]) for n in range(1, 21)]
        rows += [far("land_remote", 5.0)] * 9 + [far("round_remote", 7.0, step="gate")] * 9
        rows += [{k: v for k, v in far("round_remote", 0).items() if k != "overhead"}] * 9
        rows += [far("round_remote", bad) for bad in ("x", -1.0, float("nan"), None)]
        assert factory.measured_overhead(rows, "round_remote") == 10.0
        assert factory.measured_overhead(rows, "land_remote") == 5.0
        assert factory.measured_overhead(rows, "bisect_remote") is None
        assert factory.measured_overhead([far("bisect_remote", 1.0)] * 4, "bisect_remote") is None
    >>>>>>> 99888fc9 (A remote runs only when it pays)

### Call 4

Command:
    grep -c -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md tests/test_machine.py; uv run --quiet --group dev pytest -q -n 2 tests/test_machine.py 2>&1 | tail -5
Exit: 0
Output:
    plugins/factory/README.md:0
    tests/test_machine.py:0
    ........................................................................ [ 65%]
    ........................................................................ [ 78%]
    ........................................................................ [ 91%]
    ..............................................                           [100%]
    550 passed in 36.82s

