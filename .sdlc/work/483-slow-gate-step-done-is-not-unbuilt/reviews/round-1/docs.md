VERDICT: PASS

No doc now says something false after this diff, and the diff adds nothing a reader needs that the docs lack.

- `plugins/factory/README.md` already has the one sentence the change calls for. It sits in the *Before the slow gate* paragraph, around line 626. It says a step answered `done` or `not needed` is never an answer the build doesn't follow, and that a step answered in the person's own words is built as a direction. That matches the new `slow_gate_settled()` in `factory.py` and the matching case in `factory_records.py`'s `unbuilt()`.
- The README's *The patch round* section (line 729) defines "unbuilt" in general terms. It stays true, since the exemption is a narrow case of a line that needs no builder.
- `docs/REFERENCE.md:1187` mentions only the `unbuilt` signal and the card's `Answers not built` row. Both are unchanged.
- `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` name none of the changed behaviour. The new helper and constants, `slow_gate_settled()`, `BEFORE_BUILD_OPTIONS` and `BEFORE_BUILD_ANSWERS`, are documented in docstrings and comments.

## Notes
- NIT: `plugins/factory/README.md`:626-631: the new sentence is added mid-bullet and leaves the reflowed line "Any other step stops nothing: a round with kept" short. It reads fine and only the line wrapping is uneven. {docs S low}
- Done well: the README change is one sentence in the paragraph that already describes this line. Both copies of the rule get docstring notes that point at each other.
- I read `AGENTS.md`, the README sections above, `docs/REFERENCE.md` around line 1187, and `intent.md`. I ran `git status`, `git diff --stat`, the diff of `README.md`, `factory.py` and `factory_records.py`, and greps for "unbuilt" and "Before the slow gate" in the docs. I did not read the test diffs.
