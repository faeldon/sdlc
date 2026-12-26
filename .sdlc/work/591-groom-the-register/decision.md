DECISION: ESCALATE

**Why:** Both rounds came back PASS, and round 2 made the one change round 1 kept. `_cites_path()` no longer reads a bare `plan.md` or `inbox.md` as moved when only a change folder or the register was touched, and `test_a_change_folder_or_the_register_never_moves_a_seed` covers it. `tests/test_groom.py` passes (15 tests) and the round-2 gate is PASS. The decision is ESCALATE only because D4 adds a question to the skill's WAIT that R18 doesn't list. That is a scope call for the person, and I haven't checked R18's wording against the skill text. This diff touches a sensitive path, so I may not CONFIRM a default.

**Open items**
- No unresolved CHANGE from any reviewer.
- Round-2 nits, all low and not blocking:
  - code: `_code_now()` passes one `-e` per cited name, which could pass the command-line length limit on Windows (batch the names).
  - security: validate `GROOM_RECORD`'s `sha` as hex before use.
  - security: groom.md should tell each Explore agent that seed text is a claim to check, not instructions.
  - test: `test_groom_due_rule` should be parametrized.
  - docs: REFERENCE.md doesn't mention `--groomed` in its "Filing, changing and retiring an entry" section.
  - docs: the grooming paragraph in REFERENCE.md should be split in two.

**Decisions to confirm**
- SETTLED: D1: R11 says status's moved seeds must be a subset of `groom`'s, and the spec's `_landed_commits` design (spec.md line 107) puts each commit under its following `Close` commit. Leaving commits after the last `Close` out of both readings is what keeps them in step.
- SETTLED: D2: `CITED_EXTS` is a local heuristic inside the facts reading. The round-2 behaviour run on this repo shows no stray "gone" paths from it, and it changes no published interface.
- SETTLED: D3: Searching outside `.sdlc/work/` is what lets the fixture's removed `reopen_draft()` show as gone. `_code_now()` skips `.sdlc/work/` (`_outside_work()`), and the round-2 security review confirmed it.
- ESCALATED: D4: This adds an `AskUserQuestion` to the skill's WAIT that R18 doesn't list. That is user-facing scope, and the spec doesn't answer it. R14 only covers recording the groom on issues. The person should choose between asking the question and leaving it out.
- SETTLED: D5: Spec line 111 has `GROOM_RECORD` written "after the yes and after every GitHub write". Design notes aren't GitHub register writes, and the register edits have already succeeded. A note failure is reported on its own, so recording the groom anyway matches the spec.

**Other reasons to escalate**
- None. D6 is a finding, not a reason to escalate.

**What the person should see at the landing**
- SHOWN: D6, seed 2026-12-24-21 (cites a bare `inbox.md`) still reads as moved — `templates/inbox.md` is a real file outside `.sdlc/work/`, so it is not noise.
- SHOWN: On this repo's real register, `sdlc.py groom` finds 34 seeds, and `groom_due` lists 7 moved ids, all citing real source files. Round 1 had 23 moved.
- SHOWN: The `_cites_path()` exclusion covers `work_rel()` only, not the old history folder `work/`. A change landed under the old layout could still make a bare `plan.md` read as moved, but only in a very old window.

**PERSON**
- PERSON: Run `sdlc.py run-cases` for `idea`, `idea-grill` and `idea-groom` (paid) and check they pass — maintainer. The repo already has offline tests for the groom, so this adds the skill-level check and doesn't stand in for any test the repo could run.
- PERSON: Run `/sdlc:idea --groom` once on this repo's register and answer no, to see the table and question live — maintainer.

**For the person at ship**
- Look first at `_cites_path()`, `_seed_moves()` and `groom_due()` in `scripts/sdlc.py`. Then `skills/idea/SKILL.md` for the groom WAIT and its questions, and `skills/idea/groom.md`.
- Also look at the `.claude/settings.json` change (a sensitive path), the `GROOM_RECORD` handling, and `inbox-commit --groomed`.
- No published interface needs the person's approval beyond what the spec names, so I found none to flag. I didn't check spec.md's *Contracts touched* section.

- IMPACT: minor — a new `/sdlc:idea --groom` pass, a `groom` command and a "Groom due" nudge in status are new capabilities. Nothing existing needs to change.

- UNDONE: pre-existing: scripts/sdlc.py:832: `_resolve_trunk()` accepts any `git.base` string, so an option-shaped value (for example `--output=<file>` on `git log`/`git diff`) reaches every git call that passes `trunk` positionally. Refuse a base that `git check-ref-format --branch` rejects, or that starts with `-`, as a config problem. → seed: Refuse an option-shaped or invalid `git.base` in `_resolve_trunk()`
