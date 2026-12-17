VERDICT: PASS

Every requirement has a test or a `checks.md` section that fails without it. I read the tests and the gate record. I ran none, since the gate is green and its record is the suite's result.

- **R1–R7 (`tests/test_harness.py`):** All seven have a named test.
  - `test_the_probe_keeps_only_built_ins` (R4) builds from the recorded init fixture you directed (R1 direction). It checks the argv flags, the scratch cwd, the built-in names kept and the dropped prefixes.
  - `test_a_key_the_init_event_lacks_is_null_with_its_reason` covers a key the event lacks.
  - `test_the_snapshot_holds_no_path_or_account_detail` (R5) asserts that the scratch home, session id, `cwd`, `uuid`, MCP server name, plugin install paths, model and repo path are all absent from the written text.
  - The fixture's identifiers are neutral, so the leak test can fail on a real leak.
- **R8 (`tests/test_skills.py::test_no_skill_or_gate_runs_harness`):** It checks every skill's granted rules, `READ_ONLY`, `ALLOW_RULES`, `check.sh` and the CI workflows.
- **R9–R11 (`tests/test_retro.py`):** All named tests exist. `test_the_retro_reads_snapshots_and_runs_no_claude` uses a recording stand-in for `claude`.
- **R12 (`tests/test_feature_map.py::test_every_overlap_marker_parses`):** It checks the real map and also refuses an unknown kind, an unknown state, a malformed marker, a clause out of position and a built-in named twice.
- **R13–R14 (`tests/test_retro.py`):** `test_an_overlap_already_seeded_is_not_proposed_again` is the test your R2 direction (adding `Evaluates` to `BODY_KEYS`) needs.
  - One register entry has the `Evaluates:` line under a different title, and the other has only a matching title.
  - The first stops the proposal and the second doesn't, so it fails if `Evaluates` leaves `BODY_KEYS`.
- **R15–R18 (`checks.md`):** All four are read-only `tr … | grep -qF` chains that join lines and squeeze spaces, so a rewrap can't break them.
  - They fail only if the text is reverted.
  - The skill check also confirms that `harness` isn't in the frontmatter's `allowed-tools`.
  - The markers check covers all nine R18 features.
- **R19:** The pure readers' tests are `portable` in `tests/test_harness.py` and `tests/test_feature_map.py`. The plan records why the `tests/test_retro.py` ones aren't marked.

## Notes
- The gate record (`build/round-1.gate.md`) says `GATE: PASS` from `./check.sh`, exit 0, 422 seconds. It prints no pytest count.
- FINDING: the fixture's init event has no `ship` or `steward` command, so the `command:ship` and `command:steward` markers will read `present: false` until the person's own `harness --probe` shows them. The builder already flagged this. The spec's Verification asks the person to compare the spellings after that run.
- NIT: tests/test_retro.py:7265: the R9 and R13–R14 tests aren't marked `portable`, though their readers are pure, because that file's helpers name no encoding; the `test_harness.py` portable test partly covers it {tests M low}

Tests run: none by me.
