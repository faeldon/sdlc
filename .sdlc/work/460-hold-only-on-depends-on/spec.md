---
id: 460
slug: hold-only-on-depends-on
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 460 — A change holds for another only on depends_on, and a same-code overlap is a signal · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every test named here is in `tests/test_holding.py`. Where a test exists today it is rewritten, not added, as the intent asks ("the tests that pin 302 R6's same-code hold are updated").

R1. `waits_on()` gives a wait `hold: true` only when its `why` holds `depends_on`, or one of its `overlap` paths is `unread`. An `edits` wait whose open change edits a function the texts name gets `hold: false`, and its measure still lists that function on `touched`. This applies to a `def` in code and to a heading in a `.md` file. Check: `test_a_hold_is_offered_only_for_depends_on`, the rewrite of `test_a_hold_is_offered_only_for_the_same_code`. The `same` and `section` cases assert `touched == ["named_fn"]` and `["Writing a tracker"]` with `hold is False`. The `dep` case still asserts `{"change": "288-open-one", "why": "depends_on", "hold": True}`. The test fails if a same-code overlap holds again.

R2. A shared path git couldn't read still holds. A path the open change deleted is measured with every named span it had on `touched`, and no longer holds. Check: `test_an_unread_path_holds_and_a_deleted_one_is_measured`, the rewrite of `test_a_deleted_or_unread_path_holds`. It asserts `unread is True and hold is True` for the Latin-1 file, and `(["named_fn"], False)` for the deleted one.

R3. The measure is unchanged. `overlap_of()` returns the same nine fields with the same values, and `wait_text()` still words a touched path `same code: <symbols>`. Check:
- `test_an_edits_wait_carries_its_overlap`: the overlap dict is unchanged, and `hold` is now asserted `False`.
- `test_the_diff_is_read_against_the_fork_in_its_old_lines` and `test_a_users_diff_config_changes_no_hunk`: each `touched` list is asserted as today, and each `hold` as `False`.
- `test_each_wait_is_shown_with_its_measure`: unedited.

If a requirement here narrowed or dropped the measure, these would fail.

R4. Take a change whose only waits are `edits` overlaps, at least one in the same code. Its question offers `yes` first, and `hold.first` is false. Its answers are the plain question's. `hold.typed` ends with `hold.answer` and then `hold.plain`. The opening clause names the same code: `008-reopen-drafts overlaps 288-open-one (<wait_text>), not yet closed, in the same code as 288-open-one's named_fn: the landing train absorbs that. Typed, `yes, build once 288 land` holds it instead: ` followed by the hold's `sets` sentence as today. The clause never says `not in the same code`. `start`'s preview opens with `Waits on: 288-open-one (...same code: named_fn)`. A seed held through `held_question(..., seed=True)` follows the same rule. Check: a new test, `test_a_same_code_overlap_asks_yes_first_and_says_so`. This is new behaviour, not a revert-only change, so it earns a suite test.

R5. With no overlap in the same code, the question and preview are word for word what they are today. Check: `test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed` (302 R9) passes unedited.

R6. Take a change with a `depends_on:` wait on 288 and a same-code `edits` wait on 289:
- The hold comes first: `hold.on == ["288"]`, and the answers open `["yes, build once 288 land", "yes"]`.
- The clause ends `It also overlaps 289-open-two (<wait_text>), in the same code as 289-open-two's named_fn: the landing train absorbs that.`
- A second, other overlap that isn't the same code is worded `not in the same code` as today.

Check: `test_a_mixed_wait_holds_only_on_depends_on`, the rewrite of `test_a_mixed_wait_holds_only_on_the_same_code`.

R7. An approving hold's yes is not spent by a new `edits` wait, same code or not. With every id the hold waits on closed, and only a new overlapping change opened since the yes:
- `released.starts` is true and `released.why` is `[]`.
- `start` writes nothing to `runs/held.md` and gives no `released.voided`.
- `start`'s preview opens with the new wait's `Waits on:` line, so the build skill shows it as the run starts.

Check: `RELEASE_CASES` in `test_a_released_hold_starts_only_when_nothing_changed`. Its `new edits wait` case now expects `starts` true. A new `new same-code wait` case, opened by a change that edits a function the intent names, expects the same. The test fails if either voids the yes.

R8. An approving hold's yes is still voided by a new wait whose `hold` is true:
- A `depends_on:` id added to the intent after the yes, naming an open change the record never weighed, puts `a new wait the yes didn't weigh: 291-…` in `released.why`.
- So does a new `edits` wait with an `unread` path.

Check: a `new depends_on wait` case in `RELEASE_CASES`. Also an `unread` assertion in the same test, calling `release_state()` on the approved fixture with `start`'s `waits_on` holding one `hold: true` wait and one `hold: false` wait. Only the first is named.

R9. The `runs/held.md` record keeps its shape and how it is read:
- `hold --approves` still writes `HELD:`, `SINCE:`, `APPROVES:`, `RUN:` and `SEEN:`.
- `SEEN:` lists every overlap the yes saw whose `hold` is false. Same-code ones are now among them.
- A record written before this change reads and releases as it does today.

Check:
- `test_seen_names_every_overlap_the_yes_saw`, the rewrite of `test_seen_names_only_what_the_train_absorbs`: held on `depends_on` 288 with 289 (same code) and 290 (other), it asserts `SEEN: 289, 290`.
- `test_a_mixed_wait_releases_once_the_holding_change_closes`, rewritten: held on `depends_on` 288 with 289 seen, it starts once 288 closes while 289 is open. A same-code 290 opened afterwards doesn't stop it. 290 added to `depends_on:` does.
- `test_an_approving_hold_records_its_run_and_is_vouched`, unedited.

R10. The rule is stated where it is read:
- `waits_on()`'s docstring and `holding.py`'s module docstring say a wait holds only for `depends_on` or a path git couldn't read, and that the same code is measured and shown.
- The build skill's *What the change waits on*, *A hold whose yes approved the run* and *With a `hold`* paragraphs say the same, and that a new overlap after the yes stops nothing.
- The factory README's paragraph on holds, its paragraph on a released hold, and its `runs/held.md` row say the same.

Each new phrase sits on one line, so a `grep` finds it. Check: a `checks.md` section, *The hold rule where it is read*, one `sh` block of `grep -qF` calls only, so `precheck` may run it:
- `grep -qF 'true for `depends_on` alone' plugins/factory/scripts/holding.py`
- `grep -qF 'only for a `depends_on:` wait' plugins/factory/skills/build/SKILL.md`
- `grep -qF 'only for a `depends_on:` wait' plugins/factory/README.md`
- `grep -qF 'a new overlap stops nothing' plugins/factory/skills/build/SKILL.md`
- `grep -qF 'a new overlap stops nothing' plugins/factory/README.md`

The existing pins still pass: `test_the_hold_rule_is_stated_where_it_is_read`, `test_the_holding_docstring_holds_the_rules` (it needs "same code" and "SEEN:" in the module docstring) and `test_the_docs_point_to_the_holding_module`.

## Design

**What I checked in the code first.**
- The hold rule lives in one expression: `waits_on()`'s `wait["hold"] = ...` in `plugins/factory/scripts/holding.py`.
- `held_question()` decides `first` from those `hold` values. `cmd_start()` (`factory.py`, `_start_out()`) and `cmd_seed_start()` are its only callers.
- `release_state()` voids on `new and start.get("hold")`. `start` gives a `hold` dict whenever a fresh change has any wait (`held_question()` always returns one, `first` true or false). So today any new wait voids a yes, an `edits` wait the question itself would put `yes` first for included. That is the intent's third problem, confirmed.
- **Autopilot never reads `waits_on()` or `start`.** `autopilot.py` has no `holding.` call and no `start` step. `AUTOPILOT_STEPS` holds no `start --for`, and its `"start"` place runs only `stage <num> build`. Its waits are `deps_met()`: `depends` from the intent's `depends_on:` and `after` from `After:` seeds. Its `got["hold"]` is any failed or stopped step.
- So autopilot already opens and builds a seed whose only waits are `edits` overlaps, and its `depends_on` wait still holds it: that Outcome is true today. **`autopilot.py` (a `[review] sensitive` path) is not touched.** The planner's own instruction stays as it is: no two WAVE seeds, and no WAVE seed and a change in flight, touch the same code (`agents/autopilot-planner.md`).

**`waits_on()`** changes one expression:

    wait["hold"] = "depends_on" in found[n] or any(o["unread"] for o in overlaps.get(n, []))

Its docstring's rule paragraph is rewritten. It keeps the measure's description (`named_symbols()`, `symbol_spans()`, `layout_only`, the same code), now as what is shown, and says `hold` is "true for `depends_on` alone, or a path git couldn't read, which errs towards asking". The same code, a file only mentioned, its size and `sensitive` are all shown and never decide.

**`same_code(wait)`**, new in `holding.py`, gives the sorted union of `touched` over a wait's `overlap` entries that are neither `layout_only` nor `unread`, or `[]`. Only `holding.py` calls it, so it lives there (`tests/test_modules.py`'s line). The README must not name it with `()`, since only `waits_on()` and `spend_hold()` may be named there.

**`held_question()`** keeps its structure. Only the words naming the waits that don't hold change, built by one inner helper, `where(ws)`:
- When no wait in `ws` has `same_code()`, the words are today's: `but not in the same code` in the `first`-false clause, and `not in the same code` in the `It also overlaps` sentence. R5's test is unedited.
- Otherwise they are `in the same code as <X>`, where `<X>` is `factory._listed()` of `"<change>'s <listed symbols>"` for each wait with same code, e.g. `288-open-one's named_fn`. In the `first`-false clause this replaces `but not in the same code`. In the `It also overlaps` sentence it replaces `not in the same code`.

`first`, `shown`, `typed`, `on`, `answer`, `plain`, `approves` and `run` are computed exactly as now, from the new `hold` values. So a change whose only waits are overlaps gets `yes` first, with `hold.answer` on `typed`, as a file-only overlap does today.

The docstring's "With any wait that holds (302 R6, `depends_on` or the same code)" becomes "(`depends_on`, or a path git couldn't read)". The words for a same-code overlap are added to its `first`-false sentence. `wait_text()` and `wait_lines()` are unchanged, so the preview's `Waits on:` lines still say `same code: named_fn`.

**`release_state()`** reads only waits that hold:

    new = [w for w in start.get("waits_on") or []
           if w.get("hold") and not any(factory.names_change(w["change"], i) for i in weighed)]

The `if new and start.get("hold")` test and its `why` text stay. A new `edits` wait therefore leaves `starts` true, and `cmd_start()` spends nothing. `start` still gives that wait in `waits_on`, and a fresh change still gets a `hold` dict, so `build_preview()` opens with its `Waits on:` line. The build skill's released path already "show[s] the change and the run as Step 1 does", so the person sees the overlap as the run starts. The docstring's "no change the yes didn't see waits" becomes "no wait that holds (`depends_on`, or an unread path) the yes didn't weigh; a new overlap is shown and stops nothing".

**`cmd_hold()`** is unchanged in code. `seen` still takes every shown wait whose `hold` is false and that isn't among the held ids, which now includes same-code overlaps. The comment above it says so, replacing its "so a same-code change opened while the question was open … is never read as seen". `SEEN:` still sits in `weighed`, so an old record releases exactly as it did. Its only effect now is on a seen change later added to `depends_on:`, which stays weighed, as today.

**Docs.**
- `holding.py`'s module docstring: its second sentence of rules, and the `SEEN:` and release descriptions.
- `plugins/factory/skills/build/SKILL.md`, lines about 201–219, 224 and 573–580: `hold` true for `depends_on` alone; `hold.first` true only for a `depends_on:` wait; a same-code overlap is named as such with `yes` first and the hold typed; a released hold's "no new wait" becomes "no new `depends_on:` wait (a new overlap stops nothing)".
- `plugins/factory/README.md`, about lines 45–54, 65–69 and the `runs/held.md` row near 966–971.

No skill's bash block changes, so no `allowed-tools` rule moves. `AGENTS.md` and `docs/` don't state the same-code hold: grep found it only in these three files and the tests. The autopilot prompt's and planner's "same code" lines are about waves and stay.

**Edge cases.**
- An `edits` wait that is also `depends_on` holds, by `depends_on`.
- A person who types the hold on a same-code overlap gets `depends_on:` set to it by `hold`, so from then on it is a `depends_on` wait and holds until that change closes, as today.
- A Tier 2 seed with no spec draft still needs a `depends_on` wait to offer its hold-only question (`cmd_seed_start()`'s `no_spec` refusal, unchanged). Its other overlaps are worded by `where()`.
- A layout-only edit to a named section has no `same_code()`, so it is worded `not in the same code`, as today.

## Contracts touched

- **Every WAIT asks in a dialog, its yes options carrying the preview** (`tests/test_skills.py`, `test_every_wait_asks_in_a_dialog`, `test_every_wait_names_its_preview`). The build skill's WAIT is unchanged. `yes` and `hold.answer` approve what they approve now. Only which answer is offered first for a same-code overlap changes, and that is a path the skill already handles (`hold.first` false). Nothing starts a run the person didn't approve: a released hold starts only on its own yes, now with an overlap shown beside it.
- **Writes before a WAIT** (AGENTS.md, the eight). `start`'s `RELEASED:` on an approving hold that doesn't start is one of them. This change makes it happen in fewer cases, not more, and adds no write.
- **`holding.py` / `factory.py` line** (`tests/test_modules.py`): `same_code()` is called only from `holding.py`, and no constant, regex or path is added there. The README and AGENTS.md name no `holding.py` function but `waits_on()` and `spend_hold()` (`test_the_docs_point_to_the_holding_module`).
- **Records read by copies, pinned** (`factory_records.py`): `runs/held.md`'s lines and regexes are unchanged, so no copy moves. A hold recorded before this change reads as it did (intent's constraint).
- **Autopilot's guards and `[review] sensitive`**: `autopilot.py` is not edited. Autopilot never read the same-code hold, so it holds and builds exactly as before.
- **Mechanism vs. judgment**: the rule stays in the script. The judgment of a real clash, two changes giving one function different meanings, stays the person's and the supervisor's, now prompted by the question's words.

No policy in `AGENTS.md` needs to change.

## Alternatives rejected

- **Drop the same-code measure altogether** (the subtraction). It is simpler, but it is the only thing that tells the person two open changes edit one named function. That is how a real clash, like 457 and 459 giving `dur()` different meanings, gets typed into a hold. The measure costs a few git reads per shared path and decides nothing after this change.
- **Make the same-code test finer instead of removing the hold**, for example a hunk count, a symbol-count cap, or only the lines a spec quotes. The new change has no diff, so any finer test is still a guess from prose. The landing train already resolves such overlaps routinely (about 61 changes with `runs/land-resolved` against 28 ever held). A better guess would still hold many changes the train would have absorbed.
- **Keep a released yes voidable by any new wait, but show the reason better.** The intent's third problem is that a yes is spent on a wait `start` itself would put `yes` first for. Better words don't stop the person being asked twice.
- **Stop writing `SEEN:`**, since a release now ignores every wait that doesn't hold. That changes a vouched record's shape, which `factory_records.py`'s pins and old holds rely on (intent's constraint). It costs one line per approving hold. Kept.
- **Teach autopilot to read `waits_on()` and hold on a `depends_on` wait through it.** It already holds on `depends_on:` through `deps_met()`. This would add a path to a sensitive file for no change in behaviour.
- **Add a same-code `land-check` signal in this change.** It is a new rule, not the removal the intent asks for, and it is the person's call (see the questions).

## Verification

Run with no person present:

    uv run --group dev pytest -q tests/test_holding.py tests/test_modules.py
    ./check.sh

Healthy output: all pass, ruff and the formatter clean, and `claude plugin validate --strict` passes. In `tests/test_holding.py` these must run and pass:
- the rewritten R1, R2, R6 and R9 tests;
- the new `test_a_same_code_overlap_asks_yes_first_and_says_so`;
- `RELEASE_CASES` with `new edits wait`, `new same-code wait` and `new depends_on wait`.

The `checks.md` section *The hold rule where it is read* exits 0 when run through `factory.py accept` (or `precheck`, since each line is a `grep -qF`).

The person's, never a requirement's check:
- If the factory build skill has eval cases that cover holds, run them with `sdlc.py run-cases`. It is a paid run.
- Optionally, run `/sdlc-factory:build` on a change whose intent names a function another open change edits. The question should offer `yes` first and say "in the same code as …", and typing `yes, build once <n> land` should still hold it.

