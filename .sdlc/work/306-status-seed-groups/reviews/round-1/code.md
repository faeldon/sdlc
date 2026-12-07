VERDICT: PASS

I found no Critical or Required problems. All three outcomes in the intent have code and tests. A drafted seed names its holder, a theme's group takes its ideas and bugs in rank order and then its nits, and the other lines are unchanged apart from the two choices recorded as D1 and D2. The copy of `_other_folders()` is pinned against the real `cmd_seed()`. I raise no new decisions.

## Notes

- NIT: scripts/sdlc.py:8131: `named` includes dropped changes, so a nit on a dropped change's `idea:` or `fixes:` line is left out of its theme's group, though `seed` would take it (`_open_claims()` skips dropped). Filter with `c in live`. No test covers this line either, because the "taken" test only uses a `Nits taken in:` line. {robustness S med}
- NIT: scripts/sdlc.py:8328: nit rows hard-code `"issues": []`, and nits can now be in a group command. A nit with a malformed `Issue:` line would be named for build, which `cmd_seed()` refuses. Carry the entry's real `entry_issues()` onto the nit row. {robustness S low}
- NIT: scripts/sdlc.py:8065: if a lead's `entry.md` is empty or unreadable, `seed_drafts()` gives `ids: []`, and the line prints `/sdlc-factory:build ` with no id. Use `drafts.get(lead)` only when it is non-empty. {robustness S low}
- NIT: scripts/sdlc.py:8128: `seed_drafts()` skips folders marked `opened`, but `_other_folders()` does not. If `open-seed` stops before writing the intent, status can still name build for those seeds and `seed` would refuse. The case is narrow, and the intent asked for `seed_drafts()`. {robustness S low}

**Done well:** `test_status_names_a_seeds_draft_where_seed_refuses_it` checks status's wording against what `cmd_seed()` actually refuses and accepts, so the two copies can't drift unnoticed. The change also reuses `seed_drafts()` and `_nit_claims()` instead of parsing those files again.

**What I ran:** `uv run --group dev pytest -q tests/test_next_up.py -k "306 or draft or themes_group or theme"` (10 passed). I did not run the gate; its record for this round (`build/round-1.gate.md`) is PASS. I did not rerun the new `test_factory_seed.py` test.
