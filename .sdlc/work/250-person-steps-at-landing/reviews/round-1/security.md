VERDICT: PASS

## Notes

**Trust boundaries.** The new data comes from the builder's report, `build/round-<N>.md`, which is model output. It goes to three places:
1. the approver's prompt, through `prompt_part("approve", "person", …)`;
2. `land-check`'s `person` part, its `shown` text and its question clause;
3. autopilot's hold decision.

**STRIDE**
- **Tampering or spoofing of the round file.** `person_steps()` reads `build/round-<N>.md` without asking the records ledger (`vouched()`). An agent that forged or added a `- PERSON:` line could only add a `person` signal. That makes the landing stricter: `clear` becomes false, the WAIT can't approve itself, and autopilot holds the change. Removing a line does nothing a builder couldn't already do by never writing it. So the failure mode is safe and no CHANGE is needed. `early_stop()` already reads the same file the same way.
- **Elevation: escaping an escalation with `- PERSON:` instead of `- UNTESTABLE:`.** This is what the change is for, and it is fenced in four ways:
  - the approver is told about the steps and asked to ESCALATE when one stands in for a test the repo could run;
  - a step is a landing signal (`SIGNAL_KINDS`, `land_signals()`), so a batch with one never comes back `clear`;
  - autopilot's `land_batch()` holds the change before `train --begin`, matching on `signal_kinds`, which the script produces rather than free text;
  - `RUN_STEPS`, `_checks_now()` and `checks` are unchanged, so no agent, `accept` or the train loop ever runs a step.
- **Injection into the prompt template.** `prompt_part()` uses `Template.substitute` and never reads the filled text for placeholders, so a `${…}` inside a PERSON line stays literal. The text reaching the approver is the same builder report it reads anyway, so this adds no new injection surface.
- **The landing question.** The clause comes from `land_question()` and the step text only reaches `shown`, so model text can't change the literal question or its four answers.

**Medium/Low**
- Low: a PERSON line is free text written by a model and shown to a person as something to run or confirm by hand. It could hold a misleading or harmful command, such as a `curl … | sh`. This is the same exposure as `checks.md` commands shown in the same dialog. The person reads it before their yes, and the land skill already says "as written". No fix needed. A future hardening could render each step as quoted or code text so it reads as the builder's words, not the plugin's.
- NIT: plugins/factory/skills/land/SKILL.md:121: the signals list says autopilot "never lands" a change with a person's step, but nothing says the step's text is model-written and should be read before it is run by hand. Add "(the builder's words; read before running)" {docs S low}

**Done well:** the step is one more signal and adds no new way to land a change. Autopilot's hold uses the script's own `signal_kinds`, `RUN_STEPS` is untouched, and the `UNTESTABLE` behaviour is kept.

**What I checked:** I read `intent.md`, `spec.md`, the uncommitted diff of `factory.py`, `run_state.py`, `landing.py`, `autopilot.py`, `approve.md` and both skills, and `prompt_part()`/`early_stop()` for context. I read the gate record `build/round-1.gate.md`: `GATE: PASS` on `./check.sh`, which the builder's report says ran 4416 tests, all passing, with 30 skipped. I ran no tests myself, and this change adds no dependencies.
