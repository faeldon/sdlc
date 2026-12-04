VERDICT: PASS

I found nothing at Critical or Required level. I read the code and the tests and ran nothing myself; the gate record `build/round-1.gate.md` is `GATE: PASS`.

## Notes

- **Requirements.** Each outcome in the intent has code and a test that would fail without it.
  - `serves:` and `origin:` are stamped by line in `opened_intent()`, with `id:` left as written. `test_opened_intent_stamps_serves_origin_and_number` covers it.
  - `origin: host` is read from the seed's register entry, never the writer's pick (`seed_origin()`).
  - The `# NNN` heading is rewritten for the first occurrence only.
  - `serves:` is kept to the product doc's open outcomes, with `none` as the fallback and no line at all when there is no product doc. `test_intent_serves_prefers_the_goal_then_the_writer` covers the order: goal first, then the writer's pick.
  - `test_an_opened_intent_passes_vet_with_a_product_doc` runs the full loop and checks `load_change()` reports no errors.
- **Contract.** `serves:` is still stamped by line, never through YAML. `autopilot.py` still never imports `sdlc.py`. The new `status --json` `outcomes` key is read-only, and the intent-writer brief, the prompt and its recorded copy stay in step.
- **Nit.** `plugins/factory/scripts/autopilot.py:1206`: `open_wave()` calls `status_read()` again, one more `sdlc.py status --json` subprocess per wave, even though the run's `next_up` read already happened upstream. It is cheap, so leave it unless the caller can pass `direction` down. {refactor M low}
- **Open question, not a CHANGE.** The intent's constraint that the retrospective must read an autopilot-stamped `serves:` as autopilot's, never the person's, has no code or test in this diff. `retro.py` scores `serves` per change (around lines 311–338). If it doesn't already check `opened_by: autopilot`, a writer-chosen `serves:` will be scored as the person's. I didn't trace that path, and a read of how `retro.py` uses `opened_by` would settle it. The intent lists this as an open question, so I'm not blocking on it.
- **Done well.**
  - The by-line frontmatter edit keeps `id: 0NN` as written.
  - The filter makes sure a bad writer pick can never fail `vet`.
  - The tests cover the goal-id expansion, struck outcomes and a null product doc.
