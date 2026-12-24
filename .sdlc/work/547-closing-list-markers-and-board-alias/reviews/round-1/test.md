VERDICT: PASS

## Notes

- NIT: scripts/board.py:518: no test covers a GitHub-numbering tracker with no `issues_url`, where no card should link; `docs/CONTRIBUTING.md` now promises that {tests S low}

**Coverage (read from the diff, not run)**

- **Outcome 1:** `test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused` covers all six shapes the intent names, plus CRLF, blockquote, nested markers, decimal and hex entities, and link text.
  - The `fixes [#12](URL)` case needs the new fixed-point loop in `defused()`.
  - The `* #12` case was already quoted before this change, because `*` was in the old character class. It documents the behaviour and is not one of the intent's six shapes.
  - The new cases in `test_prose_with_no_pair_is_sent_as_it_is` cover what should stay unchanged.
- **Outcome 2:** `test_the_issue_link_reads_the_remote_as_the_tracker_does` would fail without the change for the alias URLs, since the old pattern read only `github.com`.
  - It also covers plain `github.com` remotes, a GitLab alias, `notgithub.com` and a three-segment path.
- **Outcome 3:** the same test asserts that the fake `ssh` log holds only `-G <host>`, and only once across two polls. The board's existing no-write tests are unchanged.
- **Decisions:** D1 and D2 are the builder's defaults, and I raise nothing against them.

**Checks:** there is no `checks.md`, so there are no acceptance checks to judge.

**Run:** I ran no tests.
- The gate record (`build/round-1.gate.md`, `./check.sh --round`, `Scope: round`) shows `GATE: PASS` on attempt 2.
- Attempt 1 failed with `1 failed, 8067 passed, 108 skipped in 480.10s (0:08:00)`. The failure was `test_every_module_cache_is_reset_or_named`, and `tests/in_process.py` now resets `board._ISSUES`.
- Attempt 2's recorded output tail does not include a test count.
