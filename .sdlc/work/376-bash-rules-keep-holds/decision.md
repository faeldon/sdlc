DECISION: READY

**Why**
All ten requirements are built, R1–R9 with tests and R10 with its `checks.md` section, and all four round-1 reviews pass with only nits. The one departure from the spec is R5: `deny` and `ask` Bash rules still hold the session whole. That is your direction (R1), settled in D1, explained in `plan.md` and tested. I read `rules_finding()`, `rules_fall_back()`, `command_slots()` and the capture, and saw nothing suggesting the approach is wrong.

**Open items**
None. No reviewer raised a CHANGE. The remaining nits are in `findings.md`.

**Decisions to confirm**
None. D1 is decided and there are no open defaults.

**For the person at ship**
- **Look first:** `plugins/factory/scripts/factory.py`, at `rules_fall_back()` and then `command_slots()`. Only `allow` rules are lifted. A `deny` or `ask` rule, or a settings file whose rules can't be read, still falls back.
- **Approved contract change:** 363's D6 ("any Bash rule falls back") is narrowed. You approved it in the spec's *Contracts touched*, and D1 keeps it narrower still.
- **Spec text:** `spec.md` R5 still says any Bash rule keeps holds on. D1 overrides it. In `decisions.md`, "R1" means your direction, not the spec's R1 (the capture).
- **Newer `claude` versions:** the finding was captured on 2.1.346 and newer versions are trusted to match the same way. The README's "nothing is newly allowed or refused" rests on that (F8).
- **What was not exercised:** no real factory agent session was run. After landing, check this repo's machine strip as the spec's Verification says.
- **Checks still to run at landing:** the gate record is a round-scoped `./round-check.sh` pass, and no reviewer ran `checks.md`. The builder ran a copy of it, which exited 0.

- IMPACT: patch — hosts with only Bash `allow` rules now get per-command holds, so gates wait less; nobody has to do anything differently.

**Undone items**
- UNDONE: Matcher drift on a later `claude`: since D1, `deny` and `ask` rules always fall back, so drift can no longer unbind one; a later release that matched the wrapper could still make a host's narrow `allow` rule stop matching under `auto`, sending a call to the classifier. A follow-up could rerun the capture's recipe as a person's step on each `claude` update. Not in this change's scope. → seed: Catch Bash rule matcher drift when `claude` updates
