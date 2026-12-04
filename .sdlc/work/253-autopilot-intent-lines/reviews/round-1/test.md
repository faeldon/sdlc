VERDICT: PASS

## Notes

- Gate record `build/round-1.gate.md`: `GATE: PASS`, `./check.sh` exit 0. I didn't rerun the suite or any named test.
- **Intent outcomes, each with a test that fails without it:**
  - `serves:`, `origin:` and the number in the heading are stamped by line. `test_opened_intent_stamps_serves_origin_and_number` checks all three. It also checks that `id: 007` stays as written, that only the first `# NNN` is replaced, and that a `serves` of None writes no line.
  - `serves:` is chosen goal first, then the writer's own, then `none`. `test_intent_serves_prefers_the_goal_then_the_writer` covers a goal id read through the goals, struck or unknown ids dropped, and None when there is no product doc.
  - `origin: host` is read from the register. `test_seed_origin_reads_the_register` covers host, self and a seed with no `Origin:` line.
  - `status --json` gives `outcomes`. `test_status_json_gives_the_open_outcomes` runs the real `sdlc.py`. It checks that a struck outcome is left out, that the value is null with no product doc, and that `status_read()` passes it through.
  - End to end, `test_an_opened_intent_passes_vet_with_a_product_doc` checks the filed intent has `serves: [O3]` and `origin: host`, `# 001 —` and no `NNN`, and that `load_change()` reports no errors. The "shows under Building, not Needs you" outcome is checked only as "vet has no errors".
- **The `Steps` stand-in.** `Steps.outcomes` defaults to None, so the older loop tests run as before.
- **Not tested, and not an Outcome line:** the Constraints' rule that a writer-chosen `serves:` is still autopilot's call in the retrospective. The change doesn't touch the retrospective, so nothing can have broken it here.
- **`checks.md`:** none in the change folder, and none needed.
- NIT: tests/test_autopilot.py: no test of `open_wave()` passing the direction through to `open_seed()` when the wave is empty or the status can't be read. The loop test covers only the happy path {tests S low}
