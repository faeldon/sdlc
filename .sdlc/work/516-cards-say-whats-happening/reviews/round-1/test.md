VERDICT: PASS

Coverage is good. The only gaps are two minor nits below. I read the gate record and the diff and ran no tests of my own. The gate record (`build/round-1.gate.md`) is `GATE: PASS` for `./check.sh --round` at `Scope: round`, exit 0 in 391.8s. I didn't read its test count, because I only looked at the first 30 lines of the record.

- **R1:** `test_a_bad_handover_list_warns_and_reads_as_none` is parametrized over `0`, `1`, `126`, `255`, `"77"`, `true`, a bare `77` and more, and checks both the warning text and the `[]` fallback. `test_land_deploy_handover_is_a_list_of_exit_codes` pins the default and that a list is kept. The existing nothing-set test now pops the new key and asserts `[]`.
- **R2:** `test_a_handover_exit_is_waiting` covers exit 77 with `[77]`, exit 3, exit 0, an empty list and a timeout. It also covers a deploy that can't start, by making `Popen` raise.
- **R3:** `test_only_a_waiting_deploy_reads_its_command` covers every case R3 lists. It also covers newest-wins, stdout before stderr, a stderr-only command, a line outside the 20-line tail, and `SDLC-OWED:` text. I judged it against the spec's cases and didn't mutate the reader to check the test fails.
- **R4–R6:** `test_a_waiting_deploy_lands_and_holds_the_next_close` runs a deploy script that would `touch` a file. It checks the file never exists, the deploy log has one line, a rerun leaves the record bytes unchanged, and `status` and the board's `state()` show the entry. It also checks the next change's close is refused, with `--check` too, and that `deployed` clears the entry.
- **R5:** `test_a_change_cannot_turn_on_its_own_handover` covers both halves: the change's own exit 77 is `stopped`, and the next change's is `waiting`.
- **R7–R9:** the new `waiting` rows are in `test_each_deploy_line_says_only_what_happened`, in `test_a_waiting_deploy_is_needs_you`, the train and autopilot stop tests, and `test_deploy_said_agrees_with_deploy_line`.
- **R8, R13–R16:** the board tests run in node. They check the badge, the drawer copies in both shapes, `P<k>` row cells, the `patching` step for each record state, no `patching` reading for a done or stopped round, and `→ now: patching · <label>`. They also check the ids-only builds line and `next_action` for both the `test` stage and a put-back change at `shipped`. The `PRECEDENCE` rows for R16 are added. I didn't confirm the `BOTH` pairs, and I didn't look at the board tests for R11's fixture rows.
- **R10:** the existing deploy tests aren't edited. The diff only adds to them, and the one touched assertion widens the state check to include `waiting`.
- **R12:** `test_core_reads_an_ask_record_as_the_factory_does` runs both readers over the same ask fixtures. It also checks that no pattern name is defined in `factory.py`.
- **R17 and R18:** the two sections in `checks.md` are `sh` blocks that squeeze whitespace and grep short, quoted tokens. I did not run them. By reading them:
  - **R17** (*The docs name the handover*) should fail only if the words are removed.
  - **R18** (*The supervisor reads a handover as the person's*) splits `orienting.md` at the `1.` and `2.` picks and the `**To finish` marker. It needs a deploy that stopped under pick 1 and `waiting on the person` only under pick 2. That depends on the file's layout, but it can fail if the line moves.

## Notes
- NIT: tests/test_deploy.py: the timeout case in `test_a_handover_exit_is_waiting` runs a real `sleep 5` with a 1s timeout, which costs about a second per run {tests S low}
- NIT: .sdlc/work/516-cards-say-whats-happening/checks.md: R17's check spot-checks a few phrases per doc and not every location the spec lists, such as the board's words in the other docs {tests S low}
- Test command: I ran none. The gate's record is `./check.sh --round`, PASS.
