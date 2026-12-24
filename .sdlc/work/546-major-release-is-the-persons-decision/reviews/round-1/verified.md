- KEPT: test: C1: tests/test_release_units.py:431: the new test went in under the `@pytest.mark.portable` that belonged to `test_release_one_unit`, which now has no mark and drops out of the Windows CI run; give each test its own mark
- KEPT: test: C2: tests/test_metrics.py:2384: mark the new R18 test `@pytest.mark.portable`, as the spec asks of new tests of pure functions. Only the mark is needed, not the added real-spec case

## Notes

- **What I ran:** `git status`, `git diff` on the files involved and `git show` of the 048 spec at `598fcc26f`, plus `grep` and `sed` reads. I ran no tests. My first call didn't run because the machine's slots stayed short, so I retried it in smaller form.
- **C1:** confirmed from the diff and the file. The mark above line 432 is the old one, and `test_release_one_unit` has none.
- **C2, the mark:** confirmed. `tests/test_metrics.py` has no module-level `pytestmark`, the R18 test carries only `parametrize`, and the spec's Constraints ask for `portable`.
- **C2, the real-spec case (not kept):**
  - R18 asks for a three-item plain spec with the line in item 2, in three shapes. The existing test does that and would fail without the new rule.
  - By reading `requirements()`, the 048 `   R7) stay` line is excluded: it is indented, has no list marker and comes after the first `1.` item. So it shows no defect.
  - `.sdlc/REVIEW.md`'s rule asking for real-shaped cases is scoped to readers in `plugins/factory/scripts/`, not `scripts/metrics.py`.
- **Gate:** the record is `build/round-1.gate.md`, `Scope: round`. I didn't run the gate.
