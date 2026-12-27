DECISION: READY

**Why:** All five round-2 reviews are `VERDICT: PASS`, and the round-2 gate (`./check.sh --round --remote`) passed. The one important finding, F3 (REFERENCE.md still said a release that changed nothing leaves no nudge), is fixed. The rest are minor docs and test nits. `decisions.md` has only D1, a `finding` line that asks nothing of the build. I read the files only: I ran no tests, and I did not run `pr-check --setup`, which the landing treats as the person's step.

**Open items:**
- None. F2 (the 90-day `since` in the test could flake at a UTC midnight boundary), F4 and F5 are minor nits. A reviewer weighed them and none reached the filing bar.

**Decisions to confirm:**
- None. No blocking decision is unticked, and no default is open.

**What the person should see at the landing:**
- SHOWN: D1 and `notes.md` — read live on this repo, `land_facts()` reads one page of 100 commits. One author filled that page well inside the 90 days, so `capped` held and nothing was recommended. As specced (R3/R4), a busy single-author repo never gets a recommendation. Setup then asks with no proposed answer, so this is a limit and not a wrong answer.
- SHOWN: The diff touches the sensitive paths `scripts/trackers/` and `scripts/closing.py`. This is why no default was CONFIRMed, and the deep review ran.
- SHOWN: One AGENTS.md guarantee now has an exception, and the spec says the person should approve it as policy. A host on GitHub with `land` unset gets the setup nudge once, even after a release that changed nothing.

**A check only the person runs:**
- PERSON: From the main checkout, run `uv run --quiet --script scripts/sdlc.py pr-check --setup` with your own `gh` login. Check that `facts` reads this repo's base branch, that `recommend` matches `land_advice`, and that `assumed` is `{}`. The builder's live read on this repo found every fact with no `why`. R3 and R5 each have a fake-`gh` test, so this check supplements a test. It does not replace one.
- PERSON: After landing, run `/sdlc:setup` here and answer the landing question. That is this repo's own `land` choice, which nothing in this change makes for it.
- PERSON: `sdlc.py run-cases` for the setup case is a paid run, so you start it.

**For the person at ship:**
- Look first at `scripts/trackers/github.py` (`land_facts`, `_requires_pr`), then `scripts/closing.py` (`land_advice`, `cmd_pr_check --setup`, `_base_line`), then `scripts/sdlc.py` (`land_unchosen`, `setup_nudge`, `cmd_readiness`).
- Then look at `skills/setup/SKILL.md` and `drafts.md`.
- Two policy changes were approved in the spec's *Contracts touched*, and are built as specced:
  - 532 R16 changes. Setup's own `allowed-tools` now grants `pr-check --setup`, and `ALLOW_RULES` still has none.
  - `complete` and `setup_nudge()` now share `drift_pending()` or `land_unchosen()`.

- IMPACT: minor — setup now asks the landing question, `pr-check --setup` is new, and a host on GitHub with `land` unset is nudged once. No key is renamed or dropped.

- UNDONE: `land_facts()` reads one page of 100 commits (spec R3). On this repo, read live, one author filled that page well inside the 90 days, so `capped` held and `land_advice()` recommended nothing. A busy repo with one author gets no recommendation. A follow-up could read further pages until the window ends or `LAND_TEAM` people are seen, whichever comes first. → seed: land_facts reads further commit pages until the 90-day window ends or two authors are seen
