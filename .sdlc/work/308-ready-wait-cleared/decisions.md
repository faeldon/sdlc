# Decisions

- [x] D1 (builder round 1, default): Run a change's acceptance checks during the build using the read-only list alone, autopilot's standard. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: the read-only list alone — no extra cost; a check off the list waits for the landing, as today
  - OPTION: the read-only list plus the approver's judgement — safer against a harmless-looking command; one more paid session per change, and a new step for autopilot
  - WHY: the spec's design default; `accept` itself stays never pre-approved
- [x] D2 (builder round 1, default): Count every question naming the change while it waits as `asked`, including `decide` questions at `stage: test`, not only the landing's yes. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: every question naming the change — uses the answer events close already reads; can't tell which skill asked
  - OPTION: the landing's yes alone — a cleaner figure; needs metrics to read which skill asked, a change to how transcripts are parsed that should be pinned with a real transcript
  - WHY: both are the person's answer, and the events don't say which skill asked
- [x] D3 (builder round 1, default): Keep land-check's "acceptance checks to run: n" risk signal as it is when those checks already passed, so a batch with checks still never approves itself. Going ahead with that unless told otherwise. → decided: drop it when the checks passed
  - OPTION: keep the signal — the person still sees and approves every change with checks; its wording overstates what is left to run
  - OPTION: drop it when the checks passed — such a batch could approve itself; agent-written checks would land with no person's yes
  - WHY: the spec leaves the signals unchanged, and loosening auto-landing is the person's call
- [x] D4 (code round 3, default): D3 also lowers autopilot's change risk: a landed change whose checks passed no longer adds the `checks` weight from `[autopilot.risk_weights]`. Autopilot runs or skips `accept` before `land-check` and holds a failure, so that weight now effectively never applies to what it lands. Assuming this is intended. → decided: the assumed default, confirmed
  - OPTION: keep as built — one rule for both gates; autopilot's risk limit admits more changes with agent-written checks, and the `checks` weight is nearly unused
  - OPTION: still count passed checks in autopilot's change risk — the run's risk budget stays as it was; the risk sum then needs something other than the landing's signals
  - WHY: D3 says to drop the signal when the checks passed, and it names no exception for autopilot
- [x] D5 (approver round 5, look): `plugins/factory/scripts/landing.py: land_parts()` — an acceptance command that never ran can be shown as passed and committed as `Sdlc-Landed: by=auto`. It takes an edit to `checks.md` after a refused commit; the behaviour reviewer reproduced it, and the security reviewer rates it Medium and not exploitable from outside. → decided: seen
- [x] D6 (approver round 5, look): reconsider the approach — Change how a pass is matched to the build after a refused commit, rather than adding another condition to `land_parts()`; the spec and the rest of the plan can stand. → decided: seen
