I built the retrospective half of 625. The factory half isn't built: `/sdlc-factory:tune` comes from 616, which hasn't landed, so nothing on this branch can call it. That needs your decision, below. The work is uncommitted, and the full gate passed again (remote run 52061261390).

**What changed**
- **The retrospective's process pass** (`skills/retro/SKILL.md`, Step 2): a new last paragraph. A figure the retrospective's counts already hold that argues against a `.sdlc/config.toml` setting becomes a finding naming the key, its value and the figure. Its disposition is `/sdlc:setup tune`, "never a seed and never a proposed value". The figures:
  - gate seconds and slot waits against `commands.check`
  - round checks a landing put back against `commands.round_check`
  - landings by how they were gated against `commands.land_rest`
  - stops far past their target against `metrics.stop_allowance`

  The pass reads no tune output, and a small `n` argues against nothing. Review depth stays with the existing paragraph that files it as a seed, so the two rules don't conflict.
- **Step 3**: a fourth disposition, **Tune**, beside Seed, Intent and Dropped. It writes nothing.
- **Step 7**: a new conditional end line, `<n> setting(s) the figures argue against: run /sdlc:setup tune to see their figures and propose values.`, left out when the pass found none.
- **No `retro.py` change.** The counts already carry these figures, so the pass never reads tune's whole output.
- **`docs/REFERENCE.md`**: one sentence in the `/sdlc:setup tune` section saying a retrospective points there.

**Test added:** `test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting` in `tests/test_skills.py`. It pins the Step 2 paragraph, the Tune disposition and the exact Step 7 line with its condition. It failed before the skill text existed, on its assertion.

**Proof it can fail:**
- **The end line:** with the Step 7 line removed, the test failed on the end line's assertion; I put it back and it passed.
- **The process pass:** with "disposition is tune…" changed to "disposition is a seed proposing the value", the test failed (`AssertionError: never a proposed value`). That run showed that "never a seed" on its own also matches an older Step 2 line ("never a seed per test"). So the test now pins the whole phrase, "tune: `/sdlc:setup tune`, never a seed and never a proposed value". I restored the text and the test passed.

**Tests run:** the retro tests (`-k retro`) passed, 41 of 41, and ruff check and format are clean on the test file.

**Docs searched for restated lists:** the search found that REFERENCE.md doesn't list the retrospective's end lines, and that RETRO-SCORECARD.md's disposition list covers insights, not pass findings. Neither needed a change. The intent asks that REFERENCE.md change only if it lists the end lines, and it doesn't; I added the sentence because its tune section is where a user would look for what points to tune.

**Not built:** the factory's tune pointer, and the retrospective naming `/sdlc-factory:tune` for `.sdlc/factory.toml` keys. 616 (`616-factory-tunes-its-settings`) is at `stage: test`, uncommitted in its own worktree, and `depends_on:` here is empty. The intent's constraint says "land 616 first, or the line names a command that isn't there yet."

**Gate budget:** the gate warned that the remote gate mirror's GitHub Actions budget runs out today, 2026-12-27; raising it by $162 would carry it to 2027-01-01. Once it runs out, gates fall back to this machine.

- DECISION: [blocking: scope] The factory half needs 616's `factory.py tune` and its skill, which aren't on this branch's base. Wait for 616 to land and resume this change on top of it, or ship the core half now and file the factory half as a seed? Recommend waiting for 616.
  - OPTION: wait for 616, then resume on it — one change meets the whole Outcome, as the intent planned; 625 is held until 616 lands
  - OPTION: ship the core half now; file the factory half as a seed in `entries.md` — the retrospective's pointer lands sooner; the two tunes still don't point at each other until a second change
  - WHY: the intent's constraint says to land 616 first, and 616 is already at `stage: test`, so the wait should be short
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py -k "retro"
$ uv run --group dev ruff check tests/test_skills.py
$ uv run --group dev ruff format --check tests/test_skills.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 625
$ git grep -n -i "No test times\|setup tune\|disposition" -- README.md docs/ guide/
```

625 now ships only the retrospective's pointer to `/sdlc:setup tune`, and the factory half is filed as a seed, as D1 decided. The full gate passed (remote run 52063067596).

616 has landed on main since D1 was asked (`213d9395 Close 616-factory-tunes-its-settings`). The new seed can be built straight away, with no wait.

**Built this round:** `.sdlc/work/625-tunes-are-pointed-to/entries.md` holds a new seed, `[2026-12-27-17] [idea]` "The factory's tune and the retrospective point to each other's tune". It asks for two things 625 leaves out:
- `/sdlc-factory:tune` ends its report naming `/sdlc:setup tune` when `sdlc.py tune` holds figures for `commands.check`, `commands.round_check`, `commands.land_rest` or `[review] sensitive`. It reads them through `sdlc-path` and never edits `.sdlc/config.toml`.
- The retrospective's process pass also names `/sdlc-factory:tune` when the setting its figures argue against is a `.sdlc/factory.toml` key.

The id came from `sdlc.py next-entry`, and `sdlc.py vet` reports no problems. Close files the seed. I didn't touch the register.

**Unchanged from round 1:**
- **The process pass** (`skills/retro/SKILL.md`, Step 2): a figure the counts already hold that argues against a `.sdlc/config.toml` setting becomes a finding naming the key, its value and the figure. Its disposition is `/sdlc:setup tune`, never a seed and never a proposed value. Review depth stays with the existing paragraph that files it as a seed.
- **Step 3**: a fourth disposition, **Tune**, which writes nothing.
- **Step 7**: the end line `<n> setting(s) the figures argue against: run /sdlc:setup tune to see their figures and propose values.`, only when the pass found one.
- **`docs/REFERENCE.md`**: one sentence in the `/sdlc:setup tune` section saying a retrospective points there.
- **No `retro.py` change**, since the counts already carry the figures.

**Test:** `test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting` in `tests/test_skills.py` pins the Step 2 paragraph, the Tune disposition and the Step 7 line with its condition.

**Proof it can fail (round 1):**
- **The end line:** with the Step 7 line removed, the test failed on the end line's assertion; restored, it passed.
- **The process pass:** with "disposition is tune…" changed to "disposition is a seed proposing the value", the test failed (`AssertionError: never a proposed value`). The test now pins that whole phrase, because "never a seed" alone also matches an older Step 2 line. Restored, it passed.

**Tests run:** the retro tests (`-k retro`) passed, 41 of 41, and ruff check and format are clean on the test file.

**Gate budget:** the gate warned again that the remote gate mirror's GitHub Actions budget runs out today, 2026-12-27; raising it by $162 would carry it to 2027-01-01. Once it runs out, gates fall back to this machine.

- BUILT: D1: shipped the core half only (the retrospective's process pass, Tune disposition and end line naming `/sdlc:setup tune`), and filed the factory half as seed 2026-12-27-17 in the change's `entries.md`
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py -k "retro"
$ uv run --group dev ruff check tests/test_skills.py
$ uv run --group dev ruff format --check tests/test_skills.py
$ uv run --quiet --script scripts/sdlc.py vet
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 625
$ git grep -n -i "No test times\|setup tune\|disposition" -- README.md docs/ guide/
```
