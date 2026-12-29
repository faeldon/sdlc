DECISION: READY

**Why:** Both parts of the intent are built. `cmd_status` now prints `■ Next up` while a seed is in progress, and an empty register still prints no section. The id-less fallbacks were traced as dead and removed. Both reviewers gave PASS and the round gate is PASS. The builder broke the code on purpose to show the new tests fail without the fix. No `decisions.md` exists, so there are no open decisions or defaults, and the only open findings are two minor nits.

**Open items:** None. The two nits (a stale test docstring at `tests/test_next_up.py:1325`, and a possible `docs/REFERENCE.md` clarification) are `minor` in `findings.md`.

**Decisions to confirm:** None.

- SHOWN: Seven test files passed (1223 passed, 87 skipped), but the builder did not run the full gate. The round gate passed (`build/round-1.gate.md`: `GATE: PASS`). — the person should know the full `./check.sh` wasn't run by the builder.
- SHOWN: Dead id-less guards remain elsewhere (`_standings()`, `next_up()`'s `waits`, `cmd_status`'s `w["id"]` fallback, `_free_and_held()`). — they are deliberately left out of this change's scope and carried as a seed below.

**For the person at ship:** Look first at the `cmd_status` condition in `scripts/sdlc.py`, which now includes `nxt["in_progress"]`. Then look at `seed_command()` and `_next_themes()`, where the `or r["title"]` fallbacks and the `r["id"] and` guards were removed. Then look at the new test and the rewritten 675 test in `tests/test_next_up.py`. No published interface is touched. The intent's *Contracts* is "none" and `status --json` keys are unchanged.

- IMPACT: patch — `status` now shows the seed counts it used to hide, and nothing anyone receives is removed or renamed.

- UNDONE: Other guards for an id-less register entry, outside `seed_command()` and `_next_themes()`, are as dead as the two this change removed, since `parse_entries()` makes an entry only from an `ENTRY_RE` heading: `_standings()`'s `if not e["id"]: continue`, `next_up()`'s `waits` (`ids[t] or f'"{t}"'`, 675 R3's quoted title), `cmd_status`'s `w['id'] if w["id"] else w['title']` for a waiting row under `--all`, and `tests/test_next_up.py`'s `_free_and_held()` keying by title. `rank`'s `if i["id"]` in `_next_themes()` is not one of them: a ranked `nits` line has no id. → seed: Remove the remaining dead id-less register-entry guards in status and next_up
