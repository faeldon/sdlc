VERDICT: PASS

Both acceptance checks should pass, the size and test targets are met, and `sdlc.py retro` is unchanged. The end-to-end path is a prose cut to one skill, so I checked what the spec promises rather than running a retro.

## Notes
- **`sdlc.py retro` prints what it printed before:** I expect it to pass. `git diff --quiet` of `scripts/` and `templates/` against the base exits 0 (I ran the same command).
- **Steps 4 to 7 keep their words:** I expect it to pass. The text from `## Step 4` to the end is byte-identical to the base (`cmp` exits 0).
- **Size:** `SKILL.md` is now 33,332 bytes, down from 48,282. That is 14,950 smaller, against the required 11,000, and under the 37,500 ceiling.
- **Budget test:** `test_retro_s_skill_stays_under_its_budget` exists and passes.
- **Gate:** the round-1 gate record (`build/round-1.gate.md`) is PASS. I did not run the gate again.
- **Not checked:** I did not compare each rule in the intent's "must survive" list against the new skill text. That check belongs to the code and docs reviewers.

## Evidence
I read `intent.md`, `checks.md` and the round-1 gate record, and listed the diff against the rebase base. It touches `skills/retro/SKILL.md`, `docs/REFERENCE.md` and the tests (`tests/test_skills.py`, `tests/test_retro.py`, `tests/static_gate.py`) plus the change's own folder. Nothing in `scripts/` or `templates/` changed.

I ran `git diff --quiet` on `scripts/` and `templates/` against the base, and it exited 0. Byte counts came from `wc -c`: 33,332 now, and 48,282 for the base file extracted with `git show`. I extracted Step 4 to the end from both versions and `cmp` reported them identical.

`pytest tests/test_skills.py -k retro` gave 46 passed. Two of my shell commands failed first on a zsh `$B:` substitution quirk in my own command, and I reran them with `${B}`.
