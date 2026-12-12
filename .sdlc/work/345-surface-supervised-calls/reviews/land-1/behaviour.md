VERDICT: PASS

The end-to-end path still does what the spec says after the rebase, and `tests/test_surface.py` passes all 36 tests.

I ran `retro.surface()` on this repo's history (11 changes in the window), once with this change's code and once with the code at the base commit `770474179798e07a00427a28a1d8fe8d6414388a`:

| Item | Base commit | This change |
|---|---|---|
| `sdlc.py:groups` | `unused`, on the retire list | `unmeasured` (`runs outside a change's sessions`), off the list |
| `sdlc.py:mark-spec` | `unused`, on the retire list | `unmeasured` (`no skill that records its calls ran`), off the list |
| `factory.py:write-spec` | `unused`, on the retire list | `unmeasured` (`no skill that records its calls ran`), off the list |
| `sdlc.py:lookup` | `unused`, on the retire list | `unused`, still on the list (D1, answered in `decisions.md`) |
| `sdlc:spec`, `sdlc-factory:spec`, `sdlc.py:findings`, `sdlc.py:next` | on the retire list | still on the list, as the spec says |

The command share goes from 0.67 to 0.73, which the spec expects. The retire answer now rests on 7 windows instead of 3, because windows that couldn't measure a command are passed over.

## Notes

- **`checks.md`:** the change folder has none, so there is nothing to predict.
- **Not run: `sdlc.py retro`, the spec's command for the person.** This repo's retro settings run the whole test suite and a host script. I called `retro.surface()` from a scratch script instead, so the command's JSON wrapper is not covered.
- **Base code:** the scratch script's `base` folder is a `git archive` of the base commit, extracted into my own temporary directory. Both runs read the worktree's history.
- **The suite:** I did not rerun it. The latest gate record I found in `build/` is `build/round-2.gate.md`, a PASS with `Scope: round`, from before this rebase. I saw no gate record there for the rebased build.

## Evidence

$ uv run --quiet --script <tmp>/tmp.7bQCSKdXxP/surf.py "$PWD" "$PWD"

$ uv run --quiet --script <tmp>/tmp.7bQCSKdXxP/surf.py <tmp>/tmp.7bQCSKdXxP/base "$PWD"

$ uv run --group dev pytest tests/test_surface.py -q
