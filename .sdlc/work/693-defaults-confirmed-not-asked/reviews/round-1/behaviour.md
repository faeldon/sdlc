VERDICT: PASS

## Notes

I read both checks in `checks.md` against the code as it stands. I did not run them.

- **`the-approver-carries-scope-defaults`:** I expect it to pass.
  - Neither of the old sentences ("never CONFIRM on a change whose diff touches a sensitive path", "never CONFIRM one: those are the person's") appears in `approver.md` or `common.md`.
  - The two new rule sentences are present in all three files: `approver.md`, `common.md` and `mend.md`. I matched them with whitespace collapsed, which is how the check's `[[:space:]]+` patterns read them.
- **`decide-takes-a-settled-call`:** I expect it to pass. `decide/SKILL.md` holds all seven required strings:
  - the argument-hint;
  - `factory.py ask <NNN> --take <D3,D5>`;
  - the `carried` list;
  - `leave it settled`, which records nothing;
  - the ` → decided: <answer>` rewrite;
  - the `  - OVERTURNED: <reason>` line;
  - "as the last indented line under it".

I did not run the whole suite. `build/round-1.gate.md` records it as `GATE: PASS` (attempt 1, `./check.sh --round --remote`, scope round, exit 0).

## Evidence

The spec names no single command a person would run. The closest paths are the factory's decide, approve and landing flows, which the change's own tests exercise. I ran nine of them in the foreground (`pytest -n $SDLC_CPUS`) and all nine passed:

- R2 and R6: a CONFIRM on a sensitive, issue-closing change is carried. A CONFIRM on an unfollowed default is uncarried.
- R10 and R11: `ask --take` puts a settled or carried call back into `items`. A change whose only open line is carried says `ship`.
- R14: an overturned call is unbuilt until a patch round builds it.
- R7: a reviewer's unbuilt default is never confirmed at the landing.
- R8: carried defaults keep the gate the person's.
- R15: the landing shows an overturned call with both calls.
- R20: the bring-up reads only how far behind each change is.

I also grepped the two `checks.md` phrase sets against the prompt, agent and skill files, as described under Notes. I found no failure and no PREEXISTING issue.
