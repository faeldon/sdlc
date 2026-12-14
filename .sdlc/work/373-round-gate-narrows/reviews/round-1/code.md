VERDICT: CHANGES

- CHANGE: .sdlc/round-tests.py:828: [correctness] R7 fails when a name in the passed value is also the callee's parameter name. With `def _f(d): d.glob("*.md")`, the caller `d = ROOT / "skills"; _f(d / "ship")` gives `lists(..., "skills/ship/SKILL.md")` False, and so do `_f(d=d / "ship")` and `def _g(d): _f(d / "ship")` called as `_g(ROOT / "skills")`. The same code with the caller's local named `base` gives True.
  - Cause: the callee's `d` holds `d / "ship"` plus the appended `ROOT / "skills"`. The `seen` guard drops the self-reference, so the listed folder comes out as `skills`, not `skills/ship`.
  - Fix: in `expand()`, deep-copy the passed expression and rename each caller-resolved `Name` to a caller-qualified alias that no parameter can collide with, keying `env` by that alias.
  - Test: add the same-name shape to `WIDE_LISTERS` as a `tests/test_list_passed_*.py` entry.
- CHANGE: .sdlc/round-tests.py:1357: [correctness] R4 loses tests that read a shared-name file through a tests' helper. An edit to `templates/spec.md` or `templates/plan.md` no longer picks `test_factory_depth.py`, `test_factory_loop.py` or `test_factory_decisions.py`. All three call `_upgraded()` in `tests/factory_helpers.py`, which reads `ROOT / "templates" / "spec.md"` and `plan.md`. Before this change the bare file name picked them, so a round can now go green on a template edit that the landing then fails.
  - Fix: apply `_shared_name_read()`'s reading to the helpers' definitions too, closed over their helper readers as `helper_listers()` does, and add `code_names(text) & readers` to the text loop when `by_path`. This only widens, and treats a helper the test calls as part of the test's code.
  - Test: add a scratch-repo case to `test_a_shared_file_name_matches_by_its_path` where a helper function reads `plugins/factory/README.md` and a test calls it.

## Notes

- NIT: .sdlc/round-tests.py:615: `_helper_trees()` has no caller left now that `_helpers()` replaces it; delete it {refactor S med}
- **`PROSE_CAP`:** it went from 27 to 28 although the spec says to ask first. It is recorded as open default D1, so the person will see it at landing; I raise no new decision.
- **Done well:**
  - The caches are keyed on the file texts alone, and callers copy the cached dicts before adding to them.
  - The corpus is drawn from history by a script that runs only `git`, and its copy of the gate-record parsing is pinned against `read_gate_file()`.
  - The fixture rule follows the person's R1, and its test covers both a test that reads the fixture and one that lists its folder.
- **Gate:** `build/round-1.gate.md` records PASS on both attempts (`Scope: round`, latest 743.1 s). Its recorded tail shows no test count. I did not run the gate or any test file.
- **What I ran:** read-only snippets that import `.sdlc/round-tests.py` under `uv run --no-project`, with bytecode writing off:
  - `lists()` on the passed-name shapes above.
  - `select()` on `templates/spec.md`, `plan.md` and `intent.md`.
  - A comparison of the old bare-name pick with the new pick for each shared-name text path.
