# Decisions

- [x] D1 (builder round 1, default): A behaviour check's cited `pytest …` that ran only inside `pytest … | tail` counts as run, as the intent's draft answer says. Going ahead unless told otherwise. → settled by the approver: The intent's Outcome and Constraints settle it. Only `RUNS_THE_CHANGE` roles, which is the behaviour check, are exit-lenient, and the builder and resolver keep the strict exit rule. The code reviewer traced the exit handling by hand and confirmed that this role is the lenient one.
  - OPTION: counts — matches how behaviour checks are judged today: their exits never stop a run, only commands that never ran or have no exit; a failure hidden by the pipe can't be seen
  - OPTION: refuse it like the builder's — stricter, but a behaviour check gets stopped for how it wrote down a command it did run, which is the bug being fixed
  - WHY: the intent's Outcome and its draft answer to the open question
- [x] D2 (builder round 1, default): Leave the builder, resolver and behaviour prompts unchanged: no new line asking them to cite the call exactly as they ran it. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: unchanged — the prompts already say "exactly as you ran it" and "unpiped" (pinned by `test_the_evidence_prompts_ask_for_citations`); no extra cost on every run
  - OPTION: add a line — belt and braces, but every run pays for it
  - WHY: the prompts already ask for it; this change makes the script tolerant where they slip
- [x] D3 (builder round 1, default): A cited part matches with or without a `2>&1` the call had (`pytest -q t.py` cites `pytest -q t.py 2>&1 | tail`). Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: drop `2>&1` when matching — it only merges output, so it doesn't change which command ran; agents leave it out when they cite
  - OPTION: match the part exactly — simpler, but the commonest piped call (`… 2>&1 | tail`) would still be "never ran it" for a behaviour check
  - WHY: the call shape the intent names, `pytest … | tail`, nearly always has `2>&1`
