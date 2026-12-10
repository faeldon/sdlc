I've dealt with all four kept changes and both nits. Most important: answer 3 in `notes.md` no longer says the escapes don't follow the version. It now says this data can't settle that.

The reviewer was right about the data. I rebuilt the scratch clone outside the repo and recomputed. 48 of the 51 changes on plugin 1.12.0 had 3 days or fewer between closing and 2026-12-07, and none had 15. My earlier "within 15 days" column therefore compared the older changes' weeks with 1.12.0's few days.

**Kept changes**
- **notes.md, answer 3:** The table now shows both measures with their n, and they point opposite ways:
  - **Counting every escape to 2026-12-07:** 1.10.0 is 2/36 (0.06), 1.11.0 4/26 (0.15), 1.12.0 7/51 (0.14), and changes with no version recorded 13/83 (0.16). This understates 1.12.0, because its changes had days where the others had weeks.
  - **Counting only the first 3 days after each change closed:** 1.10.0 is 2/36 (0.06), 1.11.0 1/26 (0.04), 1.12.0 7/36 (0.19), and no version 8/83 (0.10). These match the reviewer's numbers. This overstates 1.12.0, because all 7 of its escapes were filed during the one-day sweep on 2026-12-04.
  - **The new conclusion:** whether the rise follows the version is open. A fair comparison needs 1.12.0's changes to age, or the sweep's bugs set apart. Even then, the plugin and Claude Code versions moved together and can't be told apart.
- **notes.md, the cause paragraph:** It no longer puts most of the 0.39 down to how the rate is counted and the sweep. It lists three known factors and says how the 0.39 splits between them is unknown:
  - 13 of the 20 escapes came from changes closed before the window.
  - 19 of the 20 were filed on one day.
  - 1.12.0's changes may escape more often, which this data can neither confirm nor rule out.
- **notes.md, line 67:** I softened its "the rise is a sweep" claim the same way.
- **notes.md, recommendations:** I added one more unticked item. The retrospective should compare escape rates by plugin version only over an equal period after each change closed, and only once every version has had that period.
- **REVIEW.md, the agent-reply bullet (code and docs reviewers):** it now says "Code in `plugins/factory/scripts/` (`evidence.py`, `factory.py`, `landing.py`)" instead of "`factory.py` code".
- **REVIEW.md, the two-versions bullet (docs reviewer):** I took "the board" out of the list of long-lived processes, since it reloads its scripts from disk.

**Nits**
- The notes no longer say "one or two changes" per version. They name the three changes behind 1.12.0's 7 escapes and the two behind 1.11.0's 4.
- The REVIEW.md bullet now tells the reviewer what to do: "A fault the mend can't fix stops the run: raise it as a CHANGE, never as a nit."

`plan.md` is unchanged; as a Tier 1 change touching two files it has none. The acceptance check for the REVIEW.md bullet titles still passes, and the doc tests pass (137 passed). The scratch clone is deleted.

No decisions raised.

- UNTESTABLE: none

## Evidence

$ tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A reader of what an agent writes, built for one shape.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A state an off-path end leaves that no step clears.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**A commit that stages what the change didn't write.**" && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**Two versions of the plugin's code in one run.**"
$ uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
