VERDICT: PASS

## Notes

**Requirement coverage** (Tier 1, so the intent's Outcome and Approach):

- **Box after each marker:** the new cross-product in `test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused` covers every marker family, under `>` and indented, with all three box spellings and all four reference forms. These cases would fail without the change: the old pattern stops at the box's `]`, which nothing between a keyword and its reference could take.
- **Second pass and only backticks:** both are proved by the exact `sent` equality and `defused(sent) == sent`.
- **What isn't a box:** the `- [x](URL)` and `- [ ] [the bug](URL)` cases, and the added `see\n- [ ] #12`, `Fix:\n- [ ] see #12`, `Fix:\n- [y] #12` and `the fix [ ] #12`, guard against matching too much. They aren't meant to fail without the change.

**Nits**

- NIT: tests/test_pull_request.py:445: nothing guards the reason `*` is named only with a box. With `*` added back to `[-+*]`, every case here should still give the same output, but matching `"fix\n" + "* " * 20 + "x"` took 0.8 s in my trial and grew about fourfold per two more stars. A case in `test_prose_with_no_pair_is_sent_as_it_is` with a long run such as `"Fix:\n" + "* " * 40 + "x"` would hang on that regression {tests S med}

**Checks:** the change folder has no `checks.md`, and none is needed.

**The run**

- **Gate:** `build/round-1.gate.md` records `./check.sh --round` with `Verdict: PASS`, `Exit: 0` and `Scope: round`. The last 80 lines it keeps don't include a test count.
- **My run:** `uv run --group dev pytest tests/test_pull_request.py -q -k "apart_by_a_marker or no_pair"` gave `171 passed, 306 deselected in 2.37s`.
- **Slow-matching trial:** on the new pattern, long runs of `*`, `* [ ]`, `- [ ]` and bare `-` lines each matched in under a millisecond.
