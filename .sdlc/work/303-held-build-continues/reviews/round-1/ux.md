VERDICT: CHANGES

- CHANGE: plugins/factory/skills/build/SKILL.md:490: after `hold.answer` the person is told only `held until <numbers> land, then its run starts`, so they may close the session expecting the build to happen on its own; have the report also say that it starts by itself only while this session stays open, and that otherwise they run `/sdlc-factory:build NNN` once those land, which asks no question
- CHANGE: plugins/factory/skills/build/SKILL.md:499: when `hold --wait` returns at its two-hour bound with the hold still waiting, "run Step 0 again" reaches line 195 (`released.starts` false: show why, run `fresh`, ask `start`'s question), which contradicts "run `hold <NNN> --wait` again" and can ask the approved question again; say to read the wait's own `released` first and, when it still waits, rerun the wait with no Step 0, `fresh` or question

- DECISION: [default] Should `/sdlc:status` and the board still say `starts its approved run, with no question` when it will in fact ask (a wait was dropped, or the base branch's gate or factory config changed)? Assuming yes, keep R9's wording.
  - OPTION: keep R9's wording — matches the approved spec and keeps core from judging the release; in those cases the person is promised no question, then gets one with the reason
  - OPTION: add "unless something changed since your yes" — never overpromises; a longer line on every released hold, and it still doesn't say what changed
  - WHY: the person isn't stuck, since the build shows why before it asks, and nothing starts unapproved

## Notes

**Read**
- Both screenshots, 1280×800 and 390×844.
- `intent.md`, `spec.md`, `decisions.md`, `build/round-1.md` and `build/round-1.gate.md`. The gate passed on attempt 2; its tail shows no test count (attempt 1 had 4928 passed, 1 failed, 30 skipped).
- `factory.py`: the question, preview, release, wait and hold code.
- `landing.py`'s `released_by()`, `held_step()` in `sdlc.py`, both changed skills, and the README's hold paragraphs.

**States not shown in the screenshots**
- Neither screenshot has a held card, so I judged the waiting, released and plain-hold wording from `held_step()`. The visible layout shows nothing altered by this change.
- I judged the dialog, refusals and landing report from the script and skill text. I ran nothing.

**Smaller findings**
1. `landing.py:2007` sets `released_problem` when the released holds can't be read, but the train's exit JSON gathers only `released` and the land skill's Step 4 never names the problem. A failed read looks the same as "nothing released".
2. `build/SKILL.md:189` says that if `--release` or `fresh` refuses, "the next `/sdlc-factory:build NNN` asks". A refused `--release` spends nothing, so the next run may start without asking.
3. `hold --wait` keeps waiting while any change is still open, so a person with two waits doesn't hear that one was dropped until the other closes.
4. `land/SKILL.md:366` says the run starts "in the supervisor session waiting on it, or with `/sdlc-factory:build NNN`". The person can't tell whether a session is waiting. Say to run the command only if that session has ended.

**Done well**
- The hold's answer names what it approves (`yes, build once <n> land`) and carries the same run preview as `yes`.
- The question lists up front the cases that will stop and ask.
- The plain hold stays available as a clearly worded typed answer, `hold until <n> land, then ask me`.
