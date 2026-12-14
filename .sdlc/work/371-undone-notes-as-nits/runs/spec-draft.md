---
id: 371
slug: undone-notes-as-nits
kind: spec
created: 2026-12-14
updated: 2026-12-14
---

# 371 — The approver files nit-sized undone notes as nits, and the factory offers them to the next change on their paths · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Part 1: the approver's `→ nit:` disposition, and filing it at landing.

R1. **A `→ nit:` line reads in every shape.** `UNDONE_RE` (`plugins/factory/scripts/factory.py`) accepts a fourth disposition, `nit`. `landing.read_proposals()` reads `- UNDONE: <item text> → nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` as `("nit", paths, title, theme, cost, value)`, with each path's backticks stripped. The same item reads identically when written:
- on one line;
- wrapped onto indented lines, with the `→` on a line below;
- inside one pair of backticks;
- with backticked paths;
- with extra spaces inside the `{…}`.

Check: `tests/test_land.py::test_read_proposals_reads_a_nit_in_every_shape`, parametrized over those five shapes. It fails if any shape reads otherwise or not at all.

R2. **A `→ nit:` that can't be filed is carried as a seed, never filed and never a refusal.** This covers a `→ nit:` with:
- no path;
- no `{…}` weights;
- a cost outside `NIT_COSTS` (`L`);
- a value outside `NIT_VALUES` (`high`);
- a tail that doesn't split into paths and a title.

`land_parts()` gives such an item as a seed titled by the nit's title, or by the note's first sentence when no title reads. Its `shown` line says why: `seed: <title> (proposed as a nit, but <why>)`. Check: `tests/test_land.py::test_a_nit_that_cant_be_filed_is_carried_as_a_seed`, one case per cause. It fails if any of them yields a `nit` part or a refusal.

R3. **The landing's question and preview show each nit to file.**
- `land_parts()` gives a fileable `→ nit:` item a `nit` dict (theme, paths, cost, value, title) and a `shown` line: `filed as a nit, [nit] <title> (<theme>, <cost>, <value>; <paths>)`.
- `land_shown()` lists it under *Undone notes* as `<text> → <shown>`.
- `land_question()`'s undone clause names nits when any change in the batch has one, for example `its undone notes carried, filed as bugs or nits, or dropped`.

Check: `tests/test_land.py::test_land_check_shows_an_undone_nit_and_the_question_names_it`, through `cmd_land_check()`.

R4. **On the yes, each nit is held as a `[nit]` entry that core reads with no problem.** `_dispose()` appends the entry to the change's `entries.md`:
- `## [<id>] [nit] <title>`;
- the body `Left undone by <change>, filed as a nit when it landed: <text>` followed by `See <rel>/notes.md in its commit.`;
- then the lines `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: <change>`.

It also:
- takes the id from the same single `next-entry` call as the seeds, bugs and agents' nits;
- ticks the note `→ nit: <id>`;
- adds the id to `land`'s `filed_nits`.

Check: `tests/test_land.py::test_land_files_an_undone_nit_that_sdlc_nits_reads`. It runs `land` and asserts the ticked note and `filed_nits`. It then asserts that `sdlc.py`'s `held_entries()` on that `entries.md` has no problems and holds the id. Finally it appends the chunk to a register and asserts `nit_entries()` returns the nit with its paths, cost and value and no problems. It fails if any of those lines is missing or malformed.

R5. **A rerun files nothing twice.** A second `land` on a change whose undone nit is already ticked writes no second entry and asks `next-entry` for no id for it. Check: `tests/test_land.py::test_a_landing_rerun_files_an_undone_nit_once`.

R6. **An approver's nit is not counted against `NIT_CAP`.** With `NIT_CAP` agents' nits to file and one undone `→ nit:`, every one is filed. `land_signals()`'s `nits` signal counts the agents' nits alone; the undone nit is counted in the `undone` signal, as every undone note already is. Check: `tests/test_land.py::test_an_undone_nit_is_not_counted_against_the_cap`.

R7. **Today's replies read exactly as before.** A `decision.md` holding only `→ seed:`, `→ dropped:` and `→ bug:` lines, wrapped, backticked or plain, gives the same `read_proposals()`, `land_parts()`, `land_shown()` and `land_question()` as before. A note with no disposition is still carried as a seed. Check: these existing tests, which pass unedited:
- `tests/test_land.py::test_a_wrapped_undone_item_reads_as_its_one_line_twin`;
- `test_a_wrapped_undone_item_stops_at_the_next_item`;
- `test_land_check_shows_a_wrapped_undone_items_disposition`;
- every other test in `tests/test_land.py` that asserts a seed, dropped or bug disposition.

R8. **The approver is asked for `→ nit:` and told when to use it.** `plugins/factory/prompts/approve.md`'s `undone` part names the `→ nit:` form. It says to use it rather than `→ seed:` for a small, local fix on named paths that a later change on those paths can take in, with cost `S` or `M` and value `med` or `low`. The recorded prompts in `tests/prompts/approve*.txt` are re-recorded from it. Check: `tests/test_prompts.py`'s golden test, which fails if the script sends any other text.

Part 2: the factory offers the open nits on a change's paths.

R9. **One reader decides which nits are offered.** `factory.py`'s `offered_nits(main, base, texts, exclude)` reads `sdlc.py nits` once from the main checkout, as `_seed_nits()` does. Its rules:
- It keeps only nits with `building` and `taken_by` both null, that are not in `exclude`, and that touch a path `holding.named_paths()` reads in `texts`.
- A nit touches a path when its path equals a named file, sits under a named directory, or is a directory holding a named file.
- Each kept nit comes with its id, title, theme, cost, value and paths.
- When `sdlc.py nits` can't be read, the result is `[]` with a warning, never a stop.

Check: `tests/test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths`, with cases for:
- a file match;
- a directory each way;
- a nit claimed by `building`;
- a nit claimed by `taken_by`;
- an excluded id;
- an unreadable register.

R10. **A change's spec-writer is offered them.** On a first draft (not `--revise` or `--recheck`), `agent <change> --task spec` appends `plugins/factory/prompts/spec.md`'s new `nits` part. That part lists each `offered_nits()` result for the intent's text, excluding the ids the intent already names. The part is left out when the list is empty or when `autopilot_running()`, so either prompt is byte for byte today's. Checks in `tests/test_factory_decisions.py`:
- `test_the_spec_prompt_offers_the_nits_on_the_intents_paths`;
- `test_an_autopilot_spec_prompt_offers_no_nits`;
- `tests/test_prompts.py`'s spec goldens, unchanged.

R11. **A seed's spec-writer is offered them.** `cmd_seed_spec()`'s first draft appends the same `nits` part, from the draft intent's text, excluding the group's own nits. Check: `tests/test_factory_seed.py::test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths`, run on a fake `claude` that records its argv.

R12. **`seed` offers them for a Tier 1's Approach.** `cmd_seed()`'s output gains `offered_nits`: `offered_nits()` over the group's `entry.md` text, excluding the group's own nits, and `[]` when none. It writes nothing more than it does today. Check: `tests/test_factory_seed.py::test_seed_offers_the_open_nits_on_the_entries_paths`, which also asserts the folder holds only `entry.md`.

R13. **The seed's question shows every nit taken in beyond the group.** For a seed, `start` names in its question every id on the drafts' `Nits taken in:` line that isn't one of the group's nits, as `, taking in nit(s) <ids> from the register`. For a Tier 1, the preview also shows the Approach's `Nits taken in:` line; a Tier 2's preview already shows it, inside `## Requirements`. Check: `tests/test_factory_seed.py::test_seed_question_names_the_nits_taken_in_beyond_the_group`, one case per tier.

R14. **`start` refuses a nit that isn't free.** For a seed, `start` refuses, writing nothing, when the drafts take in an id that isn't an open nit no change claims (`_seed_nits()`). It names the id. Check: `tests/test_factory_seed.py::test_seed_start_refuses_taking_in_a_claimed_nit`, asserting no `shown` file.

Each sentence the change adds to an agent, skill or doc is checked by `checks.md`, not the suite:
- the approver's disposition bullet (`plugins/factory/agents/approver.md`);
- the spec-writer's *Nits taken in* bullet (`plugins/factory/agents/spec-writer.md`): take in the nits the intent names, and of those the prompt offers, the ones of cost `S` or of the change's own theme whose path the design edits; name in its questions the ones it took and the ones it left;
- the build skill's S2, which replaces "Take in no nit but the group's";
- the land skill's dispositions and `entries.md` lines;
- the factory README's landing paragraph;
- REFERENCE.md's `[nit]` fields, where `Raised by:` carries no pass for an approver's nit.

`checks.md` holds one section per file, each a `grep -F` of the new sentence's key words.

## Design

**Assumptions checked in the code.**
- `UNDONE_RE` and `BUG_PROPOSAL_RE` live in `factory.py`, and `landing.read_proposals()` is their only reader. `scripts/factory_records.py` holds no copy of either: grep finds none, so no pinned copy changes.
- Close files whatever the change's `entries.md` holds, inside the `Close` commit (`sdlc.py`'s `held_entries()` and `register_plan()`). It is indifferent to an entry's kind, so core needs no change to file a nit.
- A `[nit]` reads with no problem in `nit_entries()` only when it has all of:
  - a `Theme:`;
  - `Paths:`;
  - `Cost:` in `S|M`;
  - `Value:` in `med|low`;
  - `Raised by:` matching `NIT_RAISED_RE`, whose `(pass)` is optional.

  The `→ nit:` form must therefore carry a theme, and its weights must be in range.
- `sdlc.py`'s `nit_touches()` matches a nit's path against files only. A directory named in a draft would miss a nit on a file under it, so `offered_nits()` matches by its own rule (R9) over `sdlc.py nits`'s full list.
- The spec-writer has only `Read`, `Grep` and `Glob`, and the factory's skills call only `factory.py`. So the script computes the offer: the spec-writer gets it in its prompt, and the supervisor gets it in `seed`'s output.
- Autopilot drafts a spec through the same `agent <num> --task spec`, which `autopilot_running()` can tell apart.
- A landing retires the nits on a change's `Nits taken in:` lines already, in either the intent's Approach or the spec's Requirements (`named_nits()`, `retire_nits()`), and close deletes them in the `Close` commit. An offered nit, once taken in, needs nothing new to leave the register.

**The `→ nit:` form.** `→ nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}`. It reuses two existing forms:
- the reviewers' weights, `{<theme> <cost> <value>}`, read by a regex of `NIT_WEIGHT_RE`'s shape off the tail;
- the bug proposal's `paths: title` split, read with `BUG_PROPOSAL_RE`'s path rule, minus the severity.

Both are forms the approver's model already writes and the rubric already defines. `read_proposals()` keeps its wrap and backtick handling; a `nit` branch beside the `bug` one builds the tuple. A tail that fails to parse yields `("nit", [], title_or_empty, None, None, None)`, and `land_parts()` turns every unfileable case into a seed with its reason (R2). An unfileable nit costs the landing nothing: the note is still carried, and the person sees why it wasn't filed as a nit. This is the "falls back to a seed" choice the intent allows, rather than a refusal like a bad bug's: a bug's severity is a policy word, while a nit's worst case is one more seed, which is today's behaviour.

**Landing.**
- `land_parts()` adds the `nit` branch.
- `land_shown()` and `land_question()` add the words.
- `_dispose()` changes as follows:
  - Its `seeds` list becomes every undone item that takes an id: a seed, a bug or a nit.
  - It writes each nit's chunk in R4's shape. `Raised by: <change>` carries no `(pass)`, since the approver runs no review pass, and `NIT_RAISED_RE` accepts it bare.
  - It ticks the note `→ nit: <id>`.
  - It appends the id to `filed`.
- `land_signals()` is unchanged: an undone note is already the `undone` signal, so a change with an approver's nit never lands by `auto`.
- Autopilot's `land --by autopilot` already disposes as proposed (`_dispose()` runs for `person` and `autopilot`), so it files approver nits as it files approver seeds today.
- `TICKED_RE` and `land_message()` are left alone. Neither lists bugs today, and the intent doesn't ask for nits there.

**The offer.** `offered_nits()` sits in `factory.py` beside `_seed_nits()`. It calls `holding._tracked(main, base)` and `holding.named_paths()`, which `waits_on()` already uses on the same drafts. It is called from three places:
1. `_task_prompt()` for `task == "spec"`, first draft only. It reads the change's `intent.md` and excludes the ids `taken_lines()` or the Problem already names, then appends `prompt_part("spec", "nits", nits=…)`. That part is one line: `These open nits sit on paths this change names: ${nits}. Take in only those of cost S, or of the change's own theme, whose path your design edits; each one taken becomes a requirement and goes on the Nits taken in: line; name in your questions each one you took and each you left.` Each nit renders as `<id> "<title>" (<cost> <value>, <theme>; <paths>)`, joined with `; `. The part is skipped under `autopilot_running()`.
2. `seed_spec_prompt()`: the same part, appended after `spec.seed`, from the seed's draft intent, excluding the group's nits.
3. `cmd_seed()`: `offered_nits` from `entry.md`'s text. Build S2 then says: for a Tier 1, take in those of cost `S` or of the change's own theme whose path the change will edit, on the Approach's `Nits taken in:` line; for a Tier 2, leave them to the spec-writer, which is offered them from the intent. This is the split `/sdlc:intent` and `/sdlc:spec` make by hand.

**Showing what the yes approves.**
- For a change's spec, the WAIT's preview is the draft's `## Requirements`, which holds its `Nits taken in:` line, and the spec-writer's questions name each one taken.
- For a seed, `seed_question()` gains the clause from R13, and `seed_preview()` shows a Tier 1's `Nits taken in:` line. `start`'s `shown` hashes already cover the drafts, so `open-seed` refuses a taken-in line edited after the question.
- `cmd_seed_start()` adds R14's refusal next to `missing_nits()`. It reuses `_seed_nits()`, called only when the drafts take in an id beyond the group, so a run with none costs no extra `sdlc.py` call.

**Edge cases.**
- A nit on a path the change names, but which another open change already takes: not offered (R9), and refused if typed in anyway (R14, seed path).
- The register can't be read: no offer, with a warning (R9). The spec-writer runs as today.
- A Tier 2 seed that skips S3 for a `depends_on:` hold: its spec is drafted at release through path 1, so it is offered nits then, on that day's register.
- An upgraded change's spec draft: path 1, offered nits as any first draft.

**Boundaries.**
- *Always:* every approver nit and every offered nit taken in is shown in the question whose yes files or takes it.
- *Asks first:* nothing new. The landing and build WAITs already ask.
- *Never:*
  - filing a `[nit]` with no paths or out-of-range weights;
  - taking in an offered nit under autopilot;
  - editing the register outside `entries.md` and the `Close` commit;
  - a factory skill calling `sdlc.py`.

## Contracts touched

- **The `decision.md` format the approver writes and `landing.py` reads.** Extended, never redefined. The existing `seed`, `dropped` and `bug` lines and the undisposed fallback read as before (R7). `factory_records.py` holds no copy of `UNDONE_RE`, so no pinned copy moves.
- **The register is committed only by `inbox-commit` or inside the `Close` commit.** An approver nit is held in `entries.md` like a seed (R4), and an offered nit is retired by the existing `Retire` lines. Nothing touches `inbox.md` on the branch.
- **Writing skills' WAIT shows what the yes approves, with the script's own text as the preview.** The landing's `question` and `shown` and the seed's `question` and `preview` are worded by the script (R3, R13). No skill words its own.
- **`factory.py` never imports `sdlc.py`; core's copies of the factory's parsing live in `factory_records.py` alone.** `offered_nits()` runs `sdlc.py nits` through `_sdlc()` as a subprocess, as `_seed_nits()` does, and core gains no new copy.
- **Every call to a script is the plugin's own; narrow `allowed-tools`.** The build skill runs no new command: the offer comes in `seed`'s existing output, so no `Bash(...)` rule changes.
- **Agents that judge have no Write.** The spec-writer's tools are unchanged; it is told the offer and writes nothing.
- **Autopilot never takes what only a person approves.** An offered nit is left out of autopilot's spec prompt (R10), and taking cheap nits under autopilot stays with seed 2026-11-21-47. An approver nit under autopilot is filed as its seeds are today.
- **"A reader of what an agent writes, built for one shape"** (REVIEW.md). R1 tests five shapes, and R2 makes every unreadable tail a seed with its reason rather than a silent drop.
- **Prompt files match what the script fills** (`tests/test_prompts.py`). The new `nits` part's placeholder is `${nits}`. The approve goldens are re-recorded, and the spec goldens stay unchanged because the part is absent when nothing is offered.
- **Windows.** The new writes go through the existing `write_text(..., newline="\n")` calls. Paths compared with git's output are POSIX: `named_paths()` already works on git's listing.
- **`defaults/` and `templates/`:** untouched, so no `record` or drift.

No invariant needs to change.

## Alternatives rejected

- **A keyed syntax for `→ nit:` (`cost=S value=med paths=…`).** It would be a third form for the approver to learn, when the reviewers' `{theme cost value}` and the bug's `paths: title` are already defined, parsed and rubric-backed.
- **Refusing a malformed `→ nit:`, as a bad bug is refused.** It would keep the change out of the landing over what is at worst one more seed, today's behaviour. A seed with its reason shown costs nothing.
- **Counting approver nits toward `NIT_CAP`.** The cap limits how many reviewer nits a change adds. An undone note is one register entry whatever its kind, so capping it would only turn the sixth into a seed, which is the pile this change exists to shrink.
- **Filing approver nits through the agents' nit path (`agent_findings()`, `finding_dispositions()`).** Those are keyed by review round and role and weighed across rounds. An undone note has neither, and forcing it in would let a later round's absence mark it `fixed`.
- **A new read-only `factory.py nits <seed>` command for the Tier 1 offer.** It would mean a new allowed-tools rule, a feature-map entry and a README row for one list. `seed`'s output carries it, read from the entries the intent is drafted from.
- **Letting the spec-writer run `sdlc.py nits` itself.** It has no Bash, and giving it one widens a judging agent's tools.
- **Offering nits in the supervisor's intent for a Tier 2 as well.** That would offer them twice and depart from the hand path, where `/sdlc:intent` leaves a Tier 2's nits to `/sdlc:spec`.
- **Matching through `sdlc.py nits --touching`.** `nit_touches()` misses a nit on a file under a directory the draft names. Changing core's rule would change what `/sdlc:intent`, `/sdlc:spec` and `preflight` offer, which the intent doesn't ask for.

## Verification

- `./check.sh` passes in full: ruff, `ruff format --check`, pytest and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -n auto` passes, R1–R14's tests among them.
- The approve goldens are re-recorded as `tests/test_prompts.py`'s docstring says (`SDLC_RECORD_PROMPTS=1`). The diff of `tests/prompts/approve*.txt` changes only the `undone` sentence, and no `tests/prompts/spec*.txt` file changes.
- Every `checks.md` section passes through `factory.py precheck`; each is a `grep -F` on one file.
- Checks only a person runs:
  - If `preflight` names cases in scope (the build and land skills changed), the skills' cases (`sdlc.py run-cases`), a paid run.
  - The first real factory landing whose approver proposes a `→ nit:`. Its question should show `filed as a nit, [nit] …`, its `Close` commit should add a `[nit]` entry that `sdlc.py nits` lists with no `problems`, and a later factory spec on that path should name the nit in its questions.

