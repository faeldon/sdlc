VERDICT: PASS

No doc this diff touches says something false, and the diff adds nothing a reader needs that a doc should now carry.

- `plugins/factory/README.md:349` mentions `Patched (patch-<k>): …` only as a pattern. It doesn't say what the paragraph holds, so the new gate-round wording doesn't make it false.
- No doc I was given states the `the person's words` fallback. The one hit, `docs/REFERENCE.md:1501`, is about something else (a ranked item's display). The `docs/FEATURES.md:85` hit is also unrelated.
- The change fixes a test race and a commit-message fallback, so it adds no command, key or convention.

## Notes
- NIT: `plugins/factory/scripts/landing.py` (`_patched_line` docstring): fine as is. The `no recorded cause` branch is only reachable for an ask record with no `cause`, and the docstring doesn't say so. {docs S low}
- Done well: the docstring was updated in step with the behaviour and names the issue number (622).
- Read: `intent.md`, the diff (`landing.py`, `tests/test_land.py`, `tests/test_machine.py`), and `plugins/factory/README.md` around line 349. I searched `AGENTS.md`, `README.md`, `docs/` and the factory README for the fallback phrase and `Patched (`. I did not read `docs/CONTRIBUTING.md` in full.
