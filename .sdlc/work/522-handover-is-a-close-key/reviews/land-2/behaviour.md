VERDICT: PASS

## Notes

- **End-to-end path:** there is no `spec.md` (Tier 1), so I followed the intent's Approach. After the rebase I ran the real `factory.py land-check` on four scratch host repos:

  | The change's `land_deploy_handover` | Signal | Batch clear |
  |---|---|---|
  | sets it | `commands.land_deploy_handover: unset → [77]` | no |
  | changes it | `[] → [77]` | no |
  | removes it | `[77] → unset` | no |
  | leaves it as forked | none | yes |

  The first three also show the line under "What a close runs, as it sets it:". This matches the Outcome and the Approach.
- **Script:** the end-to-end script is a copy of the one left in round 1's scratch directory. I read it before running it, and it calls the worktree's own `factory.py`.
- **Autopilot:** I didn't run an autopilot landing. Autopilot holds any change with a `commands` signal, and the named tests I ran pass.
- **Land skill size (decision R1):** `plugins/factory/skills/land/SKILL.md` is 32806 bytes, 194 under the 33000 budget, so the "at least 150 under" requirement is met. The reworded lines I read keep their rules and commands.
- **Docs:** the land skill's Step 1, the factory README and `docs/REFERENCE.md` name the new key in their close-key lists.
- **Suite:** this round's gate record, `build/land-2.gate.md`, is a PASS for `./check.sh`. I didn't run the gate or the whole suite.
- **Checks:** the change folder has no `checks.md`, so there was nothing to predict.

## Evidence

```
$ uv run --group dev python /tmp/b522r2.KJ4tE7/e2e.py "$PWD" /tmp/b522r2.KJ4tE7/run
$ uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_modules.py tests/test_autopilot.py tests/test_skills.py -k "handover_codes or sets_a_close_key or close_keys_are_config_keys or holds_a_change_that_sets_a_close_key or budget or size or bytes"
$ wc -c plugins/factory/skills/land/SKILL.md; grep -n "33000\|33_000" tests/test_skills.py; grep -rn "close_cleanup_runs" plugins/*/skills docs/REFERENCE.md plugins/factory/README.md
```
