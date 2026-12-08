VERDICT: PASS

Both things the Approach describes work, and there are no changes to make.

- **`gate --land` and a hand-written record:** the new test passes on the build as it stands. In a scratch copy with the pre-run refusal turned off (`factory.py:5763`), it failed because the check ran.
- **Windows scans and `Popen`:** `tests/test_windows.py` passes, so the existing `Popen` calls keep both rules. In the scratch copy, a `Popen` with `text=True`, `shell=True` and no encoding, planted in `landing.py`, failed both the encoding scan and the `shell=` scan.

## Notes

- There is no `checks.md` in the change folder, so there is no acceptance check to predict.
- The whole suite's result, `portable` tests included, is the gate record `build/round-1.gate.md` (PASS, `./check.sh`, exit 0). I did not run the suite again.
- The new test drives `factory.cmd_gate(..., land=True)` in process, not the `factory.py gate 001 --land` command line.
- The intent points at "around line 5810", but that line is the second refusal, made after the run. The refusal that meets the Outcome ("runs no check") is at line 5763.
- The second refusal covers a record rewritten while the gate waits or runs. With it turned off, the new test still passed. The Outcome doesn't ask for it to be pinned, so this is not a CHANGE.
- The scratch copy was under `/tmp` and I removed it afterwards. `git status` in the worktree shows only the build's two test files and the change folder.

## Evidence

$ uv run --group dev pytest -q tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_land.py::test_an_unvouched_pass_is_not_passed tests/test_windows.py
$ rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees ./ /tmp/behaviour324.dBPq8Z/ && python3 -I - <<'EOF'
from pathlib import Path
p = Path("/tmp/behaviour324.dBPq8Z/plugins/factory/scripts/factory.py")
lines = p.read_text(encoding="utf-8").split("\n")
assert "_unvouched_refusal(root, folder, path)" in lines[5809]
lines[5809] = lines[5809].replace("_unvouched_refusal(root, folder, path)", "None")
p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
q = Path("/tmp/behaviour324.dBPq8Z/plugins/factory/scripts/landing.py")
q.write_text(q.read_text(encoding="utf-8") + '\n\ndef _planted():\n    subprocess.Popen("x", text=True, shell=True)\n', encoding="utf-8", newline="\n")
EOF
$ uv run --project /tmp/behaviour324.dBPq8Z --group dev pytest -q -p no:cacheprovider --rootdir /tmp/behaviour324.dBPq8Z -c /tmp/behaviour324.dBPq8Z/pyproject.toml /tmp/behaviour324.dBPq8Z/tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write /tmp/behaviour324.dBPq8Z/tests/test_windows.py::test_every_text_subprocess_names_its_encoding /tmp/behaviour324.dBPq8Z/tests/test_windows.py::test_no_shell_true_anywhere
$ cp plugins/factory/scripts/factory.py /tmp/behaviour324.dBPq8Z/plugins/factory/scripts/factory.py && python3 -I - <<'EOF'
from pathlib import Path
p = Path("/tmp/behaviour324.dBPq8Z/plugins/factory/scripts/factory.py")
lines = p.read_text(encoding="utf-8").split("\n")
assert lines[5762] == "        if why := _unvouched_refusal(root, folder, path):", lines[5762]
lines[5762] = "        if why := None:"
p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
EOF
$ uv run --project /tmp/behaviour324.dBPq8Z --group dev pytest -q -p no:cacheprovider --rootdir /tmp/behaviour324.dBPq8Z -c /tmp/behaviour324.dBPq8Z/pyproject.toml /tmp/behaviour324.dBPq8Z/tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
