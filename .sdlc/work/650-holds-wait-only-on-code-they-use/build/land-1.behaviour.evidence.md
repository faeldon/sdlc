# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5ee482e8-c3e6-488a-8699-d8a906b9320f
Task: land-review

### Call 1

Command:
    ls .sdlc/work/650-holds-wait-only-on-code-they-use/ .sdlc/work/650-holds-wait-only-on-code-they-use/build 2>&1 | head -30; cat .sdlc/work/650-holds-wait-only-on-code-they-use/intent.md; git diff 255d9e71ee8567f51688f0bca7cf8b65ae530dd3...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    7 +
     .../runs/spec-draft.md                             |   91 ++
     .../runs/spec-questions.md                         |   28 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../650-holds-wait-only-on-code-they-use/spec.md   |   91 ++
     plugins/factory/README.md                          |   14 +-
     plugins/factory/agents/intent-writer.md            |    5 +-
     plugins/factory/scripts/holding.py                 |   74 +-
     plugins/factory/skills/build/SKILL.md              |    4 +-
     plugins/factory/skills/build/hold.md               |    4 +-
     scripts/run_records.py                             |   27 +
     skills/intent/SKILL.md                             |    7 +-
     tests/test_holding.py                              |  165 ++-
     tests/test_modules.py                              |   74 ++
     tests/test_short_questions.py                      |    2 +-
     44 files changed, 2334 insertions(+), 66 deletions(-)

### Call 2

Command:
    cat .sdlc/work/650-holds-wait-only-on-code-they-use/spec.md | sed -n 1,95p; cat .sdlc/work/650-holds-wait-only-on-code-they-use/checks.md .sdlc/work/650-holds-wait-only-on-code-they-use/build/round-1.gate.md; git diff 255d9e71...HEAD -- scripts plugins skills ':!*.md' | head -300
Exit: 0
Stages: 0 0
Output:
    id: 650
    slug: holds-wait-only-on-code-they-use
    kind: spec
    created: 2026-12-28
    updated: 2026-12-28
    ---

    # 650 — A factory build waits only on code it uses · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    1. **R1. An overlap question recommends `yes`.** If no wait holds (`hold.first` false, so overlaps alone), `held_question()` gives `hold.recommended` `"yes"` whatever the measure, same code included. The dialog offers `yes` first and `hold.
    2. **R2. A wait that holds is unchanged.** With a `depends_on` wait or an unread path, the hold stays first, on the holding waits alone, with no `recommended` key. Check: `test_a_mixed_wait_holds_only_on_depends_on` and the `held_question`
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/work/650-holds-wait-only-on-code-they-use/checks.md .sdlc/work/650-holds-wait-only-on-code-they-use/build/round-1.gate.md; sed -n 1,60p .sdlc/work/650-holds-wait-only-on-code-they-use/build/round-1.behaviour.evidence.md; cat .sdlc/work/650-holds-wait-only-on-code-they-use/reviews/round-1/behaviour.md
Exit: 0
Output:
    ### Call 3

    VERDICT: PASS

    ## Notes
    - **checks.md R8** (intent-writer and `/sdlc:intent` define `depends_on` by used code): I expect it to pass. Both files contain "new code, interface or file", and neither has "it must land after" or "Ask too whether it waits on another open
    - **checks.md R9** (README and build skill): I expect it to pass. The README no longer has "the hold, first, when an overlap is in the same code". It has "KINDS:". The build `SKILL.md` no longer has "(`hold` or `yes`)". I ran those greps an
    - The full suite was not rerun. Its result is in `build/round-1.gate.md`, which says PASS (`./check.sh --round --remote`, exit 0).
    - I did not run a live `/sdlc-factory:build` hold. The spec leaves that to the person's discretion.

    ## Evidence
    I read `intent.md`, `checks.md` and the gate record. I then ran the spec's own verification tests:

    `SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_holding.py tests/test_modules.py -k "hold or held"` gave 153 passed.

    The diff matches the Outcome:
    - **R1, recommendation:** `held_question()` now sets `recommended = "hold" if first else "yes"`. `_recommended()` always says yes, naming every overlap.
    - **R3, narrower hold:** `held_on = holding or [same_code waits] or waits`, so a hold chosen on overlaps alone waits on the same-code changes when any exist, otherwise on all of them.
    - **R5–R7, recorded kind:** `cmd_hold` writes a `KINDS: <id> dependency|overlap` line. `run_records.held_kinds()` reads it back and returns None for an old record without the line. `held()` and the `HELD:` format are unchanged.

### Call 4

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_holding.py tests/test_modules.py tests/test_short_questions.py -k "hold or held or short" 2>&1 | tail -4; for f in plugins/factory/agents/intent-writer.md skills/intent/SKILL.md; do flat=$(tr -s '[:space:]' ' ' < $f); for p in 'new code, interface or file' 'it must land after' 'Ask too whether it waits on another open change'; do printf '%s|%s: ' $f "$p"; printf '%s' "$flat" | grep -cF "$p"; done; done; for p in 'the hold, first, when an overlap is in the same code' 'KINDS:'; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "$p"; done; tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -cF '(`hold` or `yes`)'; git diff 255d9e71...HEAD -- plugins/factory/scripts/holding.py | grep '^[+-]' | head -120
Exit: 0
Output:
    +    record from before; and `text`. None without a record with a `HELD:` line."""
    +    found["kinds"] = factory.run_records.held_kinds(folder)
    -    `runs/held.md` written with them and a UTC stamp, unless it already says them. No agent, no
    +    `runs/held.md` written with them, a UTC stamp and each one's kind (650 R5), unless it already
    +    says them. An id is an `overlap` when `waits_on()`, read before the hold, gives it a wait that
    +    doesn't hold, or the record there already kinds it so; a `dependency` otherwise. A record with
    +    no kinds is never rewritten for them alone (650 R7). A hold on overlaps alone is offered on the
    +    ones in the same code (`held_question()`), the rest then `SEEN:`. No agent, no
    +    shown, _ = waits_on(root, base, factory.depends_ids(text), folder.name, change_texts(folder))
    -        shown, _ = waits_on(
    -            root, base, factory.depends_ids(text), folder.name, change_texts(folder)
    -        )
    +    was = (now or {}).get("kinds") or {}
    +    overlaps = [w["change"] for w in shown if not w["hold"]]
    +    kinds = {i: "overlap" if was.get(i) == "overlap"
    +             or any(factory.names_change(n, i) for n in overlaps) else "dependency"
    +             for i in ids}  # fmt: skip
    -    ) != want:  # fmt: skip
    +    ) != want or (now["kinds"] is not None and now["kinds"] != kinds):  # fmt: skip
    +        body += f"KINDS: {', '.join(f'{i} {kinds[i]}' for i in ids)}\n"

