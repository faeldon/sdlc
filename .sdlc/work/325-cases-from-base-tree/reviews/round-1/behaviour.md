VERDICT: PASS

The end-to-end path does what the spec says. I ran it in a scratch host (a path with a space in it) with the documented `./cases scope {base} {checkout}` form. Change 001 edited the module the runner imports, so that its own copy would report an empty scope and a pass.

- **Scope:** `cases 001` and `preflight 001` returned the base branch's scope (`reopen-drafts`, cap 2), not the change's empty one.
- **Run:** `run-cases 001` exited 1 with the base runner's `failed: reopen-drafts` note, not the change's pass.
- **Base tree:** each logged call ran from its own `sdlc-cases-*/tree` under the temp dir, and could still diff the change through `{checkout}`. No `sdlc-cases-*` folder was left, no worktree was added, and `git status` showed nothing.
- **No `{checkout}`:** a `scope` without it read as unread with the spec's reason. A `run` without it was skipped with the spec's reason, and no new report folder was made.
- **Timeout:** a scope that started a child process returned `timed out after 60s` after 1m0.6s, and neither `sleep` was still running.
- **Run's reason:** a run that exited 3 with no note had its last line quoted in the skip reason.

## Notes

- `checks.md`: the change folder has none, so there is nothing to predict.
- Suite: I did not run it again. The record is `build/round-1.gate.md`, which passed with `Scope: round`.
- Windows: I couldn't run the `taskkill` branch on this machine.
- The spec's paid run against a real `claude plugin eval` runner is left to the person, as its Verification says. My runner was a free fake.
- Minor wording, not counted as a failure: `docs/REFERENCE.md` now says `cases.scope` and `cases.run` run "from a checkout of the base branch" in the same sentence that says the listed commands run "from the repo root".
- The scratch host came from `setup.sh`, a script I wrote in my own temp directory. The commands below ran against it in this order.

## Evidence

$ S=<tmp>/tmp.RJ3ZtEziTQ; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script <path-to-clone>/scripts/sdlc.py cases 001

$ S=<tmp>/tmp.RJ3ZtEziTQ; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script <path-to-clone>/scripts/sdlc.py run-cases 001

$ S=<tmp>/tmp.RJ3ZtEziTQ; cd "$S/host dir/.claude/worktrees/001-reopen-drafts" && LOG=$S/calls.log uv run --quiet --script <path-to-clone>/scripts/sdlc.py preflight 001 > $S/preflight.json; echo "exit $?"; python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("cases"), d.get("branches"))' $S/preflight.json; cat $S/calls.log; ls -d "${TMPDIR}"sdlc-cases-* 2>&1; git -C "$S/host dir" worktree list; git -C "$S/host dir" status --porcelain; git status --porcelain

$ S=<tmp>/tmp.RJ3ZtEziTQ
sh $S/variants.sh "$PWD/scripts/sdlc.py" $S './cases scope {base}' './cases run {base} {out}' run; ls "$S/host dir/.sdlc/reports"

$ S=<tmp>/tmp.RJ3ZtEziTQ
sh $S/variants.sh "$PWD/scripts/sdlc.py" $S 'sleep 317 & sleep 318; echo {checkout}' './cases run {base} {checkout} {out}'; echo "leftover processes:"; pgrep -fl 'sleep 31[78]'; echo "pgrep exit $?"

$ S=<tmp>/tmp.RJ3ZtEziTQ
sh $S/variants.sh "$PWD/scripts/sdlc.py" $S './cases scope {base} {checkout}' './cases run {base} {out}' run; ls "$S/host dir/.sdlc/reports"

$ S=<tmp>/tmp.RJ3ZtEziTQ
sh $S/variants.sh "$PWD/scripts/sdlc.py" $S './cases scope {base} {checkout}' 'echo all good {checkout}; exit 3' run; ls -d "${TMPDIR}"sdlc-cases-* 2>/dev/null; git -C "$S/host dir" status --porcelain
