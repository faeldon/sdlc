DECISION: ESCALATE

**Why:** The move looks faithful. Every review round says PASS, the gate record is green (`./check.sh --round`, exit 0), and the sizes meet R16. D3 and D4 are tagged `REASON: policy`, and I may not settle a policy default. The diff touches sensitive paths, so I may not CONFIRM them either. So the decision is ESCALATE on those two defaults alone.

**Open items:** None. All reviewers returned PASS. Their NITs are listed under SHOWN.

**Decisions to confirm:**
- SETTLED: D1: R6 in `spec.md` says its tests decide the helpers the Design table leaves unnamed. The code reviewer found the moved `_tree_changed()` identical to its original, and the test reviewer found R6's tests covering the move.
- SETTLED: D2: The code reviewer compared the moved definitions after stripping prefixes, whitespace and parentheses. The only differences were prefixes and rewraps, and the security reviewer saw the same. The gate passed the R17 check.
- ESCALATED: D3: Lowering `TOP` from 10 to 8 in `.sdlc/function-heat.py` is a policy default, so only the person can decide it. The spec asks for the largest passing value. The builder says 9 fails at 21,433 bytes, and that 8 leaves about 19 KB of the 20,000-byte limit.
  - OPTION: 8 — the largest value that passes, though the headroom is thin
  - OPTION: 9 — fails at 21,433 bytes, so it isn't viable
  - WHY: the spec asks for the largest passing value
- ESCALATED: D4: Rewrapping the lines a prefix pushed past 100 columns is a policy default, so only the person can decide it. It goes beyond the prefix-only edits the Boundaries allow. The code and security reviewers found whitespace and line-break changes only.
  - OPTION: rewrap — whitespace and line breaks only
  - OPTION: ask before each — the Boundaries ask first for any edit beyond the prefixes
  - WHY: the gate's lint refuses those lines otherwise

**Every other reason you escalate for:** None. The escalation rests entirely on D3 and D4.

**SHOWN:**
- SHOWN: `.sdlc/function-heat.py` `TOP` is 8, leaving about 19 KB of the 20,000-byte limit — the next module added to `FILES` will probably break `test_function_heat.py`. This is the code reviewer's NIT.
- SHOWN: `[review] sensitive` now lists `train.py` but not `patch_round.py` — the spec chose this. Only `patch_unamended()` and `patch_amended()`, two ~10-line readers that decide nothing about what the landing commit stages, lose full-depth review.
- SHOWN: `.sdlc/REVIEW.md:72` — the rewrap leaves `spec draft's split)` on a short line of its own, and the next line runs on unwrapped. This is a style NIT from the security reviewer.
- SHOWN: `plugins/factory/README.md` — the docs reviewer didn't re-check whether the command table still lists `train` and `resolve` under `landing.py`.
- SHOWN: Nobody ran the three `checks.md` checks, and the reviewers only "expect" them to pass.

**PERSON:**
- PERSON: Run the three `checks.md` sections (docs point to both modules, `landing.py` is shorter by what moved, tests changed only in how they reach a moved name). The person runs them.

**For the person at ship:** Start with `plugins/factory/scripts/train.py` and `patch_round.py`, and with the `factory.train.*` reaches in `landing.py` and `autopilot.py`. Then look at the `[review] sensitive` change in `.sdlc/config.toml` and the `function-heat.py` change. No published interface is touched, and the change has no `Contracts touched` to approve.

- IMPACT: none — it's a pure internal code move with no change anyone holding the previous release receives.

There are no unticked `- [ ]` items, because `notes.md` doesn't exist, so there are no UNDONE lines.

**RECOVER:** The prompt names no irreversible paths, so there are no RECOVER lines.
