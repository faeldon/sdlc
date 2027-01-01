DECISION: READY

**Why:** Both slices are built and tested. The gate passed, and all three reviewers returned PASS in round 1. The behaviour reviewer ran the retro report and saw both escape rows with the notes and the comparison sentence the intent asks for. No requirement lacks a test, and the only open items are three low nits, already recorded in `findings.md` as `minor`.

**Open items**
- None to block. The three round-1 nits are docs and docstring wrapping, raised by the code and docs reviewers.

**Decisions to confirm**
- None. `decisions.md` doesn't exist, and no blocking decisions or defaults are open.

**What the person should see at the landing**
- SHOWN: The reviewers ran no commands to test the `k of n from changes closed earlier` note wording in a live report. The behaviour reviewer saw only the no-escape variant. The note tests cover the wording. It is worth a glance at the next retrospective.
- SHOWN: `test_minor_and_spec_findings_reach_notes_and_never_rework` was edited to expect `recorded`, `minor` and `intentional`, where it expected `wrong` before. It is the intended behaviour change, not a regression.
- SHOWN: The live window has only 4 changes, so the new row's trend reads `unknown`. That is correct by `RATE_MIN_CHANGES`.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py: agent_findings()`, then at `scripts/retro.py: bugs_retro()` and `scorecard()`.
- No published interface needs a separate approval. The intent's *Contracts* say the finding words and scorecard rows are only added to, and the build does that.

- IMPACT: patch — the scorecard gains a row and notes and drops are recorded more truthfully. No key or existing figure is renamed or changed.

`notes.md` doesn't exist, so no `- [ ]` items need a disposition.
