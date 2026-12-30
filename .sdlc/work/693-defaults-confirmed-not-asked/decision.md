DECISION: READY

**Why:** All five round-1 reviewers gave `VERDICT: PASS`, and the gate record is `GATE: PASS`. The test reviewer mapped each of R1–R20 to a test or a `checks.md` section. The security reviewer found that the new "carry only what the build follows" rule is enforced by the script in four places, not by the prompt alone. Only nits remain open, and none of them is a Critical or High finding. There is no `notes.md`, so no undone items are carried. I did not run the tests or checks myself.

**Open items**
- F1 (code): `run_records.py:1556` words R14 differently from the spec; see D1. It is recorded as a minor nit.
- F2 (security): `landing.py:760` does not name the reviewer when a carried default supersedes that reviewer's. It is recorded as a nit with robustness, S and med.
- F3 and F4 (docs): `docs/REFERENCE.md:3125` says the same thing twice, and `plugins/factory/README.md:1084` runs past the wrap width. Both are recorded as minor nits.

**Decisions to confirm**
- SETTLED: D1: The builder's report explains why an overturned call counts as built only by a done patch round that was sent the answer. The code reviewer found the effect matches R14's design intent. The security reviewer judged it correct, since it stops an old `BUILT` line written for the approver's call from reading as building the person's answer. `test_a_built_line_in_a_patch_round_not_sent_the_answer_builds_no_overturn` pins it.
- SETTLED: D2: Each changed assertion pinned behaviour that R1, R2, R5, R7, R9, R10 or R15 replaces, and the test reviewer found a passing test for every requirement. The affected tests changed to match, and the R19 fixtures still pass unchanged.

**What the person should see at the landing**
- SHOWN: The approver may now CONFIRM scope, policy and cost defaults, and any default on a change that touches a sensitive path or closes an issue. The script now bars only unfollowed defaults (R6, R7). This change touches `landing.py` and `train.py`, so the landing asks the person anyway.
- SHOWN: F2: a default the builder supersedes from a security reviewer is shown at the landing as the builder's own, without the reviewer's name. A prompt rule, not the script, still bars carrying a secret or destructive default.

**Acceptance checks (`checks.md`)**
- `the-approver-carries-scope-defaults`: yes, rewrite it before it lands. The four negated greps (`grep -cF … | grep -qx 0`) are line-based, so a rewrap in a stacked change makes them pass without proving anything. Make them whole-file greps with whitespace classes (`grep -qzE`), as the positive lines already are.
- `decide-takes-a-settled-call`: yes, rewrite it before it lands. The six `grep -qF` lines break if a stacked change rewraps `SKILL.md`. Use the whole-file whitespace-class form.
- Neither check needs a `"$SDLC_BASE"` comparison. Each asserts text this change adds or removes, which only a revert of the files flips.

**For the person at ship**
- Look first at `plugins/factory/scripts/landing.py` (`land_signals()`, `_dispose()`, `_see_settled()`), `run_state.py` (`uncarried()`) and `factory.py` (`unfollowed_defaults()`).
- No published interface is touched beyond what the spec's *Contracts touched* names.

- IMPACT: minor — factory hosts gain `ask --take`, can overturn a settled call in `/sdlc-factory:decide`, and get an `overturned` retrospective figure. Nothing existing is renamed or dropped.
