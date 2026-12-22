VERDICT: PASS

## Notes

- **End-to-end path:** there is no `spec.md` (Tier 1), so I followed the intent's Approach. I built four scratch host repos with the test helpers and ran the real `factory.py land-check` command on each:

  | The change's `land_deploy_handover` | Signal | Batch clear |
  |---|---|---|
  | sets it | `commands.land_deploy_handover: unset → [77]` | no |
  | changes it | `[] → [77]` | no |
  | removes it | `[77] → unset` | no |
  | leaves it as forked | none | yes |

  The first three also show it under "What a close runs, as it sets it:". `unset → [77]` is what the Approach says. The Outcome's `[] → [77]` appears when the base sets `[]` explicitly.
- **Autopilot:** I didn't run an autopilot landing. It holds any change with a `commands` signal, and the named tests I ran pass.
- **Docs:** the land skill's Step 1, the factory README and `docs/REFERENCE.md` name the key in their close-key lists. The diff doesn't touch the autopilot skill.
- **Suite:** the round's gate record, `build/round-1.gate.md`, is a PASS with `Scope: round`. I didn't run the gate or the whole suite.
- **Checks:** the change folder has no `checks.md`, so there was nothing to predict.

## Evidence

```
$ uv run --group dev python /tmp/b522.5o3hgV/e2e.py "$PWD" /tmp/b522.5o3hgV/run3
$ uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_modules.py tests/test_autopilot.py -k "handover_codes or sets_a_close_key or close_keys_are_config_keys or holds_a_change_that_sets_a_close_key"
```
