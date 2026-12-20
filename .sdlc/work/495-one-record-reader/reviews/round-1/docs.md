VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:2504: the rewrapped sentence runs "…and never written; an old `lands:` line…" far past the wrap width used around it. Rewrap it. {docs S low}
- NIT: plugins/factory/README.md:1495: "through pinned copies; the change brought up…" is one overlong line. It is still true, since it describes the gate lock, not run records. Rewrap it if you touch the paragraph. {docs S low}

Done well:
- The diff renames `factory_records.py` to `run_records.py`, and no doc outside the retros, `DIRECTION.md` and one fixture still names the old module. Those are history and a recorded fixture, so they stay.
- The new "one reader loaded by both scripts" rule is said once, in AGENTS.md's *Modules loaded by path*. The README and REFERENCE.md carry the host-facing consequence: every factory command needs the `sdlc` of its own version beside it. Elsewhere there are only pointers.
- The `RULES_MATCH_CONFIRMED` instruction in the README now names the one place it lives, `scripts/run_records.py`, and that constant is defined there.

I read AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, plus the diffs of AGENTS.md, REFERENCE.md and the factory README. I also grepped the docs, skills and prompts for leftover `factory_records` and "pinned copies" lines.

I did not verify two claims. One is that the factory exits 1 with a one-line reason when `sdlc.py` is missing. The other is that `KEPT_APART` exists in `tests/test_modules.py`. Reading the code and that test would settle both.
