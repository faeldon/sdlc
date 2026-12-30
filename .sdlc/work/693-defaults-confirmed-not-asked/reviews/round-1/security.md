VERDICT: PASS

## Notes

I found no Critical or High issues. The change removes a script-enforced bar on purpose: the approver may now CONFIRM defaults on sensitive changes and on changes that close an issue. The new rule replacing it, that a confirmed default must be one the build follows, is enforced by the script in four places, not by the prompt alone.

**Trust boundaries and STRIDE**
- **Agent replies into the ledger** (the approver's SETTLED and CONFIRM lines; reviewers' and supervisors' defaults). *Tampering and elevation*: could an agent get the landing to confirm a default nobody built? Four checks stop it:
  - `uncarried()` refuses a CONFIRM for an unfollowed default (R6).
  - `_settle_refusal()` refuses a SETTLED line for one.
  - `land_signals()` leaves the change out of the batch. It runs again at the land step itself (`landing.py:3307`), so the person's landing and autopilot's are both covered.
  - `_dispose()` now ticks only the ids `assumed` listed.

  A prompt injected through a reviewer's question text in `weigh-unfollowed` can't get around any of these.
- **Builder reports' `- BUILT: D<n>` lines.** These decide whether a default counts as followed. Only `build/round-N.md` and the reports of done patch rounds are read, and done is judged from vouched records. A builder that claims BUILT falsely is the same trust the code already gives `unbuilt_answers()`, not a new exposure. The person still sees every carried default under "Assumed decisions to confirm".
- **The `OVERTURNED` and `SHOWN AT LANDING` marks.** *Tampering*: no agent can write a trailing indented line of its own. `cmd_decisions` writes only OPTION, WHY, REASON and RISK sub-lines, each from one line of a reply. A stray `OVERTURNED` line is read only under a default the person ticked and decided. Even then it makes the reading more cautious: the answer counts as changed until a done patch round that was sent it builds it, and it no longer counts as followed. At worst a forged mark would skew the retrospective's counts (Low).
- **`ask --take`.** The ids are split on commas and looked up in a dict. Anything that isn't a settled or carried default is refused with the reason. Nothing reaches a shell or a path.
- **`Sdlc-Landed: by=auto`.** A CONFIRMed default still raises the `open` and `assumed` signals (R8, `test_a_confirmed_default_alone_is_never_clear`). The `sensitive` and `issue` signals are unchanged.
- **Autopilot.** On a sensitive change the approver used to ESCALATE such a default, and autopilot's `answer_calls()` then answered it itself. Now the approver CONFIRMs it and `_dispose()` ticks it. Autopilot gets the same outcome either way, and the new exclusion can only hold more. `hold_causes()` and `unbuilt_defaults()` are untouched.

**Medium, Low and Info**
- Low (Info): the builder can supersede a security reviewer's default with one of its own, which counts as followed by definition. That default can then be CONFIRMed on a sensitive change. Only the prompt bars carrying a default about a secret or a destructive operation; before this change, the script forced an escalation on sensitive changes. The person still sees it at the landing's question, which the `sensitive` signal guarantees, but the line is shown as the builder's, with nothing saying a security reviewer raised the original.
  - Fix: have `_assumed_shown()` add "(supersedes D1, security round 1)" when the line supersedes another role's.
- Low: `retro`'s `settled_calls` figures trust the marks in the ledger, which a hand edit could inflate. These are retrospective figures only and gate nothing.

- NIT: plugins/factory/scripts/landing.py:760: a carried default that supersedes a reviewer's is shown at landing without naming the reviewer it replaced, so a security origin is lost from the person's view {robustness S med}

**What is done well**
- The prompt is not the only boundary: the R5 prose is backed by R6 in two places and by R7 at the land step itself.
- `_dispose()` ticks only what `assumed` listed, which closes the gap where it used to tick every open default.
- An overturned answer counts as built only after a vouched, done patch round that was sent it. That avoids reading an old `BUILT` line, written for the approver's call, as building the person's answer.

**What I checked**
- I read `intent.md`, `spec.md`, `decisions.md` (D1, D2) and the round-1 gate record (`GATE: PASS`, `./check.sh --round --remote`, scope: round).
- I read the diffs of `factory.py`, `landing.py`, `train.py`, `run_state.py`, `run_records.py`, `retro.py`, the prompts, `approver.md` and the decide skill.
- I traced how an exclusion is enforced at the land step, how `built_lines()` and `patch_asks()` decide what is vouched, and autopilot's `hold_causes()` and `unbuilt_defaults()`.
- I confirmed tests exist for R6 (both paths), R7 and R8: `test_a_confirm_for_an_unfollowed_default_is_uncarried`, `test_a_settled_line_for_an_unfollowed_default_ticks_nothing`, `test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing` and `test_a_confirmed_default_alone_is_never_clear`.
- I ran no tests and not the gate.
