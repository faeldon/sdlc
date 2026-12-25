DECISION: READY

**Why:** Every requirement is built, and round 2 is all `VERDICT: PASS`. Round 2 fixed both findings kept from round 1: the folded `Sdlc-Counted` trailer crash in `retrospectives()` and the stale docs in `AGENTS.md` and `REFERENCE.md`. The tests and the gate passed in round 2, and `build/round-2.gate.md` reads `GATE: PASS`. The code reviewer, though, couldn't run tests in round 2 because the machine's slots stayed short. Only minor nits remain. The changed push, `setup-commit` and drop contracts are the ones the approved spec's *Contracts touched* names. The builder's person-run items are the live GitHub run and the paid `run-cases`. The repo already covers the pull-request paths with tests (165 pass), so neither stands in for a test the repo could run.

**Open items:** None. The nits below are not CHANGE findings.
- Code reviewer: `drop_clause()` in `scripts/closing.py:3582` builds the issue number with `int(branch.split('-')[0])`. `names_change()` would match the other call sites.
- Test reviewer: the final `grep` in `checks.md` `## pr-check` runs over the whole JSON, so it is brittle.
- Security reviewer: `ls-files --stage` at `scripts/closing.py:4733` needs `--literal-pathspecs`.
- Docs reviewer: ragged lines at `REFERENCE.md:849` and `REFERENCE.md:2200`, and noisy AGENTS.md rewrapping.

**Decisions to confirm:** D1 is ticked ("wait and resume later"). D2 to D5 are builder findings, not blocking decisions.
- D2 (no test evidence in round 1) was overtaken by round 2's gate and tests.
- D3 and D4 are for information only.
- D5 is covered by the SHOWN line below.

- SHOWN: the change folder `.sdlc/work/554-retro-setup-drop-through-pr/` is untracked on the branch (D4 and D5), so the landing must stage it with the change — a commit that leaves it out would lose the record.
- SHOWN: in round 2 the code reviewer couldn't run anything, and the other reviewers ran only targeted tests (`pytest tests/test_record_pull_request.py`, 165 passed). The `checks.md` sections `pr-check` and "Its limits" were read but not run. The gate is green.
- SHOWN: the spec says a PR-mode drop makes no commit and is recorded on its issue alone, with the branch's tip kept under `refs/sdlc/dropped/<NNN-slug>`. `dropped_changes()` therefore doesn't see such a drop. The person approved this in R1 and R2 of `decisions.md`.

- PERSON: in a scratch GitHub repo with `land = "pr"` and a protected base branch, the maintainer runs a retrospective, a setup refresh and a drop once each. They check each pull request and the closed issue.
- PERSON: the maintainer runs `sdlc.py run-cases` for the retro, setup, close and drop skills. It is a paid run.

**For the person at ship:**
- Look first at `scripts/closing.py`: `_record_pr()`, `_push_record()`, `_drop_record_branch()` and `_tree_with()`.
- Then look at `scripts/sdlc.py`: `retrospectives()` and `window_start()`.
- The published interfaces touched are the push invariant, the `setup-commit` behaviour and the drop record. All three are named in the approved spec's *Contracts touched*. The edits to `AGENTS.md` are covered by the same approval.

- IMPACT: minor — a host with `land = "pr"` can now take a retrospective and a setup refresh through a pull request. A drop there is recorded on its issue. Nothing existing breaks.

There are no unticked `- [ ]` items in `notes.md` (the file doesn't exist), so there are no UNDONE lines.
