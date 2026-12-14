VERDICT: PASS

## Notes

No Critical or Required findings. I walked the four Outcome points of `intent.md` against the diff:

- **Wrapped items:** `read_proposals()` joins them for seed, dropped and bug, and collapses whitespace the same way `note_items()` does, so a wrapped item still matches its note. Tests cover each kind and `land-check`.
- **One-line items:** a line with nothing indented under it is matched as before. The one exception is that a backticked line is now unwrapped, which the Approach asks for.
- **Boundaries:** `item_lines()` stops at a line at the item's indent or shallower, and at any `- UNDONE:` or `- RECOVER:` line. `read_recover()` shares it and now stops at a wrapped `- UNDONE:`.
- **Other readers:** I found no other code that reads `- UNDONE:` lines.

Optional, with no change asked:
- An indented aside under a one-line item, even after a blank line, now becomes part of its seed title or drop reason. I confirmed this by running it: `T An aside indented.` The intent's Approach asks for exactly this continuation rule, and the landing's question shows the result before the person says yes.

- NIT: tests/test_land.py:3338: no test reads a backticked `- UNDONE:` line, or stops an item at a backticked next item. Both are new behaviour through `factory.unwrapped()`; add one of each to the boundary test {tests S med}
- NIT: plugins/factory/agents/approver.md:140: the line that now starts "`- RECOVER:`. `/sdlc-factory:land` shows them" runs well past the file's wrap width; rewrap the paragraph {style S low}

**Done well:** the continuation walk was factored into one helper shared by both readers instead of copied. The twin-equality test compares each wrapped form with its one-line form, so it can't pass just because neither one reads.

**What I ran:**
- `uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or wrapped_undone_items"`: 5 passed.
- A short `python -c` probe of `read_proposals()` on four inputs, written to a temporary directory.
- The gate record `build/round-1.gate.md` is PASS, with `Scope: round`.
