VERDICT: PASS

Each requirement has a test that would fail without it, and I found nothing that blocks. I read the gate record and the diff. I ran no tests myself.

## Notes
- **Gate:** `build/round-1.gate.md` shows `GATE: PASS`. Attempt 2 ran `./check.sh --round --remote`, scope round, exit 0. The builder also reports the full `check` passing earlier with no edit after it.
- **Paging (R1):** the five new tests in `tests/test_pull_request.py` each cover one stop condition.
  - **Stopping on a team:** `test_land_facts_stops_once_a_team_is_seen` reads one page and is not capped.
  - **Second author:** `test_land_facts_reads_a_second_author_on_page_two` reads pages 1 and 2.
  - **Window's end:** `test_land_facts_reads_one_author_to_the_window_s_end` finds one author, not capped, and the advice says `local`.
  - **The cap:** `test_land_facts_says_a_count_stopped_at_the_cap_is_capped` makes exactly `LAND_PAGES` reads and sets `capped`.
  - **Core's call:** `test_core_asks_the_tracker_for_a_team_s_worth` pins `enough=LAND_TEAM`.
  - **Fake `gh`:** `tests/conftest.py` now serves `page=`, so these tests exercise real paging. The builder reports each was red when its stop condition was removed.
- **Refused base (R2):** `test_a_base_branch_setup_must_ask_for_is_missing` is parametrized over a refused base and a repo with no `main`. Both are `missing` and required, and `complete` and `ready` are false. `test_setup_asks_for_a_base_branch_unset_or_refused` pins that Step 2 asks on both `unset` and `refused: <why>`, and says why. Step 3's rule to always replace a refused `[git] base` line has no test. The pin covers Step 2 only.
- **Resending a post (R3):** two tests, `test_a_stopped_verdict_is_posted_over_an_older_one` and `test_stopped_notes_are_posted_over_older_ones`.
  - **Setup:** each seeds an older post, records `sending`, and reruns.
  - **What they assert:** the new post goes up exactly once, and a second rerun posts nothing.
  - **Today's `there()`:** both would see the old post and skip, so both fail against it.
- **Decision D1 (`decisions.md`):** the builder chose "any matching notes comment counts as landed" over "newest only". That fits the intent's "this call's text", and I raise no objection.
- **`checks.md`:** none exists, and none is needed. Every requirement is covered by a suite test that fails without the code.

- NIT: tests/test_readiness.py:435: Step 3's "always replace a refused `[git] base` line" rule has no pin, unlike Step 2's wording {tests S low}
