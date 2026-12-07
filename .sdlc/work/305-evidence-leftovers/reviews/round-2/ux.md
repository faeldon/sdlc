VERDICT: PASS

- PREEXISTING: skills/ship/factory.md:20: it tells ship that a factory run's `## Evidence` holds "each command with its output and exit". The builder and behaviour reviewer are told to write neither (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`), so whoever ships may look for exits that aren't there, or treat their absence as a gap.

## Notes

**Kept changes: both made**
- **`cd` to the main checkout:** `_stayed()` now gets only the session's own marked path. The bare `<path-to-clone>` is accepted on the citation side alone (`evidence.py:682-688`).
- **Symlinked checkout:** `_through_links()` resolves the absolute paths found in the text, in both `factory.py` and `factory_records.py`, before `root` is marked. The builder reports that the test now uses the resolved root. I didn't open the test file.

**Read**
- Both round-2 screenshots, `index-1280x800.png` and `index-390x844.png`.
- `intent.md`, `decisions.md`, my round-1 review, `build/round-2.md` and `build/round-2.gate.md`.
- The reworked code in `evidence.py`, `factory.py` and `factory_records.py`, and a search of `skills/ship` for `exit`.
- The gate record is `GATE: PASS`, exit 0, on attempt 1. Its last 80 lines are validation output only, so it gives me no test count. The builder reports 1125 tests passing in 10 files.

**States I couldn't see**
- The rework touches no page code, and the screenshots show the fixture board at both widths. Card `011-draft-preview` is below the fold in both, so I haven't seen it.
- I judged the evidence refusals from the code. A home `cd` that can't be accepted still gets the existing "the session never ran it" message, with no new wording.

**What the change does well**
- A `cd` into the session's own checkout is forgiven only when every recorded call stayed there. The person is spared a paid reask, and a run in the main checkout can't vouch for a worktree.
