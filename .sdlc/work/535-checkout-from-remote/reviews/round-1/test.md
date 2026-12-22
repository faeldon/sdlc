VERDICT: CHANGES

- CHANGE: tests/test_checkout.py:310: R18 asks for rows with the main counter below and above the change's number, but both rows are below it. The counter is committed before `_pushed()` numbers the change, so `last="009"` gives change `010-thing` with the second machine's counter at `009` (a probe printed `000`→`001-thing` and `009`→`010-thing`). Write and commit `.sdlc/last-id` in `second` after cloning, so change `001` is checked out against a counter of `000` and one of `009`. Then assert the bytes are unchanged and `next` is not lower.

## Notes

- NIT: tests/test_checkout.py:742: R20 compares only the key sets of `base`'s and `preflight`'s JSON; comparing `refusals` and `stage` too would show they read the change the same way {tests S low}
- NIT: tests/test_checkout.py:810: R23 says the section comes before `■ Stalled`, but the test only asserts it comes before `■ Problems` {tests S low}

**Coverage:** apart from R18's "above" case, each of R1–R23 has a test that would fail without the change. R24 and R25 are covered by `checks.md`. The R6 and R7 refusals each have their own row and compare state before and after. R11, R13, R15 and R17 run through real git and the fake `gh`.

**Checks in `checks.md`** (read, not run):
- *The docs name checkout*: should fail without the change and pass with it. It joins lines before searching, so rewrapping the docs won't break it, and it writes nothing.
- *No existing test was edited*: the guard R25 names, as D1 changed it. It passes with no diff at all, but fails on an edit to another existing test or a removed line in the two allowed files. I expect it to pass, and it writes nothing.

**Gate:** `build/round-1.gate.md` records attempt 1 of `./check.sh --round` (`Scope: round`) as `Verdict: PASS`, exit 0. Its last 80 lines hold no test count. The builder's evidence reports `70 passed` for `tests/test_checkout.py`.

**What I ran:** one temporary probe, kept outside the tree, for the R18 numbering (`uv run --group dev pytest … test_probe_r18.py`, `1 passed`). I ran no other tests. A last search for the order of the `status` headings didn't run because the machine's slots stayed short, and the verdict doesn't depend on it.
