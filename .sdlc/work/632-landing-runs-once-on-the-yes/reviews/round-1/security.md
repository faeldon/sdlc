VERDICT: PASS

## Notes

**Trust boundaries and STRIDE.** The change touches four inputs that can't be fully trusted:
- the `Skill evals:` line in a change's `findings.md`, which a factory agent could also write;
- `LAND_SHOWN` in the git common dir, which belongs to the factory and is written only by `land-check --asking`;
- `train --begin`'s new `accept` list, which tells the skill what to run;
- `cases_unseen()`'s `_preflight()` call, which runs a host's `[cases] scope` after the yes.

Here is how each STRIDE threat holds up:
- **Tampering and repudiation (unseen results landing as approved).** Both places where a change could land refuse anything the record lacks: `--begin` checks before `_bring_up_behind()`, and `_land_readiness()` checks at `stage: test`, which also covers `cmd_land()`. A missing, unreadable or wrongly shaped record (`read_shown()` → None) means every result counts as unseen. So the check can only make a landing narrower, as the spec says.
- **Same-user edits to `LAND_SHOWN`.** The docstring of `unseen_cases()` says this is the same trust as the train's own state. I agree, and it isn't a new exposure.
- **Elevation of privilege.** `cases` and `accept` still have no rule in `allowed-tools`, so the harness still asks before each run. `run-cases` is still kept out of `ALLOW_RULES`. Autopilot still can't land a change with cases in scope, because a due case that isn't noted is a signal and makes `clear` false (R9). `land-check --asking` is still refused in an agent's session and under autopilot (`asking_refusal()`), so no agent can fake a question as having been shown to the person.
- **Destructive operations.** A change left out over its cases never reaches `_bring_up_behind()`, so its branch never moves and there's nothing to undo. Each other change's undo is still saved to the train's state before its branch moves. `checks_sha` is still recorded by `_member_entry()` before any branch moves.
- **Denial of service.** `land-check` doesn't call `_land_readiness()` (its only callers are `cmd_land` and the train's reading). So the new refusal can't stop a change from being shown at `/sdlc-factory:land <NNN>`, which is the way on it names.
- **Writes before a WAIT.** `cmd_cases()` no longer runs before the question. Taking it off AGENTS.md's list (eleven → ten) narrows a policy exception rather than widening one.

**Low.** `landing.py` `unseen_cases()` compares a result line against every line the record holds for the change, not only the lines under its `Skills' cases` item. Another part rendered as `  - <text>`, such as the approver's `- SHOWN:` notes under `Shown at landing:`, could hold a line that matches a predictable result word for word. Examples are `  - skipped: declined at landing` or `  - hit the environment: <case>`. That result would then count as seen. Exploiting this needs an agent to guess the result before the run, and the person would have seen that exact text, only in a different part of the question. So it's Low.
- Fix: read the record's lines with `block_items()` and keep only items whose head is `Skills' cases`. Compare `(head, item)` pairs instead of raw lines.

**PREEXISTING (Info, not this change's).** A `Skill evals:` line that a builder writes by hand into `findings.md` makes a change's cases `noted`, so they never run. `forged_records()` covers gate, build and accept records but not this note. This change doesn't make that worse: a forged pass was already trusted before it.

- NIT: plugins/factory/scripts/landing.py:2935: `unseen_cases()` matches result lines against the change's whole recorded block, not just the items under its `Skills' cases` head; restrict it with `block_items()` {robustness S med}

**What's done well.** The ordering protection lives in the script, at `--begin` and again in `_land_readiness()`, rather than only in the skill's prose. A skill that runs the steps in the wrong order still can't land a result nobody saw. The left-out path also refuses a batch where every change is left out, without leaving a provisional train state behind.

**What I checked.** I read `intent.md`, `spec.md` and `decisions.md`, the full diff of `landing.py`, `train.py`, `factory.py`, the land `SKILL.md` and `cases.md`, and the code those functions depend on: `read_shown`, `write_shown`, `asking_refusal`, `_cases_part`, `_cases_shown`, `land_blocks`, `read_cases_note` and `_land_step`. I grepped for every caller of `_land_readiness`. The gate record `build/round-1.gate.md` passed on attempt 2 (`Scope: round`). Attempt 1 failed one land-skill wording test, and the rework fixed it. I didn't run the gate or any tests myself.
