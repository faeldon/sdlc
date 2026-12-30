VERDICT: PASS

- FINDING: The change folder holds uncommitted edits to its own run records, plus an untracked `build/land-1.gate.md`. `git status` shows `runs/*` and `build/land-accept.md` as modified. These are the factory's bookkeeping, not part of the change's code.

## Notes

I read both checks and ran neither.
- **"The close skill offers the direct answer" (R20):** I expect it to pass.
  - `skills/close/pull-request.md` line 70 says `direct.offered`.
  - Line 71 has ``yes, land it directly`, with `direct.preview` ``.
  - Line 97 has `close <NNN> --way direct --approved <direct.approves>`.
  - Lines 119–120 say "answer `yes` to propose it".
  - `skills/close/SKILL.md` line 152 names `direct.preview`.
  - The `grep -z` patterns allow whitespace and line breaks between words.
- **"The docs name the direct landing" (R21):** I expect it to pass.
  - `docs/REFERENCE.md` lines 493–504 have the "Landing directly: `[git] direct`" paragraph, "is no boundary" and "a ruleset stays optional". Line 511 has `Sdlc-LandedVia: way=direct`.
  - `way=direct` is in `scripts/metrics.py` (line 228) and `docs/FEATURES.md` (line 228).
  - `AGENTS.md` has `_push_direct()` (line 406) and "yes, land it directly" (line 179).
  - `docs/CONTRIBUTING.md` line 677 has `permission(timeout)`.
- **Not run:**
  - I did not run the whole suite. The gate record `build/round-1.gate.md` says GATE: PASS. It ran `./check.sh --round --remote` with `Scope: round`.
  - The landing's own gate record is `build/land-1.gate.md`.
  - I did not run the individual tests the other spec requirements name (R1–R4, R7). The gate covers them.

## Evidence

The spec names no command-line walkthrough. The nearest end-to-end path is the change's own scenario file, `tests/test_direct_landing.py`. It uses a bare local remote and the fake `gh`, and exercises R5–R14 and R20 end to end. These cases include:
- a direct landing that pushes first and then finishes;
- the role being read again in the run;
- refused pushes leaving everything unchanged;
- a push reported failed that actually landed;
- a change behind the remote, which is refused without a rebase.

I ran `uv run --group dev pytest tests/test_direct_landing.py -q -n 2 -x`. All 32 tests passed in about 11 seconds, with exit 0.

I also grepped the skill and doc text to confirm each phrase the two checks require, as listed under Notes.
