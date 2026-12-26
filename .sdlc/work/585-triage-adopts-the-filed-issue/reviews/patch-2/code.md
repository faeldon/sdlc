VERDICT: PASS

The round fixes the red gate.

- **Cause.** Every failure in `land-2.gate.md` attempt 1 was `TypeError: _Run.once() takes 3 positional arguments but 4 were given`, raised at `register_github.py:650`. Change 587 had dropped the `landed` parameter from `once()`. Its signature is now `once(self, key, call)`, and `filed()` was still passing `landed`.
- **Fix.** The diff in `_Run.filed()` removes the `landed()` callback and calls `self.once(key, call)`, as the other steps do. Before writing, it now reads the fresh `self.view`. If the kind label is already there, it records `adopt:<ident>:<first>` as `done`, so `once()` returns early and no second label edit is sent.
- **Behaviour kept.** A stopped run whose label did land still finishes without a second edit. This matches 587's rule that a step checks the fresh read before it writes (the `once()` docstring, line 567). Re-recording `done` on a key that is already `done` changes nothing.

## Notes
- **Done well:** the change is small and uses the pattern 587's other steps follow. The builder reports that `test_an_adoption_stopped_part_way_finishes_once` went red with the check removed and green with it restored.
- **Ran:** I ran no tests and not the gate. I read the diff, `build/patch-2.md`, the gate record and `once()`. The builder's report says 479 tests passed across the four test files and that the remote gate on the stacked tree passed. I did not check either claim.
