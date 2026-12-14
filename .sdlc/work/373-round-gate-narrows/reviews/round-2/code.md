VERDICT: PASS

No Critical or Required findings. All eight kept changes are made, and the `_helper_trees()` nit is done (the function is gone).

## Notes

**Kept changes, checked**
- **R7, shared parameter name:** a caller's local `d` passed as `_f(d / "ship")` now reads as the checkout, through the qualified name `_renamed()` gives it.
- **R4, helper reads:** `templates/spec.md` and `templates/plan.md` pick `test_factory_depth.py`, `test_factory_loop.py` and `test_factory_decisions.py` again, 16 files each. The factory README picks 36.
- **Tests and `checks.md`:** the cases asked for are in `tests/test_round_tests.py`, and the check now greps `tracked path shares`. I didn't repeat the builder's remove-the-line runs.

**Nits**
- NIT: .sdlc/round-tests.py:830: a module-level name that is also the callee's parameter still reads as scratch: with `d = ROOT / "skills"` at module level and `def _f(d): d.glob("*.md")`, `_f(d / "ship")` and `_f(d)` give `lists()` False. `lookup()` reads module names only when `foreign` is set. The selector before this change gives False too, and R7 names only the caller's locals and parameters. Rename module names the callee's parameters hide in the same way, and add the shape to `WIDE_LISTERS` {robustness S low}
- NIT: .sdlc/round-tests.py:1239: `helper_path_readers()` needs the file name inside the helper's own body, so a helper reading a module-level `SPEC = ROOT / "templates" / "spec.md"` isn't counted. I found no such helper in `tests/` today. Also accept the name from a module assignment the body reads {robustness S low}

**Done well:** giving the caller's values to the callee under a name no code can spell fixes the shadowing without touching how the callee resolves its own names.

**What I ran**
- `uv run --group dev pytest -q tests/test_round_tests.py -k "shared_file_name or helper_parameter or joined_overflow or listing_it_cant or corpus or factory_readme or bounded"`: 19 passed.
- Small probe scripts, kept in `/tmp`, for `lists()` on the shadowing shapes, this selector against the one at HEAD, and the picks for tracked text files whose names are shared. The tests no longer picked, in the cases I sampled, only use the name for files in scratch folders.

The round-2 gate record is PASS (`./round-check.sh`, `Scope: round`, 750.7 s). Its tail shows no test count. I didn't run the gate or the whole suite.
