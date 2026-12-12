VERDICT: PASS

The end-to-end path does what the spec says on this repo's history (window since 2026-12-11, 9 changes).

| Item | Base branch | This change |
|---|---|---|
| `sdlc.py:groups` | `unused`, on the retire list | `unmeasured` (`runs outside a change's sessions`), off the list |
| `sdlc.py:mark-spec` | `unused`, on the retire list | `unmeasured` (`no skill that records its calls ran`), off the list |
| `factory.py:write-spec` | `unused`, on the retire list | `unmeasured` (`no skill that records its calls ran`), off the list |
| `sdlc.py:lookup` | `unused`, on the retire list | still `unused` and on the list |
| `sdlc:spec`, `sdlc-factory:spec`, `sdlc.py:findings`, `sdlc.py:next` | on the retire list | still on the list, as the spec says |

The command share went from 0.67 to 0.73, which the spec expects. The retire answer now rests on 7 windows instead of 3, because windows where a command couldn't be measured are passed over. The named test file, `tests/test_surface.py`, passed all 36 tests.

## Notes

- **`checks.md`:** the change folder has none, so there are no checks to predict.
- **`lookup` stays on the retire list:** the intent's Outcome names it among the items that should leave. The spec's Design allows it to stay where a by-hand `/sdlc:intent` ran and was recorded. The builder already put this to the person as D1 in `decisions.md`, still open, so I haven't raised it again.
- **Not run: `sdlc.py retro`, the spec's command for the person.** This repo's config sets `retro.test_times` to run the whole test suite, and `retro.evidence` runs a host script. I called the same `retro.surface()` function from a scratch script instead, once with the change's code and once with the base branch's code in the main checkout. That covers the surface data but not the command's JSON wrapper around it.
- **The full suite:** `build/round-1.gate.md` records a PASS with `Scope: round`. I did not rerun it.

## Evidence

$ uv run --quiet --script <tmp>/tmp.kD3Cl5bIlg/surf.py "$PWD" "$PWD"

$ uv run --quiet --script <tmp>/tmp.kD3Cl5bIlg/surf.py "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")" "$PWD"

$ uv run --group dev pytest tests/test_surface.py -q
