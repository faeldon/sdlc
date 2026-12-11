# Decisions

- [x] D1 (builder round 1, blocking): The committed records contradict R1 (≥10 in-checkout moves carried into the next call). Which `cd` rule should R1–R4 build? Recommend: a call that exited non-zero moves nothing. → decided: a non-zero call moves nothing
  - OPTION: a non-zero call moves nothing; every other `cd` keeps today's 305/322 rule — all 12 records with a non-zero `cd` call agree, and it fixes 327 and R4's fixture; a successful move into a subfolder still counts as away, so the 315/332/333/335 shapes can still stop
  - OPTION: R1 as written (no in-checkout move carries) — fixes the most stops; ≥10 records show it is false, so a citation of a command run in a subfolder could pass as run at the root
  - OPTION: drop R1–R5 and land only the copied-reply half — no loosening at all; 327's own `cd` stop stays
  - WHY: the spec's Design says to escalate if any record shows an in-checkout move carrying, and the non-zero rule is the only one every record agrees with
- [x] D2 (builder round 1, default): Apply D1 ("a non-zero call moves nothing") only to moves inside the checkout. A failed move outside it is read as before. Going ahead with this unless told otherwise. → settled by the approver: The spec's *Boundaries* say to ask before loosening how a move outside the checkout is read, and D1's survey covered only moves inside it. `_home_calls()` therefore applies the failed-call rule only when every move is home or `_inside()`, and the *A move inside the checkout* docstring says so.
  - OPTION: inside the checkout only — the survey checked only these moves, and the spec says to ask before loosening how a move outside is read; a failed trip outside with no reset line can still stop a run
  - OPTION: any failed call — follows D1's words literally and likely matches the harness; no record shows a failed move outside the checkout either way
  - WHY: the spec's "ask first" boundary on moves outside the checkout, and the survey covered only moves inside
- [x] D3 (code round 1, default): Should D1's "a failed call moves nothing" apply to `PowerShell` calls? Assuming it stays as built and the docstring says the evidence for it is Bash records only. → decided: the assumed default, confirmed when landing
  - OPTION: keep as built and say so in the docstring — no record format change; on Windows a failed call's move may carry, and a command run in a subfolder could then pass as run at the root
  - OPTION: apply the rule to `Bash` calls only — nothing is loosened without records behind it; the record has to keep each call's tool, a further format change
  - WHY: the record doesn't say which tool ran a call, and the survey names no PowerShell record. I believe, but haven't verified, that the PowerShell tool saves the working directory even when the command fails; one failing `cd` followed by `pwd` in a Windows session would settle it
