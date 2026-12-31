VERDICT: PASS

## Notes

All 18 requirements have code, and every claim I checked holds. R1–R15 each have a test that fails without the code, and the builder's report gives a broken run for each. R16–R18 are covered by the three `checks.md` sections. Those are grep checks that only an edit removing the prose could fail. I read them but did not run them.

- **Correctness.**
  - `unowned_proposals()` follows the spec.
    - Ownership (R4): `_owned_branch()` returns early for a fork, and `RECORD_BRANCH_RE.fullmatch` is used because the pattern has no anchors.
    - Counted, not listed (R5): the first rule that applies decides, with `reviewed = approved or not review_required`.
    - Steps (R6): the table's cells are in `_unowned_step()`. Only a behind pull request reaches its last branch, because an approved one with auto-merge on that isn't behind is counted first.
    - Cleaning (R7): non-`int` and `bool` numbers are refused. `_plain_words()` collapses whitespace before dropping unprintable characters, so a `\n` becomes a space, not nothing.
  - The builder found a real gap in the spec and fixed it in `for_status()`. Without the fix, `intake`'s cache write dropped `status`'s cached readings, so the next `status` asked GitHub again. The fix keeps a reading while close's record still names it, so the cache stays bounded by that record. D2 already puts this to the person, and the R12 test covers it.
- **Contract.**
  - Core still never calls `gh`.
  - The board builds every node with `h()`, links only `https://` URLs, and copies a command only through `copyable()`.
  - `PR_CACHE` was already on the list of writes with no WAIT, and `intake` writes it through the same `for_status()`.
  - `test_proposal_lifecycle.py`'s `PASSES_ON` gains a line for the new read of the record.
  - Forks are kept out of `remote_proposals()` and of `_say_others()` in `land_record.py`, which was the second caller the spec found.
- **Done well.**
  - `listed_of()` keeps `proposal_of()` unchanged, so close and `proposal()` read exactly what they read before.
  - The older-listing fallbacks (R11) sit in one place, `_auto_on()`.
  - The intake test checks the null case both ways: landing locally, and a tracker with no `open_proposals`.
- **On D1.** It is reasonable to read R15's "the counts" as one total for `quiet`. Triage reports only `yours` and `note`. It is already raised as D1, so I raise nothing more.

- NIT: scripts/pr_reading.py:209: `for_status()` now reads close's record a second time (`sdlc.proposals(home)`), right after `asked()` has read it. Passing the record through, or reading it once, would save a file parse on every `status` and `intake` run {refactor S low}
- NIT: scripts/sdlc.py:18112: `_unowned_lines()` prints `p['url']` as the tracker gives it, while the board checks for `https://` first. The URL comes from GitHub, not from the pull request's author, so this matters little, but status and the board could share the same check {robustness S low}

**What I ran:** 44 of the change's tests passed, in `tests/test_pr_reading.py`, `test_intake_counts_the_pull_requests_waiting` and `test_a_fork_s_retro_branch_is_no_teammate_s_retrospective`. The `-k` filter on `tests/test_pr_reading.py` didn't match every new test there. For the rest I relied on the gate record `build/round-1.gate.md` (PASS, `Scope: round`). I did not run the gate, the whole suite or any `checks.md` section.
