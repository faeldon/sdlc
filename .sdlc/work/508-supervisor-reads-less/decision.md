DECISION: ESCALATE

**Why:** The directed rules (R1 a–d, built as R18) are in `orienting.md` and match the person's words. All four reviewers passed, and the round-1 gate record is green. I ran nothing. The one thing a person must settle is D1, which lets the budget ceilings exceed the spec's R8 "never above 45,000 / 31,000" (build 51,000, land 33,000). R8 is a requirement of the approved spec, so relaxing it is a scope call that only the person can make. D3 only repeats D1.

**Open items**
- No CHANGE is open. The only NIT is test's (R18 phrases are pinned by the `checks.md` section alone, not a suite test), which is minor and was filed as a nit.
- docs raised a NIT: the factory README's orienting paragraph doesn't mention that the current conversation comes first. It is low value.

**Decisions to confirm**
- D2 is ticked, and the build follows it as R18.
- ESCALATED: D1: The build exceeds R8's ceilings (51,000 and 33,000 against "never above 45,000 / 31,000"). Build comes out at 56% of its old size rather than under half. Only the person can relax a spec requirement.
  - OPTION: ceilings at the measured sizes (51,000 and 33,000) — keeps R1's assignment to the letter and moves nothing the Design keeps. Departs from R8's caps, and build is not under half its old size.
  - OPTION: move more text out to meet the caps (Step 1's design notes and file list, the mend paragraph, land's *What the loop does*) — meets R8. It breaks the Design's keep list and moves text every landing reads.
  - OPTION: keep the caps and fail the test — honest about the overrun, but the gate stays red.
  - WHY: The Design's own keep list is about 47.3 KB before any pointer, so R1 and R8 can't both hold. The ceiling guards against regrowth either way.
- ESCALATED: D3: It only restates D1's ceilings, so it follows D1's answer.
  - OPTION: keep D1's ceilings (51,000 and 33,000) — consistent with D1's default.
  - OPTION: use whatever D1's answer sets — the person decides once.
  - WHY: D3 only notes that D1 still stands. The person decides both together.

**Every other reason you escalate for**
- ESCALATED: look: `tests/test_skills.py: test_the_factory_build_and_land_skills_stay_under_their_budgets` — its ceilings depart from the approved spec's R8 caps. This is the same choice as D1, shown so the question names the target.
  - RISK: low: the guard is looser than the spec says, so regrowth between 45,000 and 51,000 bytes would go unflagged.

**What the person should see at the landing**
- SHOWN: the hook now prints `orienting.md` whole after every summary, so the context grows by about 1 KB each time — the spec's D2 notes this cost.
- SHOWN: build's `SKILL.md` ends at 56% of its old size, not the hoped-for half — it is the figure behind D1.

**A check only the person runs**
- PERSON: In a supervisor session with the factory read in place, run `/compact`. Check that the hook's output arrived whole (*After a summary*, the file's last section, then the instruction lines), since Claude Code may cap a hook's added context. The maintainer runs it.
- PERSON: Run one `/sdlc-factory:build` on a seed, and one on a change with a hold or a patch. Check that the supervisor `Read`s the side file the condition names and no other. The maintainer runs it.
- PERSON: At the next `/sdlc:retro`, check that `prose.factory_skills.build` and `.land` show the new sizes and their `branches`. The maintainer runs it.

**For the person at ship**
- Look first at `plugins/factory/skills/build/` and `land/` (`SKILL.md` and the side files), the `FACTORY_BUDGETS` ceilings in `tests/test_skills.py`, `cmd_instruct_hook()` in `factory.py`, and `plugins/factory/prompts/orienting.md`.
- No published interface needs the person's approval beyond what the spec lists. R18 was approved in D2, and the person directed it as R1.

- IMPACT: patch — the supervisor reads less, and its picks and conversation rules improve. Nobody holding the previous release has to do anything differently.

There are no undone items: `notes.md` doesn't exist.
