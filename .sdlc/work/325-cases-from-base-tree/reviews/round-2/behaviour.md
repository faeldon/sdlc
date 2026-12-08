VERDICT: PASS

The end-to-end path does what the spec says, and all five changes kept from round 1 were made.

I ran it in a scratch host at a path with a space in it, using the documented `./cases scope {base} {checkout}` form. The change edited the module the runner imports so that its own copy would report an empty scope and a pass. It also had an uncommitted, untracked new skill.

- **Scope:** `cases 001` and `preflight 001` returned the base branch's scope (`reopen-drafts`, cap 2). The runner saw the untracked skill using the two git commands REFERENCE now gives.
- **Run:** `run-cases 001` exited 1 with the base runner's note, not the change's pass.
- **Base tree:** each call ran from its own `sdlc-cases-*/tree`. None was left behind, no worktree was added, and the file staged in the main checkout stayed staged.
- **Ctrl-C:** a SIGINT during a sleeping scope ended `cases` with exit 130 in about 0.2 s. No `sleep` and no base tree was left.

The kept changes:

- **Windows pipes:** `_kill_group()` returns without closing the pipes on Windows. The fake-process test asserts that `close()` is never called.
- **Interrupts:** an `except BaseException` branch now kills the group and re-raises.
- **`READ_ONLY` comment:** it now says the scope runs from the base branch's tip.
- **R5 tests:** both stage a file first. With `GIT_INDEX_FILE` removed from a scratch copy of the script, all 7 selected tests fail.
- **REFERENCE:** the wording now includes the untracked files.

## Notes

- `checks.md`: the change folder has none, so there is nothing to predict.
- Suite: I did not run it again. The record is `build/round-2.gate.md`, which passed with `Scope: round`. I ran only `tests/test_host_cases.py`, and all 68 tests passed.
- My scratch runner joined its note with `, ` where REFERENCE says `; `, so `run-cases` listed no failed case and marked the run inconclusive. That was my fixture's mistake, and it was still not read as a pass.
- Windows: I couldn't run the real `taskkill` branch on this machine; only the faked test covers it.
- The 60 s timeout: I did not repeat the full-length run from round 1. The POSIX group-kill test in the file above covers the reworked function.
- The paid run against a real `claude plugin eval` runner is left to the person, as the spec's Verification says.
- The scratch host and `int.py` came from scripts I wrote in my own temp directory.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/325-cases-from-base-tree && uv run --group dev pytest tests/test_host_cases.py -q -p no:cacheprovider

$ S=<tmp>/tmp.EMglOCsAfV; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" cases 001

$ S=<tmp>/tmp.EMglOCsAfV; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" run-cases 001

$ S=<tmp>/tmp.EMglOCsAfV; P="$PWD/scripts/sdlc.py"; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script "$P" preflight 001 > $S/preflight.json; echo "exit $?"; python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("cases"), d.get("branches"))' $S/preflight.json; cat $S/calls.log; ls -d "${TMPDIR}"sdlc-cases-* 2>&1; git -C "$S/host dir" worktree list; git -C "$S/host dir" status --porcelain; git status --porcelain

$ S=<tmp>/tmp.EMglOCsAfV; python3 -I "$S/int.py" "$PWD/scripts/sdlc.py" "$S"

$ S=<tmp>/tmp.EMglOCsAfV; mkdir -p "$S/mut/tests" && cp -R scripts templates defaults guide .claude-plugin "$S/mut/" && cp tests/test_host_cases.py "$S/mut/tests/" && python3 -I -c 'import sys; p=sys.argv[1]; s=open(p).read(); a="\"GIT_INDEX_FILE\": str(tmp / \"index\"), "; assert a in s; open(p,"w").write(s.replace(a,""))' "$S/mut/scripts/sdlc.py" && .venv/bin/python -m pytest "$S/mut/tests/test_host_cases.py" -q -p no:cacheprovider --rootdir="$S/mut" -k "base_tree_is_removed_after or host_run_removes"
