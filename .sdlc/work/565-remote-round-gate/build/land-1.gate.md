GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: e4da079e3a3ef864
Exit: 1
Python: <home>/.local/share/mise/installs/python/latest/bin/python
Seconds: 0.5
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

    E501 Line too long (115 > 100)
       --> tests/test_round_gate.py:192:101
        |
    190 | )
    191 | def test_check_refuses_an_unknown_argument(tmp_path: Path, args: list[str]) -> None:
    192 |     """`./check.sh` knows `--round`, `--rest`, `--failed` (564 R13) and `--round --remote` (565 R1) alone: anything
        |                                                                                                     ^^^^^^^^^^^^^^^
    193 |     else is refused with the usage line before a step runs, so a mistyped flag never passes for a
    194 |     gate."""
        |
    
    Found 1 error.
