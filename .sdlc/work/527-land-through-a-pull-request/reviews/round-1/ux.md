VERDICT: CHANGES

- CHANGE: scripts/sdlc.py:4970: a proposed change reads only `waiting on review` in `status` and on the board, with no command. Only a later `/sdlc:close NNN` can learn that GitHub merged it, and `skills/close/SKILL.md:61` (no number given) and `skills/status/SKILL.md:184` pick changes by their `→ /sdlc:close` line, so both now skip it. Keep "waiting on review" and name the next step, e.g. `waiting on review: /sdlc:close NNN once it has merged`.

- DECISION: [default: spec] With auto-merge refused or off, what should `status` and the board say? Assuming they say a person has to merge it.
  - OPTION: `auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close NNN`, read from the record's `seen.auto_merge` — the one person who can move it is told; a longer line, only as fresh as close's last reading
  - OPTION: keep `waiting on review` — shorter; after approval nothing merges it, and only close's own report said so
  - WHY: `proposal_said()` ignores `seen.auto_merge`, so this wait can look like the normal one forever, and R26 doesn't say what this case shows

## Notes

**What I read**
- Both screenshots, the intent, spec, decisions and gate record. The gate passed (round scope, `./check.sh --round`); the lines I read give no test count.
- The record's words (`proposal_said`, `_close_line`, `next_action`), the board's card and drawer code, and the close and drop skills with `pull-request.md`.
- The `_close_pr` paths, the close questions, `pr-check`, the factory's refusal and REFERENCE.md's new section.

**States the screenshots don't show**
Neither screenshot holds a proposed change, so I judged every proposal state from code: not opened yet, waiting, behind, conflicting, closed, merged, wrong shape, and GitHub unreadable.

**Smaller findings**
1. `scripts/closing.py:2901`: "removes its worktree and branch, and says so on nothing else" is hard to parse. "and writes no `Close` record on the base branch" says it.
2. `scripts/sdlc.py:4959`: the wrong-shape line gives `sdlc.py close NNN --unrecorded`, which run by hand skips close's question and isn't on anyone's PATH. `/sdlc:close NNN` leads to the same finish through the skill.
3. `scripts/board.html:1136`: the waiting words are in the card body only. A collapsed card hides them, including "pull request closed" and "conflicts", which need the person.
4. `scripts/board.html:1093`: the drawer adds a "Pull request" button but not the waiting words or the next step.
5. `scripts/closing.py:3177`: when the base branch check already fails, `pr-check` still reports `closes` as `met` although it never looked. It should say `unknown`.

**Done well**
The refusals and waits say what happened, what was left untouched and what to do next. Examples are the rebase conflict, a commit someone else pushed to the branch, and an unreadable pull request. A closed pull request names both ways on. The factory's refusal gives the exact by-hand commands.
