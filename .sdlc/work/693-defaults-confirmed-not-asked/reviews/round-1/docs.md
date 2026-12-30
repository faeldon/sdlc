VERDICT: PASS

I found no doc the diff makes false, and no line a reader needs that is missing.

The two doc edits match the code. These are the `retro.py` figure (`overturned`) and the factory README's description of the approver's carried and settled calls.

I read the diff to `scripts/retro.py` and checked the claims in `docs/REFERENCE.md` and `plugins/factory/README.md` against it. I also grepped `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` for the old claims about carried defaults, escalation and `overturned`. None of them make those claims, so nothing there went stale.

## Notes
- NIT: docs/REFERENCE.md:3125: "has `count` and `rate` null and its `unmeasured` set, never zero, and is in `unmeasured`" says the same thing twice; "and is in `unmeasured`" can go. {docs S low}
- NIT: plugins/factory/README.md:1084: the added text runs the line far past the file's wrap width, so rewrap the paragraph. {docs S low}
- Done well:
  - The README names the new ledger marks (`- OVERTURNED:`, `- SHOWN AT LANDING`).
  - It says when each is written, and it says that `/sdlc-factory:decide NNN D<n>` is the way to overturn a settled call.
  - The change drops the old "never on a change that touches a sensitive path or closes an issue" line.
- I read `intent.md`, the diff for the two docs and `retro.py`, and the greps above. I did not read the factory skills' and prompts' diffs closely, because those are not docs the prompt names.
