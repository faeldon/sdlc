VERDICT: PASS

- PREEXISTING: skills/ship/factory.md:20: it tells ship that a factory run's `## Evidence` holds "each command with its output and exit". The builder and behaviour reviewer are told to write neither (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`), so whoever ships may look for exits that aren't there, or treat their absence as a gap.

## Notes

**Read**
- Both screenshots, `index-1280x800.png` and `index-390x844.png`.
- `intent.md`, `decisions.md`, `build/round-1.md` and `build/round-1.gate.md`.
- The changed wording and readers: `skills/ship/behaviour.md`, `templates/findings.md`, the `docs/REFERENCE.md` findings paragraph, `findings_evidence()` and its problem message in `scripts/sdlc.py`, the `cd`-home path in `evidence.py`, and the `011-draft-preview` fixture.
- The gate record ends `GATE: PASS` on attempt 2. Attempt 1 had 2 failed, 4874 passed and 30 skipped. Attempt 2's last 80 lines show only validation output, so I have no test count for it.

**States I couldn't see**
- The change alters no page code. The screenshots show the board built from its fixture, at both widths.
- Card `011-draft-preview`, whose fixture changed, is below the fold in both shots. I judged it from the fixture file and the gate record.
- I judged the `findings.md` problem and the evidence refusals from the code. `Behaviour check: ran` with no `$ ` line is still reported, and its message says what is missing.
- A `findings.md` that still has `exit:` lines is read as output, so an older file raises no new problem.
- At phone width, "Needs you" comes first and its next steps are readable. That layout is not this change's.

**What the change does well**
- `behaviour.md`, the findings template and `REFERENCE.md` now ask for the same evidence shape: a `$ ` line, then the tail of the output. The person is no longer asked for an `exit:` line that nothing reads.
- A `cd` into the session's own checkout is stripped only when that finds a real run. Otherwise the refusal reads as it did before, so the person sees no new message to learn.
