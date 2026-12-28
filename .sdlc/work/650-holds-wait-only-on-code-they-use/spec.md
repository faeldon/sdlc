---
id: 650
slug: holds-wait-only-on-code-they-use
kind: spec
created: 2026-12-28
updated: 2026-12-28
---

# 650 — A factory build waits only on code it uses · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. An overlap question recommends `yes`.** If no wait holds (`hold.first` false, so overlaps alone), `held_question()` gives `hold.recommended` `"yes"` whatever the measure, same code included. The dialog offers `yes` first and `hold.answer` second. The rest follow as today, cut to four. `_recommended()` returns one sentence, `Recommended: yes, since the landing train absorbs the overlap with <changes>: a resolve takes minutes, a hold hours.`, where `<changes>` lists every overlapping change. The long question and `held_lines()`'s short form both carry it. The question still names each overlap in the same code (`in the same code as 288-open-one's named_fn`), as `_overlaps()` words it today. Check: `test_a_same_code_overlap_recommends_yes_and_still_names_the_same_code` in `tests/test_holding.py` replaces `test_a_same_code_overlap_offers_the_hold_first_and_recommends_it`. It asserts `recommended == "yes"`, the answer order `["yes", "yes, build once 288 land", …]`, the same-code wording and the new sentence, for a change and for a seed's held question. It fails while line 177's `any(same_code(w) …)` still recommends the hold.
2. **R2. A wait that holds is unchanged.** With a `depends_on` wait or an unread path, the hold stays first, on the holding waits alone, with no `recommended` key. Check: `test_a_mixed_wait_holds_only_on_depends_on` and the `held_question` seed tests already in `tests/test_holding.py` pass unedited.
3. **R3. A hold chosen on overlaps alone waits only on the same code.** If any overlap is in the same code (`same_code()` non-empty), `hold.on`, `hold.answer` and `hold.plain` name only those changes. If none is, they name every overlap, as today. The question still names every overlap with its measure, each worded in the same code or not. Check: `test_an_overlap_hold_waits_only_on_the_same_code` (new, `tests/test_holding.py`), with 288 in the same code and 290 sharing a file only. It asserts `hold["on"] == ["288"]`, `answer == "yes, build once 288 land"`, and that the question names `290-…` as `not in the same code`. It fails while `held_on = holding or waits` holds every overlap.
4. **R4. The overlaps a narrowed hold leaves out are seen, not new.** After `hold <NNN> --on 288 --approves build --run <digest>` in R3's setup, `runs/held.md` has `HELD: 288` and `SEEN: 290`. `release_state()` reads `starts` true once 288 closes, with 290 still open. Check: `test_a_narrowed_hold_sees_the_rest_and_releases_without_them` (new, `tests/test_holding.py`).
5. **R5. `runs/held.md` records each id's kind.** Every record `hold` writes, plain or approving, has a `KINDS:` line after `SINCE:`. It lists each id on `HELD:`, in the same order, as `<id> dependency` or `<id> overlap`, comma-separated (`KINDS: 288 dependency, 290 overlap`). An id is an `overlap` when `waits_on()`, as `cmd_hold` reads it before the hold, gives its change a wait whose `hold` is false. It is also an `overlap` when the record already there kinds it `overlap`, so a later hold on the same ids keeps the kind an earlier one put on `depends_on:`. Every other id is a `dependency`: it was on the change's `depends_on:` before any hold, its path was unread, or no wait names it. An approving record's `KINDS:` line is part of the body the records ledger vouches before it is written. Check: `test_the_hold_record_says_each_id_s_kind` (new, `tests/test_holding.py`). It covers a plain overlap hold, an approving overlap hold, a `depends_on` hold, a mixed one, and a plain overlap hold followed by the approving hold on the same id (still `overlap`). It also asserts that `vouched()` holds for the approving record.
6. **R6. The kind is read apart from the ids, and old records read as today.** `run_records.held_kinds(folder)` returns `{id: "dependency" | "overlap"}` for each id the `KINDS:` line names, plus `None` for any `HELD:` id it doesn't name. It returns `None` for no readable record, a record with no `HELD:`, or one with no `KINDS:` line. It never raises. `held()`, `held_since()` and `held_approves()` return what they return today. `holding.held_record()` adds `kinds` from `held_kinds()`. Check: `test_held_kinds_reads_new_records_and_old_ones_read_as_before` (new, `tests/test_modules.py`, beside the `held_since` pin). Over a plain old record (`HELD:` and `SINCE:`), an approving old one with `SEEN:`, a spent one with `RELEASED:` and a new one, it asserts that the three old readers' values are unchanged, that `held_kinds()` is `None` for each old shape, and that `release_state()` on the old approving record decides as before.
7. **R7. The kind never rewrites a record alone.** A rerun of `hold` with the same ids, approval, run and seen leaves the record there, `SINCE:` included, whether or not it has a `KINDS:` line. Check: an assertion in R5's test that reruns `hold` over a record written without `KINDS:` and finds the file byte-for-byte unchanged.
8. **R8. Drafts propose `depends_on:` only for code a change uses.** In `plugins/factory/agents/intent-writer.md`, `depends_on:` is defined as an open change (by number, or a seed id) whose new code, interface or file this one uses. It is empty otherwise, and never there for an order alone, which the landing train settles. `skills/intent/SKILL.md`'s *Affected* asks whether the change uses another open change's new code, interface or file, and puts only those on `depends_on:`. It adds that the human may still name an order they want. Check: the `checks.md` section `## depends_on is proposed only for code a change uses`. It exits 0 while both files, newlines folded to spaces, hold `new code, interface or file`, and neither holds `it must land after` or `Ask too whether it waits on another open change`.
9. **R9. The docs say the new rule, and the build skill stays inside its budgets.** These all say the recommendation is `yes` for any overlap and that a hold on overlaps waits only on the same code: `holding.py`'s module docstring and those of `held_question()`, `_recommended()` and `cmd_hold()`, the factory README's hold paragraph (its *Mechanism* account of `start`), and `plugins/factory/skills/build/SKILL.md`. The build skill drops `(`hold` or `yes`)`. The README's `runs/held.md` row names `KINDS:`. Check: the `checks.md` section `## The docs say the overlap rule and the record's kinds`. It exits 0 while the README, newlines folded, no longer holds `the hold, first, when an overlap is in the same code`, and does hold `KINDS:`, and while the build skill doesn't hold `` (`hold` or `yes`) ``. The existing `test_the_factory_build_and_land_skills_stay_under_their_budgets`, `test_the_supervisor_s_prose_stays_under_its_budgets` and `test_the_hold_rule_is_stated_where_it_is_read` pass with their ceilings and words unchanged.

## Design

**The question (`holding.py`).** `held_question()` keeps `holding` and `first` as they are. With `first` false, it separates what it names from what it holds on:

- `named = waits`: every overlap, passed to `_overlaps()` and to the clause, so the question still shows each one with its measure.
- `held_on = holding or [w for w in waits if same_code(w)] or waits`: what `on`, `answer` and `plain` are built from.

`recommended` becomes `"hold" if first else "yes"`, so the `elif recommended == "hold"` branch of `shown` only runs for a wait that holds, as today. `_recommended(named)` loses its same-code branch and returns R1's one sentence over every overlap. `held_lines()` already builds its lines from `waits` and `hold["answer"]`, so it picks up the narrowed answer and the new sentence with no other edit. The `hold.recommended` key stays, its value `yes` whenever it is set, so the build skill's rule ("labelled ` (Recommended)`") is untouched apart from dropping the stale `(`hold` or `yes`)`.

**The hold (`cmd_hold()`).** `cmd_hold` already calls `waits_on()` for an approving hold to find `SEEN:`. It now calls it once for every hold, before `set_depends()`. From that reading and the record already there (`held_record()`), it builds the kinds by R5's rule:

- `overlap` for an id whose wait has `hold` false, or that the old record kinds `overlap`;
- `dependency` for everything else.

R3's narrowed `--on` needs nothing new: `SEEN:` is already every non-holding wait not on `ids`, so 290 lands there (R4). The body becomes `HELD:`, `SINCE:`, `KINDS:`, then, for an approving hold, `APPROVES:`, `RUN:` and `SEEN:`, vouched as today. The rewrite test compares `(on, approves, run, seen, released)`, as it does now, and also compares kinds only when the old record has them (R7). So an old record's `SINCE:` survives a rerun, and the held hours later measured from it stay true.

**The reader (`run_records.py`).** Next to `HELD_RE`:

- `KINDS_RE = re.compile(r"^KINDS: (.+?)\s*$")`;
- `held_kinds(folder)` reads the file the way `held()` does, parses each comma-separated item as `<id> (dependency|overlap)`, skips an item that doesn't parse, and maps each `held()` id to its kind or `None`.

`held()` keeps returning the bare id list, so `sdlc.py` (`status`, line 17819; `needs_of`, line 5432), `board.py` and `machine_pool.py` read exactly what they read now. `holding.held_record()` adds `"kinds": factory.run_records.held_kinds(folder)`. No caller acts on the kinds yet. They are there for a later measure (see the open questions).

**The prompts.** In `intent-writer.md`, the `depends_on:` clause in the frontmatter list is rewritten as R8 says, in place, without growing the agent prompt by more than a line. In `skills/intent/SKILL.md`, the *Affected* bullet's "Ask too whether it waits on another open change" sentence is rewritten in the same way. Neither file's `ready` seed handling, where an `After:` seed's change goes on `depends_on:` (`skills/intent/SKILL.md` line 67, `autopilot.open_seed()`), changes: an `After:` line is the person's word. Neither does a batch's `after` grouping (`skills/intent/batch.md`).

**Edge cases.**

- A same-code overlap that is also on `depends_on:` holds first, as a `depends_on` wait (R2), and is kinded `dependency`.
- An unread path holds first (R2), and its id is a `dependency`.
- An overlap whose change closed between the question and `hold` is refused by `cmd_hold` as today (`dep_states()`).
- A record whose `KINDS:` line names an id not on `HELD:` has that item ignored.
- A `KINDS:` word other than the two parses as no kind (`None`).

## Contracts touched

- **A hold is the person's answer, never autopilot's** (*Autopilot*; `cmd_hold`'s refusal). Untouched: R1 only reorders and rewords a question the person answers, and `cmd_hold` still refuses under `autopilot_running()`. The narrowed hold (R3) is visible in the answer's own words (`yes, build once 288 land`), so the yes sees exactly the set it approves. That keeps the build skill's WAIT promise (process doc, *Always Tier 2*: what a WAIT approves).
- **The records ledger vouches an approving hold before it is written** (`holding.py`'s docstring, `_vouch()`). The `KINDS:` line is inside the vouched body. `vouched()` and `release_state()` are unchanged.
- **`sdlc` reads a factory record only through `run_records.py`, and `factory.py` never imports `sdlc.py`** (*The factory*). The new reader lives in `run_records.py`, which both load. `KINDS_RE` is its constant there, as `HELD_RE` is. No copy of it goes into `sdlc.py`.
- **A change to what a file the plugin writes means** (process doc, *Always Tier 2*). `runs/held.md` gains a line beside the old ones, and every old line keeps its meaning. `HELD:` is still the bare ids, because `sdlc.py`, the board and `machine_pool.py` read it. A record written before this change reads as today (R6). That covers the review doc's *A new rule blind to a kind already there*: R6's test names every record shape the reader can meet.
- **The scripts run on Windows.** The record is still written with `newline="\n"`, and the reader opens with `encoding="utf-8", errors="replace"`, as `held()` does.
- **Frontmatter values read as text, never YAML.** `set_depends()` and `depends_ids()` are unchanged.
- **Skill size budgets** (*Invariants*, `tests/test_skills.py`). The build skill's edit removes words, and no ceiling is raised (R9). `skills/intent/SKILL.md` has no byte ceiling test, so its sentence is rewritten in place, not added to.
- **The design rule** (a prescription added to prose says why a fact or tool wouldn't do). R8 rewrites an existing prescription rather than adding one. The fact the drafts lack, whether this change uses another's new code, isn't knowable to the script from an intent alone, which is also why the overlap hold isn't dropped.

No invariant needs to change.

## Alternatives rejected

- **Dropping the overlap hold altogether, or holding only on a true API dependency.** No rule can tell a real dependency from an intent alone, and such a rule would miss a change that ports another change's text (615). The hold stays one answer away (intent, *Adds or removes*).
- **The subtraction: no `recommended` key, `yes` simply first.** This would remove a field the build skill reads and its labelling rule, for no saving in code: `recommended` already exists and the skill's rule is generic. Keeping it means the skill's prose shrinks instead of being rewritten.
- **Narrowing the hold by an overlap's size or `sensitive` flag.** The measure is shown and never decides (`waits_on()`'s rule, 460). Same code is the one signal the person already sees named in the question.
- **The skill passing kinds to `hold` (`--kinds`).** The supervisor would relay what the script can compute from `waits_on()`, and a mistyped kind would corrupt the measure. Logic a record depends on goes in the script.
- **Putting the kind into `HELD:` itself (`HELD: 288 overlap`), or as separate `DEPENDS:` and `OVERLAPS:` lines.** The first changes the format every `held()` caller parses, and a base-branch reader of another version (*Two versions of the plugin's code in one run*) would misread it. The second takes two lines where one says it, and an empty one is ambiguous against an old record. One additive line keeps `held()` byte-for-byte.
- **Refusing a `depends_on:` the script can't trace to used code.** The person may still declare an order (the 595 and 603 advice ordering was a fair preference), so the rule is on what drafts propose, never on what `start` accepts.
- **A retrospective figure for the two kinds now.** It is deferred: the record has to exist before a figure can be counted (intent, open question 1).

## Verification

- `./check.sh` passes: ruff, the format check, the whole pytest suite, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_holding.py tests/test_modules.py -k "hold or held"` runs R1 to R7's tests and passes.
- `uv run --group dev pytest -q tests/test_skills.py -k "budget"` stays green with its ceilings unchanged (R9).
- `uv run --quiet --script scripts/sdlc.py accept <NNN>` runs the two `checks.md` sections (R8, R9) and exits 0.
- For the person, at their discretion: the next `/sdlc-factory:build` that overlaps an open change in the same code shows `yes (Recommended)` first, names the same code, and offers `yes, build once <same-code changes> land` second. After a hold, its `runs/held.md` has a `KINDS:` line.

