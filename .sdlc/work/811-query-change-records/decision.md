DECISION: READY

**Why:** Both directed changes are built. R1's host-row rule and R2's null `tier` pass all three round-2 reviews (code, behaviour and docs). The round-2 gate record is `GATE: PASS`. The new tests were shown to fail when the code is broken. D4 and D5 are ticked, and no Critical or High finding is open.

**Open items:**
- None. The reviewers' round-2 nits are not CHANGE lines, and I have not carried them.

**Decisions to confirm:**
- CONFIRM: D1: The build no longer follows this default as worded. It kept host rows' `close_at`, `claude`, `models` and `plugin` null; your direction R1 (D5) now keeps them when shaped as a date, a version or a Claude model name. `sha` and the commit id stay null, as D1 assumed. This is a privacy policy choice, so I'm leaving it for your yes at the landing to confirm.
- CONFIRM: D2: `host-<k>:<n>` uses `n` as the change's position in that host's close order, not its own id. The spec's R8 says "named `host-<k>:<n>`" without saying which, and position gives away least of the host's numbering. Your yes confirms it.
- CONFIRM: D3: `records --schema` prints the fixed `CREATE` text without rebuilding the file, because the schema doesn't depend on history. The round-2 behaviour review ran the schema print and it passed. This is a small behaviour choice for your yes to confirm.

**What the person should see at the landing:**
- SHOWN: Host rows now carry a date, version or model name — host rows keep a change's close date, Claude Code version, models and plugin version, but only in the shapes R8 allows, else null. They hold no commit id.
- SHOWN: R8 was rewritten in `spec.md` (marked "changed by D5") on your direction, so the approved spec now matches the build.
- SHOWN: Round-2 NIT: docs/REFERENCE.md:3745 — the entry's list of refusals doesn't say the read-only guard also refuses recursive CTEs (`WITH RECURSIVE`).
- SHOWN: Round-2 NIT: docs/REFERENCE.md:~3717 — the `records` section could name `sdlc-retro-cases.json`.

**For the person at ship:** Start with `_records_host()` and `_shaped()` in `scripts/retro.py`, then `_change_row()` for the null `tier`. After that, read `tests/test_change_records.py`, where `test_another_repo_s_rows_hold_numbers_and_fixed_words_alone` is the leak scan and `test_a_change_with_no_tier_has_a_null_tier` is the R2 test. Also read the `records` section of `docs/REFERENCE.md`. You approved the changed R8 yourself, in D5 and R1.

- IMPACT: minor — the new `sdlc.py records` query over change records is something a holder of the previous release can newly do.

- UNDONE: pre-existing: none found. → dropped: a placeholder line saying no pre-existing fault was found; nothing is left undone.
