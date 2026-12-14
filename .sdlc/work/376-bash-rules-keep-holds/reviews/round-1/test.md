VERDICT: PASS

Every requirement has a test or check that would fail without it, built as D1 and the person's direction decided (`deny` and `ask` rules always fall back). The gate record is green.

## Notes

- NIT: tests/test_machine.py:1786: no synthetic capture has `plain` running under `default` (the `echo` case the builder hit) or `plain` not running under `bypassPermissions`, so dropping either `plain` condition from `rules_finding()` fails no test; add one capture for each that expects None {tests S med}
- NIT: tests/test_machine.py:2136: every test that expects holds to stay on with a Bash rule runs at exactly `RULES_MATCH_FROM`, so `version == RULES_MATCH_FROM` in place of `>=` would pass the suite, though R5 and R6 say "at or above"; add one case with a newer `claude` and an `allow` rule {tests S med}
- NIT: tests/test_machine.py:2035: under D1 the "project's" (`deny`) and "managed" (`ask`) cases fall back whatever the finding, so their two `unfound` variants prove nothing about R7; only the user's `allow` case does, along with the first half of the main-checkout test {tests S low}

**Coverage by requirement**

| Requirement | Test or check |
|---|---|
| R1 | `test_the_permission_capture_is_well_formed`; `test_nothing_local` covers machine paths |
| R2 | `test_a_capture_gives_its_finding` |
| R3 | `test_the_finding_is_the_captures` |
| R4 | `test_a_settings_file_is_read_for_bash_rules`, which asserts the exact kinds, and `test_every_settings_source_is_read_for_bash_rules` |
| R5, as D1 decided | `test_rules_matching_the_command_keep_holds` |
| R6 | `test_rules_matching_the_wrapper_fall_back_only_where_they_could_change` |
| R7 | the `unfound` variants of the user's `allow` rule case and of the main-checkout test |
| R8 | `test_this_repos_own_rules_hold_per_command` |
| R9 | the unchanged fallback cases |
| R10 | `checks.md` |

**`checks.md`, `## The docs state the recorded finding`:** I read it and did not run it. I expect it to pass on this build and to fail if the prose is reverted, since its positive greps need the new sentence. It only reads files, and it joins lines before matching, so a rewrap won't break it. Its last, negative grep doesn't strip `#` markers, so it would miss an old sentence that wraps across comment lines. The positive greps still catch a revert.

**Test run:** `uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or finding or capture"` gave 53 passed, 322 deselected.

**Gate record:** `GATE: PASS`, `./round-check.sh`, `Scope: round`, exit 0. Its last 80 lines show only plugin validation, so I have no test count from it.
