VERDICT: PASS

## Notes

- **The readers are reused** (R3): I expect it to pass. The module calls `records.read_gate_attempts(` and `records.parse_costs(`. It holds no `## Attempt` or `Verdict:` text. I ran these four greps as plain reads, not through `accept`, and all four held.
- **Records asks first** (R17): I read it and expect it to pass. Its four greps check `ALLOW_RULES`, `READ_ONLY` and the skills. Nothing this round touched them.
- **The docs name it** (R18): I expect it to pass. `docs/REFERENCE.md` holds `sdlc-records.sqlite` and `retro.guards`, and I confirmed both with grep. I didn't separately run the `sdlc.py records` pattern.
- The directed R1 and R2 changes are covered.
  - R1 is the host-row rule, covered by the host test. It checks that a unique title, slug, path, test name, commit id and odd model name appear nowhere in the file's bytes. It also checks that a well-shaped close date, version and model are present in the host row. It further checks that no host row is written outside the plugin's own repo.
  - R2 is the null tier. `retro.py:3942` now gives `None` when the tier is absent, and `test_a_change_with_no_tier_has_a_null_tier` covers it.
- I didn't run the full suite or the gate. The round-2 gate record, `build/round-2.gate.md`, shows `Verdict: PASS`.

## Evidence

- I ran `tests/test_change_records.py` with two workers. All 29 passed in 5.3 seconds. They cover the R8 host test (`host-1:1` rows, the gate attempts, the leak scan of the file's bytes, and no host rows outside the plugin's repo). They also cover the null-tier test, which expects `[["001-reopen-drafts", None], ["002-draft-titles", "2"]]`, and the refused writes, the schema print and the atomic rebuild.
- I ran the `checks.md` greps for the readers, `records.read_gate_attempts(`, `records.parse_costs(` and the absent gate-record headings, and for the two REFERENCE.md names. They exited 0.
