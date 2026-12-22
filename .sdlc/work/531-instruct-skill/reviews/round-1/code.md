VERDICT: PASS

I found no Critical or Required findings. R1 to R15 each have their code, plus a test or the `checks.md` section (R14). No invariant in `AGENTS.md` is broken. The `factory.py` change is comments only, and the empty files the skill writes are read as none by `cmd_instruct()`, `cmd_instruct_set()` and `_instruction_from()`.

- DECISION: [default: spec] The new skill says a hold's step is `/sdlc-factory:build <NNN>`, "whose question offers it" (`plugins/factory/skills/instruct/SKILL.md`, *An effect that belongs to another step*). The spec's Design says the same. But `start` offers a hold only when the change already waits on another, by `depends_on:` or an overlap (`factory.py`, `if out["waits_on"] and fresh`). So for a new *hold 431 until 430 lands* between unrelated changes, the named step offers no hold. Assuming the skill's sentence is corrected to say when the hold is offered.
  - OPTION: correct the sentence to say the question offers a hold only when the change already waits on another before any builder, and otherwise to record the line and say it stops nothing — accurate, and a prose edit only; it departs from the Design's wording, and that hold stays unenforced
  - OPTION: keep the spec's wording — no rework; the person or supervisor can be sent to a question with no hold in it, whose `yes` would start the build they wanted held
  - OPTION: file a separate change that lets a person's hold be recorded with no existing wait — closes the gap; it needs a new route to `hold`, which this change rules out
  - WHY: the skill is now the one place that states this rule, and the person will act on what it says

## Notes

- NIT: plugins/factory/skills/instruct/SKILL.md:78: "When another open line holds that rank, say which" sits only under *For a new line*, so a re-rank (`--rank S<n> <n>`) onto a taken rank isn't told to say so, though the spec's Step 1 asks for it whenever a rank is given {robustness S low}

**Done well:**
- `words.md` now keeps only the `--list` read and a pointer, and `test_only_the_instruct_skill_says_how_an_instruction_is_recorded` stops a second copy of the rules from appearing.
- Having the skill write all four files, empty where a part is `none`, closes the leftover-file gap without touching the script. A new test in `tests/test_supervisor.py` pins the behaviour it relies on.

**What I ran** (I did not run the gate or any `checks.md` section; `build/round-1.gate.md` records `./check.sh --round` passing):
- `uv run --group dev pytest -q -p no:cacheprovider tests/test_skills.py -k "instruct" tests/test_supervisor.py tests/test_board.py -n 0`: 49 passed, 1309 deselected.
- `uv run --group dev pytest -q -p no:cacheprovider tests/test_skills.py -k instruct`: 26 passed, 564 deselected.
