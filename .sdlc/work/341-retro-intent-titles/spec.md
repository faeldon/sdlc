---
id: 341
slug: retro-intent-titles
kind: spec
created: 2026-12-12
updated: 2026-12-12
---

# 341 — A retrospective's proposed intent titles are recorded and followed through · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What I took as given, each checked in this checkout:

- The direction doc is the one file `retro-commit` already commits that the skill writes and the script can read back at a commit. `cmd_retro_commit()` allows the direction doc, the register, the product doc and the report it renders itself. The report comes from history and the insights draft, so it can't hold titles the skill chose unless the script reads them from somewhere else first.
- Goals and milestones already have ids that carry from one retrospective to the next, a struck form, and a rule against being dropped silently (`ITEM_RE`, `ITEM_KINDS`, `doc_items()`, and the follow-through refusal in `cmd_retro_commit()`). A proposed intent fits the same machinery.
- An intent's frontmatter is read as text through `frontmatter_list()`, as `fixes:`, `serves:` and `origin:` are. Records of closed changes come from `_change_record()`, and records of open ones from `load_change()`.
- Nothing in `plugins/factory/` copies `ITEM_RE` or `direction_items()`. Autopilot reads only `direction_open()`'s `goals` and `milestones`, through `status --json`.

The requirements:

1. R1. A direction doc line `- I<n>. <title>` is a proposed intent. `doc_items()` reads it as kind `intent` (`ITEM_RE` takes `I`, and `ITEM_KINDS["I"]` is `("intent", "- ", "the direction doc")`). It has the struck forms goals have (`- ~~I2. …~~ Done: 052`, `Dropped: <reason>`, `Revised → I5: <reason>`). `direction_items()` reads `"GMI"`, and its `next_ids` gains `I`. An `I` line in the product doc is a wrong-doc problem. Test: `test_direction_items_read_proposed_intents` in `tests/test_retro.py` fails if an `I` line is skipped, misread or allowed in the product doc.
2. R2. Readers that exist today see no change from an `I` line:
   - `direction_open()` lists no intent under `goals` and adds `intents`, the open ones as `{id, title}`.
   - `_uncited()` never reports an intent.
   - `next_up()`'s milestones are unchanged.
   
   Test: `test_proposed_intents_leave_goals_and_milestones_alone` in `tests/test_next_up.py` runs one doc with and without `I` lines and fails if `goals`, `milestones`, `uncited` or `next_up` differ.
3. R3. `retro-commit` refuses a new direction doc that drops an `I` id the committed doc left open. The refusal says "carry it, or strike it with Done, Dropped or Revised", as it does for goals and milestones. An `I` id already struck may go. Test: `test_retro_commit_refuses_dropping_an_open_proposed_intent` fails if the commit is made.
4. R4. An intent's optional `proposed:` frontmatter line (`proposed: [I3]`) names the proposals the change opens. It is read as text through `frontmatter_list()` onto both `load_change()`'s and `_change_record()`'s records as `proposed`, which is `[]` when the line is absent. Test: `test_change_records_read_proposed` in `tests/test_sdlc.py` fails on a missing or YAML-read value.
5. R5. `follow_through` gains `intents`, scored with `_followed()`. There is one row for each `I` item open in the direction doc at `since`, with the first verdict that holds:
   - `done`, with `change`, when a change closed in the window or open now names the item on `proposed:`.
   - `dropped`, with `change`, when only a change dropped since `since` (`dropped_changes()`) names it.
   - `done` when the doc now strikes it Done.
   - `dropped` when the doc now strikes it Dropped or Revised.
   - `vanished` when it's gone from the doc.
   - `carried` otherwise.
   
   Test: `test_follow_through_scores_the_proposed_intents` has one fixture for each verdict and fails on any wrong verdict.
6. R6. A title alone is never a count. Suppose a change in the window, or open now, has a title equal to a proposal's (compared after `TITLE_ID_RE` strips `NNN — `, case-folded) but doesn't name the proposal on `proposed:`. The verdict is then decided as if that change weren't there, and the row gets `same_title: [<change name>]`, which is a question for the person. Test: `test_a_matching_title_is_a_question_not_a_count` fails if that row's verdict is `done`.
7. R7. Follow-through's `n` and `share` count the intents along with the seeds and milestones. `NO_INTENTS` is removed, and `missing` holds no intent line when the direction doc at `since` recorded proposals. Test: `test_follow_through_scores_the_last_retrospective_s_seeds` loses its `"intent titles" in missing` assertion and gains the opposite one. `test_follow_through_counts_intents_in_its_share` fails if `n` leaves them out.
8. R8. A retrospective from before this change still reads. When the direction doc at `since` has neither a `## Proposed intents` heading nor any `I` line, `intents` is `None`, and `missing` gets exactly one line saying that retrospective didn't record its intent titles. Nothing is raised. When that doc can't be read at all, only the existing direction-doc line is added. Test: `test_an_older_retrospective_s_intents_are_unmeasured_once` fails on a raise, on two lines, or on `intents` being `{n: 0}`.
9. R9. The report's follow-through line names the intents beside the other kinds: `intents <d> of <n>`, or `intents unread` when `intents` is `None`. The closing "; intent titles aren't recorded." goes. Test: the existing assertion near `tests/test_retro.py:3313` is updated to the new wording and fails on the old.
10. R10. `templates/direction.md` gets two additions:
    - a `## Proposed intents` section, after *Milestones*, whose `<…>` prompt asks for each title as `- I<n>. <title>`, carried until it's opened or struck;
    - the `- I1.` form in its note's fenced example.
    
    Check: `tests/test_defaults.py` (one shape for the shipped docs) passes, and `./check.sh` passes, which includes `sdlc.py drift` being clean once `sdlc.py record` has run from the change's checkout.
11. R11. The retro skill records the titles. A test fails if `skills/retro/SKILL.md` drops any of the following:
    - Step 3: an Intent disposition becomes an `I` line.
    - Step 4: the draft carries every open `I` id from the doc and strikes each one follow-through scored `done` as `Done: <change>`. It numbers each new title from `direction.next_ids.I`, writes the section even when a host's override of the template lacks the heading, and shows the titles with their ids.
    - Step 5: the WAIT adds `, record these <P> intent titles` when there are new ones.
    - Step 7: each title says `run /sdlc:intent I<n> to open it`.
    
    The test is `test_retro_skill_records_intent_titles` in `tests/test_skills.py`. The existing skill invariants in `tests/test_skills.py` (one WAIT, its dialog and preview) still pass.
12. R12. `/sdlc:intent` takes an `I<n>` argument. It reads the title from `status --json`'s `direction.intents` as the draft's starting title, shows `proposed: [I<n>]` in Step 3 and writes it in Step 5. It stops on an id that isn't open there, as it does for an unknown seed id. The skill runs no new command. Checks: `test_intent_skill_writes_proposed` in `tests/test_skills.py` fails if the skill text drops the line or the stop. The R2 test covers `direction.intents` in `status --json`.
13. R13. Two docs are updated so they no longer contradict the code:
    - `docs/REFERENCE.md`'s *Retrospectives* paragraph on `follow_through` describes `intents` and the verdicts, and drops "which nothing records".
    - `docs/RETRO-SCORECARD.md`'s line on follow-through names intents.
    
    Test: `test_reference_describes_every_follow_through_kind` fails if REFERENCE.md's paragraph doesn't name `seeds`, `milestones` and `intents`, or still says nothing records them.

## Design

**Where the titles live.** They go in a new `## Proposed intents` section of the direction doc, one `- I<n>. <title>` line each. They're kept the way goals are: open until opened or dropped, struck for one more retrospective, then allowed to go. `retro-commit` already commits that file, so the commit still holds what it holds today. The `I` kind joins `ITEM_RE`/`ITEM_KINDS`, so `doc_items()`'s problems (used twice, struck with no status, revised to a missing id) and `next_ids` apply with no new parser.

**The link.** The firm link is written on the change: `/sdlc:intent I3` writes `proposed: [I3]`, as a seed writes `idea:`. `_follow_through()` reads it from records it already has: `changes` (closed in the window), `sdlc.change_dirs()` through `load_change()` (open now), and `sdlc.dropped_changes(home, since["sha"], trunk)`. The title is compared only to fill `same_title`, which is a question and never a verdict.

**Scoring.** A new `_intent_follow(home, cfg, since, changes, missing)` sits beside `_milestone_follow()`. It reads the doc at `since` (`git show {sha}:{docs.direction}`) and the doc now (`_direction_text()`), and returns `_followed(rows)` or `None`. `_follow_through()` adds it to `kinds`, so `n` and `share` follow with no other change. `unmeasured` stays the milestones' only (an intent has no unknown state). It is never `None` from missing data where the seeds and milestones aren't. The report's follow-through text loops over `("seeds", "milestones", "intents")`.

**Telling old docs from empty ones.** An old doc has no `## Proposed intents` heading and no `I` line, so it reads as unmeasured (`None`, one line in `missing`). A doc with the heading and no lines recorded that none were proposed: `n` 0, no missing line. `I` lines without the heading (a host that wrote them by hand) are scored.

**`direction_open()` and `_uncited()`** both filter by kind, so intents never land in `goals` or the uncited list. `direction_open()` adds `intents`. That's an additive JSON key, which autopilot (it reads only `goals`/`milestones`) and the intent skill can read.

**Edge cases.**
- A change names an `I` id that wasn't open at `since`: it isn't scored. Only ids open at `since` get rows.
- Two changes name the same id: the first in `changes` order, then open changes, sets `change`.
- An `I` id reused after an earlier one was struck and removed: see Alternatives.

## Contracts touched

- **`retro-commit` holds the direction doc, the register, the product doc and the report, nothing else.** Unchanged. The titles go in the direction doc.
- **Retrospectives are read-only but for their report.** `retro` still writes nothing. Scoring reads git and the change folders.
- **Frontmatter is read as text, never through YAML.** `proposed:` goes through `frontmatter_list()`, and nothing rewrites `intent.md`.
- **`breaking`, `TEMPLATE_READS`.** AGENTS.md says that making the script read a new template heading adds it to `TEMPLATE_READS`. The script does now read `## Proposed intents`, but only to tell an old doc from one with no proposals. A host override without the heading isn't misread: its titles are unmeasured. That's the same reasoning `retro.md`'s optional pillar sections follow, and they aren't listed. **So I propose not adding a `TEMPLATE_READS["direction.md"]` entry.** Adding one would show every host with an overridden direction template a `breaking` setup nudge for an optional section. This is a reading of the policy, not a change to it. If you want the rule followed literally, it's a one-line addition plus `tests/test_setup_lifecycle.py`'s check (left open below).
- **The retro skill's WAIT.** Its literal question gains one optional clause, the same way the re-rank clause was added. It still has one WAIT heading, its dialog and its preview (`test_every_wait_asks_in_a_dialog`, `test_every_wait_names_its_preview`). The new titles' lines join the yes option's preview after the new seeds' headings.
- **Follow-through's JSON shape** is extended, not redefined: `intents` is added. `missing` loses an entry that was always there, which `agents/insight.md` doesn't depend on.
- **Shipped docs' shape and recorded setup.** The template edit keeps `tests/test_defaults.py`'s shape. `sdlc.py record` runs from the change's checkout so `drift` stays clean.
- **Nothing about a project.** Test data uses neutral titles.
- **A doc's claim the change made false** (REVIEW.md). R13 covers REFERENCE.md and the scorecard doc, and AGENTS.md's retrospective paragraph says nothing about intents.

## Alternatives rejected

- **Titles in the report.** The script renders the report from history and the insights draft, so the skill's titles would need a new draft file and a new `retro-commit` input. The direction doc already carries ids from one retrospective to the next.
- **An id from the register's id space (`next-entry`) on each title, linked through `idea:`.** `/sdlc:intent` stops on an id the register has no entry for, and ship and close retire whatever `idea:` names. That puts the register's mechanics on something that was never filed.
- **Filing each proposed intent as a seed.** That's the Seed disposition. An intent title exists because it needs a decision now, and folding the two together loses the difference the retrospective draws.
- **Matching by title.** The intent's constraint rules this out. A retitled draft would silently read as `vanished`, and a coincidental title as `done`. Title matches are shown as `same_title` instead.
- **Ids that can never be reused** (for example, refusing an `I` id any earlier direction doc held). Goals and milestones already accept that a struck, removed id can be numbered again. Scoring considers only ids open at `since` and changes in the window or open now, so a reused id is miscounted only if a stale change naming the old one is still open. That's worth a seed if it ever happens, not new history-walking now.
- **A `TEMPLATE_READS` entry.** See Contracts touched.

## Verification

Commands that run unattended:

- `./check.sh` passes: ruff, format, the whole pytest suite including R1–R13's tests, and `claude plugin validate --strict`.
- `uv run --group dev pytest tests/test_retro.py tests/test_next_up.py tests/test_skills.py tests/test_defaults.py -q -n auto` is green.
- `uv run --quiet --script scripts/sdlc.py drift` reports nothing for this repo.
- `uv run --quiet --script scripts/sdlc.py retro --json` on the main checkout (whose last retrospective's doc has no section) shows `follow_through.intents: null` and one intent line in `missing`. The `## Value` text says `intents unread`.

Checks only you can run:

- Run `/sdlc:retro` once after this lands. Approve a draft with one proposed title and check that the `Retrospective` commit's direction doc holds `- I1. …` under `## Proposed intents`. Then open it with `/sdlc:intent I1` and check that the intent shows `proposed: [I1]`. The next retrospective's follow-through should score it.
- `sdlc.py run-cases` for the retro and intent skills' cases, if you want the paid check on their wording.

