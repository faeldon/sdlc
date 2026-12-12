- KEPT: code: C1: .sdlc/round-tests.py:618: a caller's local or loop variable passed to a helper is looked up in the helper's scope, so the folder reads as scratch and the listing test is dropped (R3)

## Notes

- **The defect is in the code.** `_arguments()` only follows a passed name when it is the caller's own parameter (line 618). Any other name is kept bare. `_scoped_calls()` then lays it over the helper's parameter at line 639, where the caller's locals don't exist.
- **Probe results.** I called `lists()` on `skills/ship/SKILL.md` with a helper `def _f(d): d.glob('*.md')`:

  | How the folder is passed | `lists()` |
  |---|---|
  | Written directly in the call | True |
  | Module-level `x`, passed as `_f(x)` | True |
  | Local `d` or `x` | False |
  | Loop variable over `iterdir()` | False |
  | `r = ROOT; _f(r)` | False |
  | Module-level `d`, the same name as the parameter | False |

- **The last row goes beyond the change.** The passed name equals the parameter's name, so the lookup stops on itself. A fix that only reads the calling function's `_assigned()` would miss it, so the rework should cover a module-level caller too.
- **No test in the repo does this today, as far as the reviewer found.** I did not check that myself. I kept the change anyway, because R3 says a folder is read through the names its scope assigns, and a test written this way would be dropped silently.
- **Only C1 was open.** The other items in the prompt came after `Settled:`, so I did not answer them again.
- **What I ran.** I ran one probe script from `$TMPDIR` with `uv run --group dev python`, then removed it. I did not run the gate or any test. `build/round-2.gate.md` records PASS with `Scope: round`.
