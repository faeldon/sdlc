VERDICT: PASS

The round fixes the red landing gate. `land-2.gate.md` failed with `TypeError: _Run.once() takes 3 positional arguments but 4 were given`. `_Run.once(key, call)` now takes two arguments, and `_Run.filed()` calls it that way. `filed()` also checks the fresh view for the kind label before it writes, so a stopped adoption is recorded as done without a second edit. That follows the `once()` docstring ("a step that could find it landed has looked in the fresh read already"). The round's only code change is in `scripts/register_github.py`, and no doc names that behaviour.

## Notes
- Docs touched or named: the `once()` docstring and the comment in `filed()` (both accurate), and `plan.md`'s two-line "Patch round 2" note. I found no stale doc lines.
- Done well: the round makes the smallest fix, keeps the existing label check in 587's form, and leaves a comment pointing to 587.
- Read: the diff against `b8fc22c`, `build/land-2.gate.md`, `build/patch-2.md` and `once()`. I did not run the gate.
