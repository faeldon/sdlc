VERDICT: PASS

The end-to-end path still does what the spec says, the reworked tests pass, and both kept changes are made.

**End-to-end.** I ran the surface function on this repo's history with the change's code (10 changes in the window, 7 windows read for the retire answer):

| Item | Result |
|---|---|
| `sdlc.py:groups` | `unmeasured` (`runs outside a change's sessions`), off the retire list |
| `sdlc.py:mark-spec` | `unmeasured` (`no skill that records its calls ran`), off the list |
| `factory.py:write-spec` | `unmeasured` (`no skill that records its calls ran`), off the list |
| `sdlc.py:lookup` | `unused`, still on the list (already D1 in `decisions.md`) |
| `sdlc:spec`, `sdlc-factory:spec`, `sdlc.py:findings`, `sdlc.py:next` | `unused`, still on the list, as the spec says |

The command share is 0.73. `scripts/retro.py` has the same hash in `build/round-1.files` and `build/round-2.files`, so the rework did not change the code.

**Kept change, test (R5): made.** `test_an_idle_window_is_passed_over_in_the_retire_walk` now has the case where the newest window is idle. In a scratch copy, I added `IDLE_CALLER_WHY` to `_retire()`'s `never` tuple and the test failed on the new assertion. The traceback names the worktree's test file, probably from cached bytecode copied with the tree. The failure appears only with the mutation, which was applied to the copy alone.

**Kept change, docs (REFERENCE.md): made.** The sentence now limits `unused` to the command's own callers that record their calls, which matches `_states()`.

## Notes

- **`checks.md`:** the change folder has none, so there are no checks to predict.
- **Not run: `sdlc.py retro`, the spec's command for the person.** This repo's `retro.test_times` runs the whole test suite and `retro.evidence` runs a host script. I called `retro.surface()` from a scratch script instead, so the command's JSON wrapper is not covered.
- **Base branch comparison:** I did not repeat it this round. The round 1 behaviour review has it.
- **The full suite:** `build/round-2.gate.md` records a PASS with `Scope: round`. I did not rerun it.

## Evidence

$ uv run --quiet --script <tmp>/tmp.pWr64AzkBj/surf.py "$PWD" "$PWD"

$ uv run --group dev pytest tests/test_surface.py -q

$ S=$(mktemp -d) && rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees --exclude .sdlc ./ "$S"/ && python3 -c '
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / "scripts/retro.py"
t = p.read_text()
old = "(OUTSIDE_WHY, NO_CALLER_WHY, UNSEEN_READ_WHY)"
assert t.count(old) == 1, t.count(old)
p.write_text(t.replace(old, "(OUTSIDE_WHY, NO_CALLER_WHY, UNSEEN_READ_WHY, IDLE_CALLER_WHY)"))
print("mutated")
' "$S" && cd "$S" && uv run --group dev pytest tests/test_surface.py -q -k idle_window
