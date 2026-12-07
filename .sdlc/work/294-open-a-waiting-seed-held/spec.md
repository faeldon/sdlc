---
id: 294
slug: open-a-waiting-seed-held
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 294 — A seed waiting on opened seeds can be opened now and held on their changes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

**What the code does today (checked, and it narrows the intent's Problem).** `next_up()` in
`scripts/sdlc.py` builds `open_titles` only from seeds that are *not* being built. So a seed whose
`After:` seeds are all taken by open changes is already `ready`, not `waiting`. It is listed under
the `idea` rule ("Needs a decision"), never under `series`. This is pinned by
`test_a_seed_whose_after_seed_is_being_built_is_ready_but_not_yet_in_series`
(`tests/test_next_up.py`). Because `status --json` passes every item through uncapped, `factory.py
seed` already accepts such a seed. Check: with 293 open and naming `idea: 2026-11-22-45`, the
register's 2026-11-22-46 is `ready`. The gaps are these:

- **(a)** The `After:` wait is lost. Nothing writes the taken seeds' change numbers on `depends_on:`,
  so `start` offers no hold. A Tier 2's spec is drafted at once (S3) and goes stale behind the
  wait.
- **(b)** A seed whose `After:` names a seed *no change has taken yet* really is `waiting`.
  `seed`'s refusal for it, `isn't among status's open seeds: unknown, or an open change takes it`,
  names neither reason. -46's refusal fits the window when -45 was still a seed draft, before
  `open-seed` made 293.
- **(c)** `/sdlc:intent <id>` reads no list at all: it skims the register. So it neither keeps a
  waiting seed back nor writes the wait.

The requirements close (a), (b) and (c), and keep today's `ready`/`waiting` placement in `status`.

1. **R1.** `next_up()` returns `seeds`: one record for every idea and bug in the register that
   has an id, holding its `state` (`ready`, `waiting` or `building`) and `change` (the open change
   naming it on `idea:`/`fixes:`, else null). Its `after` lists one record for each title the seed's
   `After:` names, with `id` (the register entry's id, null once it has left), `title`, `open`
   (still in the register) and `change` (the open change taking it, else null). Its `depends_on`
   holds the numbers of the changes in `after`, unique and ascending, as text. Test:
   `test_a_seeds_standing_names_each_after_seed_and_its_change` (`tests/test_next_up.py`) fails if
   any of these fields is missing or wrong for a seed whose `After:` names one taken seed and one
   untaken seed.
2. **R2.** An `After:` seed counts as taken only by an open change that isn't at `stage: dropped`.
   A seed whose only `After:` holder is a dropped change waiting on close stays `waiting`, with no
   number on `depends_on`. Test: `test_an_after_seed_held_only_by_a_dropped_change_still_waits`
   (`tests/test_next_up.py`).
3. **R3.** Today's placement is unchanged. A seed whose `After:` seeds are all taken stays `ready`
   under the `idea` rule. One with an untaken `After:` seed stays `waiting` and out of `items`. Once
   a change names the seed on `idea:`, it is `building` and is in neither `items` nor the waiting
   count, so it is never both a waiting seed and a held change. Tests: the existing
   `test_a_seed_whose_after_seed_is_being_built_is_ready_but_not_yet_in_series` and
   `test_a_seed_waits_while_its_after_seed_is_open` still pass, plus a new
   `test_an_opened_and_held_seed_is_building_not_waiting` (`tests/test_next_up.py`).
4. **R4.** `sdlc.py status --json` carries `next_up.seeds` (R1) beside `items` and `warnings`,
   with `items` byte for byte as before. Test: `test_status_json_carries_each_seeds_standing`
   (`tests/test_next_up.py`).
5. **R5.** `factory.py seed` accepts a seed whose `After:` seeds are each taken by an open change,
   as today. Its output gains `depends_on`: the union over the group of each entry's `depends_on`
   (R1), unique and ascending. A taken `After:` seed with no change to name (a legacy `[building]`
   tag) adds a `warnings` line, not a number. Test: `test_seed_gives_the_after_seeds_changes_as_depends_on`
   (`tests/test_factory_seed.py`).
6. **R6.** `seed` refuses every idea or bug id that isn't ready, giving one of three reasons, and
   never the old `unknown, or an open change takes it` text:
   - It waits on its `After:` seeds. The refusal names each one by id (by title once it has left
     the register), and says whether a change has taken it and which.
   - An open change already takes it (named), or it is tagged `[building]`.
   - No entry in the register has that id.

   Test: `test_seed_refusals_say_why_a_seed_is_not_open` (`tests/test_factory_seed.py`), one case
   per reason, each asserting the old text is absent.
7. **R7.** `open-seed`'s `_group_closed()` gives the same three reasons (R6) for a group member
   that is no longer ready. Test: `test_open_seed_says_why_a_seed_is_no_longer_open`
   (`tests/test_factory_seed.py`).
8. **R8.** `start <id> --for build` on a seed refuses a draft intent whose `depends_on:` leaves out
   a number the group's `After:` seeds give (read again from `status --json`). The refusal names the
   missing numbers and says to add them and run `start` again, as `missing_nits()` does for a nit.
   Test: `test_seed_start_refuses_a_draft_that_drops_an_after_wait` (`tests/test_factory_seed.py`).
9. **R9.** `start` gives a seed with no spec draft the hold-only form when all three of these hold:
   - the draft is Tier 2;
   - its `depends_on:` names a change that `dep_states()` says `waits`;
   - its group holds no nit.

   In that form there is no refusal and `hold` is given. The question names each wait and says
   the hold opens the change with no spec, held at `stage: plan`, its spec drafted when it is
   released. Its answers are `yes, hold until <on> land / draft the spec now / edit the intent /
   change the tier`, with no plain `yes` and no `revise a requirement`. The preview carries the
   draft intent and no `## Requirements`, and `shown` records `"spec": null, "hold_only": true`.

   In every other case a Tier 2 with no spec draft is refused exactly as today: with a nit in the
   group, with only `edits` waits, or with no wait. Test:
   `test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec` (`tests/test_factory_seed.py`),
   covering the hold-only form and each case that is still refused.
10. **R10.** `open-seed` on a hold-only `shown` opens the change with no spec draft. The change is
    Tier 2 at `stage: plan`, its `spec.md` is the scaffold `new` wrote, its `depends_on:` comes
    from the draft, and nothing is moved into `runs/spec-draft.md`. It refuses if a spec draft
    appeared in the seed folder after `start` showed it. After it, `factory.py hold <NNN> --on <on>`
    succeeds, and `start <NNN> --for build` gives `hold` while the dependency is open. Test:
    `test_a_held_seed_opens_at_plan_with_no_spec_and_holds`
    (`tests/test_factory_seed.py`), with a fake open change as the dependency.
11. **R11.** `plugins/factory/skills/build/SKILL.md` says four things:
    - S2 writes `seed`'s `depends_on` on the draft's `depends_on:` line, as given.
    - A Tier 2 whose `depends_on` is non-empty and whose group holds no nit skips S3 and goes
      straight to S4.
    - `draft the spec now` runs S3 and then S4 again.
    - On the hold's answer for a hold-only seed, Step 3 runs `open-seed` and `hold` only, with no
      `write-spec` and no `stage`.

    `skills/intent/SKILL.md` says, for an argument of register ids, that Step 0 runs `sdlc.py
    status --json` and reads `next_up.seeds`. A seed that is `waiting` or `building` is named with
    its reason (R6's words) and the run stops. A `ready` seed's `depends_on` goes on the draft's
    `depends_on:` line, shown in Step 3. Tests: the existing `tests/test_skills.py` (every command
    has a rule, every rule used; `status --json` falls under `status *`), plus a new
    `test_build_and_intent_write_the_after_wait` (`tests/test_factory_seed.py`) that asserts these
    sentences' key terms (`depends_on`, `draft the spec now`, `next_up.seeds`) in each skill.

## Design

**One reader of a seed's standing: `next_up()`.** It already computes `holder` (each entry's open
change), `states` and `known`. Add `seeds` to its return value, built from those same variables,
so `status`, the board, the factory's `seed` and `/sdlc:intent` read one rule:

- `after[i].change` is `holder[title]` for an `After:` title still in the register. A title that
  has left the register has `open: false` and `change: null`, which is no wait.
- For R2, `holder` is built only from open changes whose `stage` isn't `dropped`. `open_changes`
  comes from `analyze()`, whose records carry `stage`. `open_titles` takes back any title whose
  only holder was dropped. `being_built` and the `building` count are unchanged for every other
  change.
- `depends_on` is each `after[i].change`'s number: the part before the first `-` of its
  `NNN-slug` name, which `DIR_RE` guarantees. Each number is kept as text and sorted by its integer
  value, so `1000` sorts after `999`.

`cli_status`'s `--json` branch adds `"seeds": found["seeds"]` inside `next_up`.
`test_next_up_is_empty_without_registers` gains `"seeds": {}`.

**The factory reads it through `status --json`, as it already reads `items`.**
- `_seed_items()` also returns `next_up.seeds`.
- `cmd_seed()` keeps its current test (an id among `items`) but words the refusal from `seeds[i]`
  (R6), and its output gains `depends_on` (R5).
- `_group_closed()` words its refusals the same way (R7).
- One helper, `_not_open(i, seeds)`, words all three reasons and is shared by both callers.

`factory.py` still never imports `sdlc.py`. The standing comes over the subprocess call
`_seed_items()` already makes.

**`start` on a seed (`cmd_seed_start()`).**
- After the existing refusals, a new `missing_waits(folder, seeds)` compares the group's union of
  `depends_on` with `depends_ids()` of the draft and refuses on any gap (R8). It reads the group
  from `entry.md` by `seed_ids()`, beside `missing_nits()`.
- The `tier == 2 and not spec_draft.is_file()` refusal moves below `waits_on()`. It is skipped
  when R9's three conditions hold: `waits_on` holds a `why` of `depends_on`, and `entry.md` holds
  no `[nit]`.
- `held_question()` gets a `spec_on_release` flag. With it, the "still opens the change" clause
  reads "with no spec: it is drafted when the hold is released", and the answer list is built as R9
  says instead of `[answer, "yes", …]`.
- `seed_question()` drops its `write this spec` clause when there is no spec.
- `seed_preview()` already skips `## Requirements` when `spec` is None.
- `shown` gains `hold_only`.

**`open-seed`.** `_shown_refusals()` requires a spec draft for Tier 2 only when `hold_only` isn't
true, and refuses a spec draft that exists when `shown` recorded none. The rest of `cmd_open_seed()`
already skips the spec move when there is no draft, and writes `depends_on` from the draft's
frontmatter (`values = {"depends_on": meta.get("depends_on", "")}`). The change therefore lands at
`stage: plan` with the scaffold `spec.md`, which is what `cmd_hold()` and `HOLDS` (`(2, "plan")`)
expect. Releasing it is 291's path: `start` on a Tier 2 at `plan` gives `spec: true`, and the spec
is drafted then, on that day's base.

**The skills.** Build's S2 writes the numbers it was given; it never works them out. Its S3 skip
and the `draft the spec now` answer are prose rules on fields the script gave, and the script
backs both: R8 refuses a draft that drops a wait, and R9 refuses a no-spec Tier 2 that doesn't
qualify. Intent's single run gains one bash line, `sdlc.py status --json`, already covered by its
`status *` rule. The batch path (`groups`) is unchanged.

**Docs.** `docs/REFERENCE.md` (the register's `After:` and `status --json`) and
`plugins/factory/README.md` (the seed path and the hold) say what R1, R5, R9 and R10 do. The
`status` command's `--json` help names `seeds`.

## Contracts touched

- **Mechanism vs. judgment.** The wait's numbers and every refusal's reason come from `sdlc.py`
  (`next_up()`) and `factory.py`. The skills copy fields and never derive them. R8 and R9 refuse
  what a skill gets wrong.
- **`factory.py` never imports `sdlc.py`.** The standing reaches `factory.py` through `status
  --json`, the subprocess call `_seed_items()` already makes. No copy of the parsing is added, so
  none needs pinning.
- **Frontmatter read as text, never YAML.** `depends_on:` is read by `depends_ids()` and written
  by the skill's draft or by `set_depends()`. Numbers stay text (`012` stays `012`).
- **IDs are three digits or more.** Numbers come from `DIR_RE`, not `[:3]`, and are sorted by
  integer value. `dep_states()` matches them with `names_change()`.
- **Writes before a WAIT.** The seed path's writes stay `entry.md`, the draft intent,
  `decisions.md`, the spec-writer's records and `shown`. A hold-only Tier 2 writes *fewer* (no spec
  run). `open-seed` still runs only after the yes and still refuses a draft changed since it was
  shown, now including a spec draft that appeared.
- **The register is never edited by `seed`; `inbox-commit` alone commits it.** Nothing here
  writes the register.
- **Every writing skill has one WAIT asked in a dialog with 2–4 answers, its yes options carrying
  the preview.** The hold-only question has four answers. `yes, hold until …` is its one yes and
  carries the seed preview. `draft the spec now`, `edit the intent` and `change the tier` approve
  nothing, so neither skill gains a WAIT.
- **Narrow `allowed-tools`.** Intent's new `status --json` falls under its existing `status *`
  rule. Build adds no command.
- **Autopilot.** `autopilot.py`, `landing.py` and the `[review] sensitive` paths are untouched.
  `cmd_hold()` and `open-seed` already refuse under autopilot. Autopilot reads `next_up.items`,
  which is unchanged.
- **`seed_command()` is a pinned copy of `cmd_seed()`'s refusals that hang on a seed alone.** Those
  (ignored `.sdlc/work/`, an `Issue:` line) are unchanged, so the pin holds.
- **The board reads `next_up()` through one call, `register()`.** It gets a new `seeds` key it
  ignores, and its columns are unchanged.

No invariant needs to change.

## Alternatives rejected

- **Make `status` show a seed whose `After:` seeds are taken as `waiting`.** That would reverse a
  pinned placement, and the seed can already be opened. The wait now lives on the change's
  `depends_on:` and hold, where the intent wants it.
- **A new read-only `sdlc.py seeds` command.** A new command adds surface (`READ_ONLY`,
  `ALLOW_RULES`, `docs/FEATURES.md`, retro's `surface`) to say what `status --json` can carry in one
  key, which the factory already reads.
- **Reuse `groups` for a single `/sdlc:intent <id>`.** `groups` needs a slug and a tier, which
  Step 2 proposes after Step 0. It is also the batch's reader, whose `after` ordering is a
  different rule.
- **Draft the Tier 2's spec anyway and hold at `stage: design`.** The spec would be written against
  the base before the change it waits on lands, which is the staleness 291's hold at `plan`
  exists to avoid.
- **Have `seed` write `depends_on:` into the draft itself.** The model drafts the intent from the
  template; `seed` writes only `entry.md`. R8's refusal gives the same guarantee without a second
  writer of the draft.
- **Offer a plain `yes` in the hold-only question.** A Tier 2 with no spec can't be built, so that
  yes would have to draft a spec inside an approval that didn't show one. `draft the spec now`
  goes back to the ordinary path instead.

## Verification

- `./check.sh`: ruff, the formatter check, pytest and `claude plugin validate --strict` all pass.
  pytest reports no failures and includes every test R1–R11 name.
- `uv run --group dev pytest -q tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py -n auto`:
  all pass.
- `uv run --quiet --script scripts/sdlc.py status --json` from the main checkout prints
  `next_up.seeds` with an entry for every idea and bug. While a change naming a seed's `After:`
  entry is open, that seed's `depends_on` holds the change's number. Its `items` are unchanged
  from before the change.
- **The person's checks** (each a paid model call, never a requirement's check):
  - `sdlc.py run-cases` for the `build` and `intent` cases.
  - One real run: with a seed whose `After:` seed is an open change, run
    `/sdlc-factory:build <id>` from the main checkout. Healthy looks like this: no spec-writer run
    for a Tier 2; a question opening with the wait, its first answer `yes, hold until <n> land`;
    after the yes, a change at `stage: plan` with `depends_on: [<n>]` and `runs/held.md`; and
    `/sdlc:status` showing it held, not the seed as waiting.
  - With a seed whose `After:` seed is open but untaken: the refusal names that seed and says no
    change has taken it.

