DECISION: ESCALATE

**Why**
The build meets every outcome in the intent. `opened_intent()` stamps `serves:`, `origin:` and the change number by line, with tests that fail if any is dropped. All five round-1 reviews are `VERDICT: PASS`, and the gate is green. It still escalates because D1 is a policy call about the retrospective's scoring, which only the person can make. The constraint that a writer-chosen `serves:` is read as autopilot's has no code or test in this diff.

**Open items**
- No CHANGE items are open. The reviews raise only nits:
  - code: `open_wave()` re-reads `status --json` once per wave.
  - test: no test of `open_wave()` passing the direction through on an empty wave.
  - security: `intent_serves()` raises `TypeError` on a non-string item in the goal's `serves`, which only a hand-edited state file could cause.
  - docs: the factory README names `direction` but not `outcomes` as a source.

**Decisions to confirm**
- ESCALATED: D1: Whether a `serves:` the intent-writer chose counts in the retrospective's outcome scoring is a policy question. I searched `scripts/retro.py` for `opened_by` and found no check of it. The code reviewer left the same path untraced, so a writer-chosen `serves:` may be scored as the person's. The person should pick one of these:
  - OPTION: count it — `opened_by: autopilot` marks it as autopilot's, and nothing merges autopilot's calls with the person's. The cost is that an outcome may be credited on the writer's judgment.
  - OPTION: count only a `serves:` taken from the goal — scoring then rests on the person's chosen goal. This needs a new marker on the intent and new retrospective code.
  - OPTION: count it, and add a test or check that `retro.py` keeps it apart from the person's — this meets the intent's 216 constraint explicitly.
  - WHY: the default counts it, because the change adds no new reader.
- SETTLED: D2: `status` is unchanged and still flags a missing `serves:`. `test_an_opened_intent_passes_vet_with_a_product_doc` shows an autopilot intent now carries the line, or `none`, and has no vet errors. The false alarm in the intent therefore can't happen, and a remaining flag would be a real gap.

**Every other reason you escalate for**
- ESCALATED: look: `scripts/retro.py` (outcome scoring around lines 311–338) — confirm it reads an autopilot-stamped `serves:` as autopilot's, never the person's. The intent's Constraints require this. No code or test in the diff covers it, and neither the code reviewer nor I traced it.
- ESCALATED: look: `plugins/factory/scripts/autopilot.py: opened_intent()`, `intent_serves()`, `seed_origin()` — this is a sensitive path, and autopilot holds a run that builds it (`own_paths()`).

**For the person at ship**
- Look first at `opened_intent()`, `intent_serves()` and `seed_origin()` in `plugins/factory/scripts/autopilot.py`. Then check the new `outcomes` key in `cli_status --json` in `scripts/sdlc.py`.
- No published interface that needs your approval is touched. `status --json` gains one read-only key.
- 250, 251 and 252 are deliberately not edited here, per the intent.

- IMPACT: patch — autopilot's intents now carry `serves:`, `origin:` and their number, and the board no longer shows them as needing the person while they build. Nothing else changes for anyone holding the previous release.

**Undone items**
`notes.md` doesn't exist in this change folder, so there are no `- [ ]` items.
