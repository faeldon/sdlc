VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:824: the new `[evidence]` sentences were inserted mid-paragraph, so "`serve`, `shoot` and `paths` must all be set for a UI review…" now runs on from "The reply itself is the agent's text…" and reads as part of the redaction text; put a blank line before "`serve`, `shoot`" {docs S med}
- NIT: plugins/factory/README.md:433: "credentials redacted" is now only part of what a record redacts; "credentials and `[evidence] redact` matches redacted (*Configuration*)" would point a reader there {docs S low}

Done well:
- The factory README documents the key in the TOML block and adds it to the list of base-branch-only keys, including why a change can't turn its own redaction off. It also says plainly that the filed reply is not redacted.
- The docstrings for `evidence.py`, `evidence_redact()` and `replaced_digest()` match the diff: one reader for the list, used by both the record writer and the judge.
- Leaving `docs/REFERENCE.md` unchanged is right. It has no list of `factory.toml` keys, only mentions of particular ones such as `gate_jobs`, `[park]`, `[ui]`, `mode`, `[land]` and `[autopilot]`, and nothing there became false. `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` likewise say nothing the diff changes.

What I read:
- The change folder: `intent.md`, `plan.md`, `decisions.md`, `notes.md`, the round 1 builder report and the start of the gate record. There is no `spec.md` (Tier 1).
- The diff: `git status`, `git diff`.
- The docs: I searched `AGENTS.md` (also in context), `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the affected keys and terms rather than reading them end to end. I read the relevant passages of `docs/REFERENCE.md` and `plugins/factory/README.md`.
- The code: greps of `factory.py` to check that `config` and `start` print the config warnings the README promises.
