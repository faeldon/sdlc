# Plan

> Tier 1 with an Approach across four files, so it gets a plan: what changes, in what order, and
> which test proves each outcome.

## Files to change

- `scripts/sdlc.py`, `cli_status()`'s `--json` branch: a top-level `outcomes` key, the product
  doc's open outcome ids in its order (`product_doc()`, an item with `status == "open"`), or
  `null` when there is no product doc. Read-only, as the rest of `status --json`. Autopilot
  never imports `sdlc.py` and already reads `status --json`, so this is where it learns which
  ids `vet` will accept, without a copy of `doc_items()`'s parsing.
- `plugins/factory/scripts/autopilot.py`:
  - `status_read()` passes `outcomes` through on the dict it returns as `direction`
    (`None` when `status --json` has none or can't be read).
  - `seed_origin(main, seed)`: `host` when the seed's register entry (`seed_text()`) has an
    `Origin: host` line, else `self`.
  - `intent_serves(goal, written, outcomes, goals)`: `None` (no line) when `outcomes` is None
    (no product doc: `vet` refuses a `serves:` then); else the goal's `serves` (a goal id
    expanded through the direction's open goals to their outcomes) kept to `outcomes`; else
    the writer's own `serves:` ids kept to `outcomes`; else `none`.
  - `opened_intent()` takes keyword `number`, `serves` and `origin`: `serves:` and `origin:`
    set by line like `idea:`, and the body's first `# NNN` heading given the number.
  - `open_wave()` reads `status_read()` once per wave and hands `outcomes` and the goals to
    `open_seed()`, which computes the three and passes them to `opened_intent()`.
- `plugins/factory/agents/intent-writer.md`: the frontmatter asked for gains `serves:`, from the
  product doc's open outcomes or `none`; `origin:` is said to be the script's, not the writer's.
- `plugins/factory/prompts/autopilot.md`, the intent-writer's prompt, asks for `serves:` too, and
  its recorded copy `tests/prompts/autopilot-intent.txt` is re-recorded
  (`SDLC_RECORD_PROMPTS=1`).
- `plugins/factory/README.md`'s autopilot paragraph names the lines the script stamps.
- `tests/test_autopilot.py`: the new tests, and `Steps`' stand-in `status --json` gains
  `outcomes` (None by default, so the older loop tests run as before).

Reused: `product_doc()`, `seed_text()`, `factory.frontmatter()`, `factory.split_draft()`, the
existing by-line loop in `opened_intent()`.

## Work order

1. `status --json` gives `outcomes` (test through the real `sdlc.py`, beside
   `test_goals_come_from_the_real_status_json`).
2. `opened_intent()` stamps `serves:`, `origin:` and the number (unit tests on it directly, then
   one loop test where the repo has a product doc and the seed has `Origin: host`: the filed intent
   has all three and `load_change()` reports no errors).
3. `intent_serves()`'s choice: goal first, writer's next, `none` last, struck or unknown ids dropped.
4. The intent-writer's brief.

## Tests

- `test_status_json_gives_the_open_outcomes`: outcomes listed open-only; `null` with no doc.
- `test_opened_intent_stamps_serves_origin_and_number`: the three lines and the heading, by line,
  `id:` as written; none of the three dropped.
- `test_intent_serves_prefers_the_goal_then_the_writer`: the choice and the filter.
- `test_seed_origin_reads_the_register`: host / self.
- `test_an_opened_intent_passes_vet_with_a_product_doc` (loop): no `serves:` error, `origin: host`,
  `# 001 —` heading.

## Rollback

Nothing outside git: `git revert` undoes it all. Intents already opened keep whatever lines they
were filed with.
