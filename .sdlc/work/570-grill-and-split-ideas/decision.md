DECISION: READY

**Why:** The reviewers found code or a test for every one of R1–R14, and the code, test and docs reviewers all gave PASS in round 1. The gate record shows `./check.sh` green (9,912 passed, 89 skipped). The build is skill prose, tests, one eval case and docs, with no `sdlc.py` change. The two things only a person can run are the paid `idea-grill` case and a hand run of the grilling. Neither stands in for a test the repo could run, because the spec's structural tests and the `STOP_CASES` pins already cover the case's shape. I read the reviewers' reports and the builder's notes, not the build itself.

**Open items**
- None. All three reviewers gave PASS and none raised a CHANGE.
- Minor nits were raised but are not in `notes.md`:
  - `skills/idea/SKILL.md:194`, from the code reviewer: say outright that `next-entry` spends no ids.
  - `tests/test_skills.py:1425`, from the test reviewer: the plain "Write" substring match is loose.
  - `docs/REFERENCE.md:1090`, from the docs reviewer: it doesn't say that one yes can file several ideas.

**Decisions to confirm**
- There is no `decisions.md`, so no blocking decision or default is open.

**What the person should see at the landing**
- SHOWN: Where a round's reply answers only some numbered decisions with no `yes`, the builder has the unanswered ones asked again next round. Silence is never recorded as the person's decision. The spec was silent here, so this is the builder's call.
- SHOWN: The `NOTICE` credit names "Matt Pocock's grilling skill" with no link and no licence claim. The builder couldn't check either.
- SHOWN: The builder also edited `docs/CONTRIBUTING.md`, which the spec didn't ask for. Its side-file row said a side file is read only when the script says so. It now also covers `grill.md`, which is read on the person's yes.

**A check only the person runs**
- PERSON: Run `sdlc.py run-cases --case idea --case idea-grill` (paid), the maintainer. `idea` should still end at its filing question with no offer. `idea-grill` should end at `Grill it before filing?` with nothing written.
- PERSON: In a `claude --plugin-dir <path-to-clone>` session, give it a thin, many-part idea and take the offer, the maintainer. Then answer no once and check that `git status` is clean.

**For the person at ship**
- Look first at `skills/idea/SKILL.md` (Step 1's offer, Step 3's split and notes table, Step 4's two new questions, Step 5's `--notes` per entry), then at the new `skills/idea/grill.md`.
- Next, the new tests: `test_idea_grants_explore_alone`, `test_the_grilling_writes_nothing_and_asks_no_dialog` and `test_idea_files_a_split_behind_one_question` in `tests/test_skills.py`, and `test_a_split_s_after_line_names_a_sibling_filed_with_it` in `tests/test_bugs.py`.
- The one published interface touched is the skill's WAIT, widened from one entry to several. The approved spec's *Contracts touched* names it.
- IMPACT: minor — `/sdlc:idea` can newly offer a grilling and file several ideas behind one yes; nothing existing changes.
- IMPACT: minor — a clear idea is filed exactly as before.

- IMPACT: minor — the new behaviour is only offered, never forced.

(The proposed release impact is the line below.)
- IMPACT: minor — someone on the previous release can newly be offered a grilling before filing and file a split of several seeds in one commit; the single-idea path is unchanged.

**Each undone item's disposition**
- `notes.md` is absent, which the builder says means it holds nothing. There are no unticked items, so there are no UNDONE lines.
