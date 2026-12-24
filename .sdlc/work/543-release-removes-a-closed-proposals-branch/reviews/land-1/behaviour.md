VERDICT: PASS

On the rebased build, the release command does what the spec says. I ran `scripts/sdlc.py release` against a scratch bare remote and the tests' fake `gh`, with the pull request closed and `land` back at `local`.

- **Yes to the deletion:** `--check` reported `leftover` with the spec's `deletes` wording, listed `delete branch (--check)` and changed no ref. The run with that key tagged the release and removed `sdlc-release` from the remote, leaving no record or kept ref. The next proposal had no "in place of" clause and succeeded.
- **No yes:** the release was made and the branch stayed. `branch_left` gave the reason and the removal command, and the ref was kept at the branch's commit. The next question said "in place of `0e64a1b`, which an earlier release left there", and the proposal succeeded.
- **A teammate's commit on the branch:** the release was made and their commit stayed. `branch_left` listed only "Their fixup". The next proposal was refused with "never overwrites" and pushed nothing.
- **The nit (R15):** when `after_bump` staged a new `gen.txt` and `prepare` then failed, the file was removed and the checkout was clean. The rerun proposed once the cause was fixed.

## Notes

- **Check *The docs name the deletion*:** I did not run it. I expect it to exit 0 and leave the tree unchanged, because the diff shows each of its six phrases in `AGENTS.md`, `docs/REFERENCE.md` or the `scripts/closing.py` docstring once whitespace is squeezed.
- **Suite:** the gate record `build/land-1.gate.md` shows `./check.sh` passing, and I did not rerun it.
- **Driver:** `test_run.py` is a throwaway file in my scratch directory. It reuses the test fixtures and runs the release script as a subprocess. The first run below printed the output I read; the second is the same driver with output captured.
- **Commands that didn't run:** my first three reads of the change folder and diff exited 75 because the machine's slots stayed short. I read the files with the Read tool instead, and the diff command ran on retry.
- **Real GitHub:** the spec's manual step on a scratch GitHub repository is for a person, and I did not run it.

## Evidence

```
$ git diff 8fddd359b1f1d7b991dd9cb63238f221744c7a04...HEAD -- scripts skills AGENTS.md docs tests/test_skills.py tests/test_modules.py
$ S=<tmp>/tmp.60yl9aBpvY; WT="$PWD" PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev/null "$S/test_run.py"
```
