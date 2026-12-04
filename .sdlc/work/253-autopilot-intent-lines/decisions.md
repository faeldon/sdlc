# Decisions

- [x] D1 (builder round 1, default): Count a `serves:` the intent-writer chose in the retrospective's outcome scoring like any other. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: count it — `opened_by: autopilot` already marks it as autopilot's, and no reader merges autopilot's calls with the person's; the cost is that an outcome may be credited on the writer's judgment
  - OPTION: count only a `serves:` taken from the goal — scoring rests on the person's chosen goal; needs a new marker on the intent and new retrospective code
  - WHY: the intent's constraint is already met by `opened_by: autopilot`, and this change adds no new reader
- [x] D2 (builder round 1, default): `status` still treats a missing `serves:` as a problem on every intent, autopilot's included. Going ahead with that unless told otherwise. → settled by the approver: `status` is unchanged and still flags a missing `serves:`. `test_an_opened_intent_passes_vet_with_a_product_doc` shows an autopilot intent now carries the line, or `none`, and has no vet errors. The false alarm in the intent therefore can't happen, and a remaining flag would be a real gap.
  - OPTION: keep it — autopilot's intents now always carry the line, so it only fires on a real gap
  - OPTION: flag it only at landing for autopilot's intents — fewer early alarms; a second rule for one opener
  - WHY: with this change in, the false alarm the intent describes can't happen
- [x] D3 (approver round 1, look): `scripts/retro.py` (outcome scoring around lines 311–338) — confirm it reads an autopilot-stamped `serves:` as autopilot's, never the person's. The intent's Constraints require this. No code or test in the diff covers it, and neither the code reviewer nor I traced it. → decided: seen
- [x] D4 (approver round 1, look): `plugins/factory/scripts/autopilot.py: opened_intent()`, `intent_serves()`, `seed_origin()` — this is a sensitive path, and autopilot holds a run that builds it (`own_paths()`). → decided: seen
