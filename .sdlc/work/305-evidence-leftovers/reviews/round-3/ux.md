VERDICT: PASS

- PREEXISTING: skills/ship/factory.md:20: it tells ship that a factory run's `## Evidence` holds "each command with its output and exit". The builder and behaviour reviewer are told to write neither (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`), so whoever ships may look for exits that aren't there, or treat their absence as a gap.

## Notes

**Kept change: made**
- `_through_links()` now keeps a matched path's trailing `/`, in both `factory.py:4386` and `factory_records.py:1426`.
- `test_a_main_checkout_through_a_symlink_is_marked` now covers a linked path before a glob and one ending in `/`. It also covers a bare `cd` with and without the slash. It checks that both copies give the same text as the direct path.

**Read**
- Both round-3 screenshots, `index-1280x800.png` and `index-390x844.png`.
- `intent.md`, `decisions.md`, my round-2 review and `build/round-3.gate.md`.
- The reworked functions in `factory.py` and `factory_records.py`, the symlink test in `tests/test_hand_gate.py`, `skills/ship/behaviour.md`, `templates/findings.md` and the evidence lines in `skills/ship/factory.md`.
- The gate record is `GATE: PASS`, exit 0, on attempt 1. Its last 80 lines are validation output only, so it gives no test count.

**States I couldn't see**
- The rework touches no page code. The screenshots show the fixture board at both widths with nothing visibly broken. Card `011-draft-preview` is not in either view, so I haven't seen it.
- I judged how a linked path is recorded from the code and its test, and ran nothing.

**What the change does well**
- A command run through a symlink is now recorded the same way as one run on the direct path, so a correct citation isn't refused as "never ran".
- Ship's behaviour brief and the findings template agree on what the evidence section holds: a `$ ` line and the tail of the output, with no `exit:` line.
