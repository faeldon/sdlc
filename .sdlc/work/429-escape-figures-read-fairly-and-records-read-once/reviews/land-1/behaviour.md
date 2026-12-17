VERDICT: PASS

I ran the named tests unpiped, and they passed. A hook refused the `retro --json` run, so I could not check the live report figures. The tests and the checks I read cover the same behaviour.

## Notes

- **Tests:** `tests/test_bugs.py` and `tests/test_factory_eval.py` gave 125 passed. `test_factory_eval.py` pins the unchanged `on_paths` copy (R9). The gate's own record is `build/land-1.gate.md`, and I did not rerun the gate.
- **`retro --json` was refused.** A hook stopped it: "`sdlc.py retro` is a step of /sdlc:retro, a skill only the person starts. Ask the person to start /sdlc:retro themselves; never run a skill's steps by hand." So I could not check `bugs.rate` (`by_close`, `by_version`, `not_yet`) against live history. The tests above cover R1–R8 on fixtures. This is a `/sdlc:retro` step for the person to run.
- **checks.md, read and not run:**
  - *Escape findings read by names* (R9): I expect it to pass. `docs/REFERENCE.md` and `skills/retro/SKILL.md` each contain the "each finding marked `names` when the bug" phrase once, and the skill contains "no finding that `names` it" at line 314. I did not check the `on_paths` "shares a file" regex.
  - *Profile recorded* (R10): I expect it to pass. `notes.md` has `## Git reads per retro()` with `### Before` (total 297 / 562) and `### After` (total 237 / 447), each with a `**total**` row.

## Evidence

```
$ uv run --group dev pytest -q tests/test_bugs.py tests/test_factory_eval.py -n "${SDLC_CPUS:-2}" --dist worksteal
! uv run --quiet --script scripts/sdlc.py retro --json > "${TMPDIR:-/tmp}/retro429.json"
$ grep -c 'each finding marked `names` when the bug' docs/REFERENCE.md skills/retro/SKILL.md; grep -n 'no finding that `names` it' skills/retro/SKILL.md | head -3; grep -n '^## Git reads per retro\|^### Before\|^### After\|^| \*\*total\*\*' .sdlc/work/429-*/notes.md
```
