DECISION: READY

**Why:** The change builds the retrospective half of 625. Step 2 has a process-pass paragraph. Step 3 has a **Tune** disposition. Step 7 has a conditional end line that is left out when no figure argues against a setting. `docs/REFERENCE.md` gets one sentence. All three round-1 reviewers returned PASS. The test pins each piece, and the builder showed it fails without them. I did not rerun the tests. The gate record shows PASS. The factory half is not built, as the person decided in D1 (`→ decided:`). It is filed as seed 2026-12-27-17 in `entries.md`, which close files.

**Open items**
- None open. Round 1 found no CHANGE.
- The nits (code: the test pins exact phrases; docs: the REFERENCE sentence could say `/sdlc:retro`) are minor. There is no `notes.md`, so nothing is carried.

**Decisions to confirm**
- D1 is ticked, answered by the person: ship the core half now and file the factory half as a seed. The build follows it.
- There are no open defaults.

**What the person should see at the landing**
- SHOWN: The Outcome's factory bullets are not met by this change. `/sdlc-factory:tune` does not yet name `/sdlc:setup tune`, and the retrospective does not name `/sdlc-factory:tune` for `.sdlc/factory.toml` keys. D1 chose this, and seed 2026-12-27-17 carries it. 616 has already landed, so the seed can be built straight away.
- SHOWN: The remote gate mirror's GitHub Actions budget runs out today (2026-12-27). Gates then fall back to this machine.

**For the person at ship**
- Look first at `skills/retro/SKILL.md`: Step 2's last paragraph, Step 3's **Tune** disposition and Step 7's end line. Then `tests/test_skills.py::test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting`.
- No published interface is touched. No `retro.py`, config key or WAIT term changes.

- IMPACT: patch — a retrospective report may now end with one extra pointer line to `/sdlc:setup tune`. Nothing anyone holding the previous release has to do changes, and no command or key is added.

There are no unticked `- [ ]` items in `notes.md` (the file doesn't exist), so no UNDONE lines are needed. No irreversible paths were named, so no RECOVER lines are needed.
