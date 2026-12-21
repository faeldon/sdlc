---
id: 517
slug: retire-factory-spec
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 517 — Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

**Retiring the skill**

R1. `plugins/factory/skills/spec/` is removed. Every test that was about that skill alone is removed or narrowed to the build skill: the factory's entry in `tests/test_skills.py`'s set of skills that write, its `READS_CONFIG` row, its row in the preview map, `test_judging_agents_return_text_the_skill_writes` (build only), `test_the_spec_draft_reaches_spec_md_only_through_write_spec` (parametrized on `sdlc-factory:build` alone), and `test_factory_spec_brings_the_change_up_to_date_before_its_spec_writer` (kept only for the build half it asserts). `test_skills_were_found` compares its set with `BY_ID` exactly and no longer lists `sdlc-factory:spec`, so it fails if the folder comes back. `tests/test_surface.py::test_a_skill_is_measured_by_its_own_runs` checks another factory skill that records in place of the retired one.
R2. `factory.py start` loses the `spec` purpose, which only the retired skill used: `STARTS` holds `build` alone, `spec_question()` and the `purpose == "spec"` branches of `_start_out()` and `cmd_start()` are removed, and the notes block runs for `build` alone. Only a deliberate revert could undo this, so the check is the `checks.md` section `## start has no spec purpose`: `factory.py start --help` shows `--for {build}`. The tests that ran `--for spec` (`tests/test_factory_depth.py::test_start_words_the_spec_question`, `test_no_preview_for_spec_or_a_refusal`'s spec case, `tests/test_factory_seed.py`'s `purpose="spec"` cases, and `tests/test_factory_agent.py`'s `--for spec` Fable refusal) are removed or narrowed to `build`.
R3. No doc, skill, agent or manifest description still names the retired skill as something to run. `tests/test_feature_map.py`'s `RETIRED_NAMES` gains `sdlc-factory:spec(?![\w-])`, so `sdlc-factory:spec-writer` stays legal, and `test_no_file_names_a_retired_name`'s fixture gains a line holding the name. That test fails while `docs/FEATURES.md`, `docs/PROCESS.md`, the factory README, the build skill (its description and its line on a no to a spec draft), or `agents/spec-writer.md`'s description still names it.
R4. `AGENTS.md` stops naming the factory's spec skill: its list of skills that write no longer holds the factory's `spec`, and *Writes before a WAIT* says `fresh` runs "by its build skill". The check is the `checks.md` section `## AGENTS.md names no factory spec skill`.
R5. What history holds keeps reading. `scripts/metrics.py` keeps `sdlc-factory:spec` in `BY_HAND_OPENERS`, `SKILL_STAGE`, `GATES` and `SPEC_SKILLS`, with a comment saying the name is read from past transcripts and kept for good. The `tests/test_metrics.py` tests whose transcripts name it (the `cmd(2, "sdlc-factory:spec")` and `step("mark-spec", "design", "sdlc-factory:spec")` fixtures) pass unchanged.
R6. The board's next step for a factory spec draft names `/sdlc-factory:build <id>`, never the retired skill, both while the draft runs and while it waits on the person. The four expected strings in `tests/test_board.py` (the spec-running and spec-waits cards, and the two parametrized `next` cases) are updated and fail on the old text.

**Changing or dropping a requirement**

R7. Two new answer forms, read only on a ticked blocking line decided by the person and never superseded: `change R<n> to: <words>`, with words required, and `drop R<n>`, where anything after the id is the person's reason and stays in the ledger. Both are matched case-insensitively, and only on the answer's text before any ` @ <version>` (`answer_version()`). `rewrite_answers(ledger, by="person")` returns each such line with its requirement, its kind (`change` or `drop`) and its words. `tests/test_factory_loop.py::test_only_the_persons_answer_rewrites_the_spec` is parametrized over the person's change and the person's drop, autopilot's answer, a default, an open line, a superseded line, `change R3 to:` with no words, `dropping R3`, `drop R3: no longer needed`, an upper-case answer, and one with ` @ v2`. Each is found or not found as stated.
R8. When nothing is pending, `verdicts` names a new step, `rewrite`, after `move` and `amend` and before `upgrade`. It comes with `rewriting`: `{"decision", "requirement", "kind", "words"}` for the first answer the spec doesn't yet show. Like `moving` and `amending`, it is read only at Tier 2 with no `decision.md`. `rewrite` is in `STEPS`, `run_records.PAUSES` and `OWED_WRITERS`, and has a row in the factory README's table of loop states. Checks: `test_a_decided_rewrite_names_the_rewrite_step`, the README-table test in `tests/test_factory_park.py`, and a `rewrite` row added to `tests/test_factory_sweep.py`'s `WRITERS` and `OWED_BY`.
R9. `factory.py rewrite <NNN>` on a `change` makes one fixed edit to `spec.md`. The requirement's block (its item, plus the lines straight after it up to a blank line, a heading, or a line that starts another requirement id) becomes one line: its prefix as written (list marker, bold and number kept), the person's words, then any `(added by D<m>)` mark the item ended with, then `(changed by D<n>)`. Every other byte of the file is unchanged, frontmatter included. `test_rewrite_changes_one_requirement_and_nothing_else` compares the whole file to the expected text for `R2.` bare, for `1. **R2.**` over two lines, and for `- R2.` with an indented sub-bullet.
R10. On a `drop`, `factory.py rewrite <NNN>` turns the same block into `<prefix> ~~<the block's text, joined by single spaces>~~ (dropped by D<n>)`. The prefix stays outside the strikethrough, so the number is still read by `REQ_ITEM_RE` and `REQ_ID_RE`, and any `(added by D<m>)` mark goes after the struck text. `test_rewrite_drops_one_requirement_and_keeps_its_number` compares the whole file. It also checks that `requirement_items()` reports the item as `dropped`.
R11. A rerun writes nothing. An answer counts as made once its requirement's last mark names that decision or a later one, and a `drop` of a requirement already dropped counts as made. When D2 and then D4 both change R3, R3 ends with D4's words, and further reruns change nothing. `test_rewrite_rerun_writes_nothing` checks that the second run leaves `spec.md`'s bytes unchanged and that `verdicts` no longer names `rewrite`, for one answer and for two.
R12. `rewrite` refuses and writes nothing in these cases: `verdicts` doesn't name `rewrite`, the change is Tier 1, or the only answer is autopilot's (the refusal names its id and says changing a requirement is the person's). An answer whose requirement the spec doesn't hold, holds twice, or shows as moved to Verification is a `verdicts` problem ending "edit spec.md by hand, then rerun", so the run stops instead of guessing. Checks: `test_rewrite_refuses_and_writes_nothing`, and `test_a_rewrite_the_spec_cannot_place_stops` parametrized over the three cases.
R13. The edit doesn't break any kind of item already in a spec:
- `amend` after a drop numbers past the dropped id (`test_amend_after_a_drop_numbers_past_it`).
- `_amends()` treats an added requirement as present when `(added by D<n>)` appears anywhere in an item's text, not only at its end, so changing an added requirement never adds it again (`test_changing_an_added_requirement_never_adds_it_again`).
- `move` of a changed requirement moves its new words (`test_move_takes_a_changed_requirements_words`).
- An `- UNTESTABLE:` line for a dropped requirement stops nothing, as one for a moved requirement already doesn't (`test_an_untestable_line_for_a_dropped_requirement_stops_nothing`, portable).
R14. `agent --task decided` refuses while `verdicts` names `rewrite`, as it already does for `move`, so the builder resumes only on the edited spec. The builder session resumed after `rewrite` leaves no `runs/edited.md`. Checks: `test_decided_waits_for_the_rewrite` and `test_rewrite_never_trips_the_builder_s_next_session`.
R15. Autopilot never takes it. `autopilot_answer()` leaves to the person any blocking line whose first option starts `change R<n> to:` or `drop R<n>`, with a new `AUTOPILOT_REWRITES` reason ("changing or dropping a requirement is the person's"), and `build_step()` holds on `rewrite` with that reason. `tests/test_autopilot.py::test_autopilot_never_rewrites_a_requirement`, modelled on `test_autopilot_never_moves_a_requirement`, checks that both paths hold with `AUTOPILOT_REWRITES` and that `spec.md` is unchanged.
R16. When a direction contradicts a numbered requirement, the builder's offer changes in both places it is written: `agents/builder.md`, *The person's direction*, and the `direction` part of `prompts/common.md`. The first option becomes `change R<n> to: <the requirement, reworded to the direction and checkable>`, or `drop R<n>` when the direction removes it. The second is `keep R<n>`. `follow R<k> over R<n>` is no longer offered. `tests/test_factory_docs.py::test_the_direction_part_says_a_departure_is_a_blocking_decision` and `test_the_direction_part_offers_a_requirement_for_added_scope` are changed to check for the new options and to fail if `follow R<k> over R<n>` is still there.
R17. The build skill carries the answer and the step:
- `answers.md` gains **An answer that changes or drops a requirement**. It writes the answer starting with exactly `change R<n> to:` or `drop R<n>` and runs no `decided` yet. It clarifies only the words after `change R<n> to:`, and never a `drop R<n>`.
- Its steps gain **`rewrite`**, running `factory.py rewrite <NNN> && factory.py agent <NNN> --task decided --decision <D>`.
- `SKILL.md`'s line on which answers to look up names both forms and the `rewrite` step.
- `allowed-tools` gains `factory.py rewrite *`.

  Checks: `tests/test_factory_docs.py::test_the_build_skill_names_the_rewrite_step`, modelled on the `amend` one, plus `tests/test_skills.py`'s existing checks that every command has a rule and every rule is used.
R18. `rewrite` is on both maps: an entry in `docs/FEATURES.md` and a call in `docs/PROCESS.md`'s `/sdlc-factory:build` node. `test_tell_and_amend_are_on_both_maps` checks `rewrite` with `tell` and `amend`.
R19. The factory README's *A direction that adds scope becomes a requirement* stops saying a changed requirement "stays a blocking decision, then a restart or a new spec by hand", and says what `rewrite` does instead. `AGENTS.md` names the spec's fixed edits as `move`, `amend` and `rewrite`, and says autopilot never moves, changes or drops a requirement. The check is the `checks.md` section `## the docs name the rewrite`, which greps each file with its lines joined.

## Design

**Retiring the skill.** The folder goes, and so does every line that was about it alone:

- In `factory.py`: `STARTS["spec"]`, `spec_question()` and the `purpose == "spec"` branches.
- The skill's rows in the tests.
- Its entry in `docs/FEATURES.md`, and the `fspec` and `wfspec` nodes and edges in `docs/PROCESS.md` (`plan -->|Tier 2, factory|` now leads to the build).
- The README sentences at its lines 109, 292–293 and 326.
- The build skill's description ("not for drafting a spec alone (/sdlc:spec)") and its line on a no to a spec draft (`/sdlc-factory:build` or `/sdlc:spec`).
- `agents/spec-writer.md`'s description ("run by /sdlc-factory:build's supervisor, on a change or a seed").

What stays, because the build still uses it: `agent --task spec`, `write-spec`, `stage`, `hold --approves spec`, the `spec` step in `verdicts` (an upgraded run's spec), `run_records.PURPOSES`' `spec` and the spec-writer agent.

`scripts/metrics.py` reads past session transcripts, so its four tables keep the name, as a path kept for good. `scripts/board.py`'s two strings are advice for what to run now, so they change. `/sdlc:spec` and `sdlc.py lookup` are untouched.

There is no `.sdlc/deprecations.toml` entry. The file's header and `deprecations()` define an entry as a shim: code kept working for something older, with a `remove_in` that `/sdlc:release` refuses to carry past. Retiring the skill keeps no code working, so an entry would only make `status` list a removal already done until someone deleted it. The pointer for a host who reaches for the old skill is the release note: ship settles this change's `impact:`, and removing a skill is `major` by REFERENCE.md's table ("something renamed, removed or moved").

**The new edit.** It works like `move` and `amend`, in the same places:

- `factory.py`: `CHANGE_ANSWER_RE = ^change (R\d+) to:\s*(\S.*?)\s*$` and `DROP_ANSWER_RE = ^drop (R\d+)\b`, both case-insensitive, next to `MOVE_ANSWER_RE`. `rewrite_answers()` sits next to `amend_answers()`. `changed_by()` and `dropped_by()` sit next to `added_by()`. `rewrite_spec(text, requirement, kind, words, decision)` sits next to `amend_spec()` and `move_spec()`, and returns the new text or None. `cmd_rewrite()` and `cli_rewrite()` are modelled on `cmd_amend()`.
- `requirement_items()` gains `dropped`: the text ends with `(dropped by D<n>)`.
- `run_state.py`: `_rewrites(folder, ledger)` sits next to `_moves()` and `_amends()` and returns the first answer not yet applied plus a problem for each one the spec can't place. `loop_state()` reads it in the same `tier == 2 and not decision` block, and names `rewrite` after `amending`. `_amends()`' check becomes a search for the mark anywhere in the item. `early_stop()` skips dropped ids alongside moved ones.

The block an edit replaces is the item as `requirement_items()` reads it, plus the lines straight after it that are not blank, not a heading, and not matched by `REQ_ID_RE`: the same block `amend_spec()` keeps whole for the last item. An item's marks are read from the end of its text: an optional `(added by D<m>)`, then an optional `(changed by D<k>)` or `(dropped by D<k>)`. An answer counts as made when its D number is at or below the `<k>` already there. D ids are handed out in ledger order, so a later answer wins and a rerun of an earlier one is a no-op. Changing a dropped requirement replaces it with the new words. Dropping a dropped requirement does nothing. A moved requirement's words live in Verification, so a change or drop on one is a problem for the person, never a guess. `spec.md` is written with `encoding="utf-8", newline="\n"`.

**Who runs it.** Only the build skill runs `rewrite`, between agent sessions, on a step `verdicts` names. The edit happens outside any agent session, so `edit_problems()` never sees it as an agent's edit, which is the same reason `move` doesn't trip it (276). `autopilot_answer()` refuses the two forms the way it refuses `move`, so an autopilot-decided line of this kind can't exist. `cmd_rewrite()` still refuses one by name, as `cmd_move()` does. `build_step()`'s tuple of held steps gains `rewrite`.

**What the next round reads.** Reviewers and the approver read `spec.md` as it stands (README, *A direction that adds scope*), so the next review checks the changed words and skips the struck ones. No prompt has to change.

## Contracts touched

- **No agent edits an approved spec; `move` and `amend` are its only edits, each a fixed one on the person's answer** (AGENTS.md, *The factory*). The design stays inside the rule: `rewrite` is a third fixed edit, made by the script, with no model involved, and only on the person's blocking answer. The policy text does change, though: the list of permitted edits grows from two to three, and AGENTS.md says so in this change (R19). That decision is the intent's, made explicit here, not a side effect.
- **Autopilot never moves a requirement** (AGENTS.md, *Autopilot*). The rule is extended to changing or dropping one (R15, R19). `--by autopilot` is not added to `rewrite`.
- **A skill's WAIT step** (SDLC.md: always Tier 2). Removing `/sdlc-factory:spec` removes one WAIT a host could use. The build skill's WAIT already covers the factory's spec draft, and `/sdlc:spec` covers a spec without a build. AGENTS.md's list of skills that write, and `tests/test_skills.py`'s copy of it, both drop the factory's `spec` (R1, R4).
- **A change to what something a host already has means** (SDLC.md: always Tier 2). Hosts with the factory installed stop being offered `/sdlc-factory:spec`. Nothing a host wrote changes meaning: past transcripts and records that name it still parse (R5).
- **Shims and paths kept for good** (`.sdlc/deprecations.toml`'s header, AGENTS.md *Releasing*). The metrics tables are a path kept for good, so they get no entry. The skill's removal keeps no shim, so it gets none either.
- **Only the named steps push; no agent commits.** `rewrite` commits nothing and writes nothing but `spec.md`.
- **Frontmatter is never round-tripped.** The edit splices lines inside `## Requirements` only, and R9's byte-for-byte test covers the frontmatter.
- **The scripts run on Windows.** Writes use `newline="\n"`, and the untestable test is `portable`.
- **Modules loaded by path.** `run_state.py` and `autopilot.py` reach the new names through `factory.<name>`. Nothing is imported.
- **REVIEW.md, *A new rule blind to a kind already there*.** The new reader is tested against every shape an item can already have: bare, numbered and bold, multi-line, with sub-bullets, added, moved, changed and dropped (R9–R13).
- **REVIEW.md, *A doc's claim the change made false*.** The README's "It only adds" sentence, AGENTS.md's "`move` and `amend` are its only edits", and the build skill's and spec-writer's mentions of the skill are each covered by R3, R4 or R19.
- **`[review] sensitive`.** `plugins/factory/scripts/autopilot.py` is on the list, so this change gets the deep review.

## Alternatives rejected

- **A `.sdlc/deprecations.toml` entry for the skill.** The file holds only shims, and there is no code left to remove later. An entry would make `status` report a removal already made until someone deleted it. The release note, settled by ship's `impact:`, is the pointer.
- **A stub `sdlc-factory:spec` skill that only points to the build.** That is a shim with its own upkeep: a skill folder, `allowed-tools`, and a row in every skills test. It would also keep the name in every session's skill list, which is what the retirement is meant to end.
- **Leaving `start --for spec` in place.** It would be a purpose with no caller, kept in step by tests that pin nothing anyone runs.
- **Keeping `follow R<k> over R<n>` beside the new options.** An answer of that kind lives only in `decisions.md`, so the spec and the ledger would disagree again, which is the problem the intent names.
- **Letting the builder or the spec-writer edit `spec.md` on the answer.** That breaks *no agent edits an approved spec*, and `edit_problems()` would stop the run.
- **Rerunning the spec-writer for a whole new draft behind a second approval.** It is heavier than the answer calls for (a paid session plus a full re-read for one requirement), and it is what a restart already offers.
- **Two commands, `change` and `drop`.** `drop` would read as `sdlc.py drop`, which drops a whole change. One command, `rewrite`, sits beside `amend` and `move` and covers both answers.
- **Dropping a requirement by replacing its text with the mark alone, as `move` does.** `move` keeps the words in Verification, but a drop has nowhere else to keep them, and the reviewers should see what no longer binds.
- **Striking the whole line, id included (`~~R3. …~~`).** `REQ_ITEM_RE` and `REQ_ID_RE` would stop seeing R3, so `amend` could give the number out again and break "keeps its number".
- **The subtraction: one generic "edit a requirement" replacing `move` and `amend`.** It would change what answers already in a ledger mean (`move R<n> to Verification` writes to Verification, `add a requirement:` numbers a new item) and touch tested behaviour no host has asked to change. The new edit adds the one missing kind instead.

## Verification

- `./check.sh` passes: ruff check, ruff format --check, pytest across the cores, and `claude plugin validate --strict`. The new and changed tests named in R1–R19 are among those collected, and none is skipped.
- `uv run --group dev pytest -q tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_skills.py tests/test_board.py tests/test_metrics.py -n auto` passes.
- `sdlc.py accept` on this change passes the `checks.md` sections `## start has no spec purpose`, `## AGENTS.md names no factory spec skill` and `## the docs name the rewrite`.
- `uv run --quiet --script plugins/factory/scripts/factory.py start --help` shows `--for {build}`.
- For the person, optionally: in a host with the factory, a session's skill list no longer offers `/sdlc-factory:spec` once it reads this version. On a factory build whose builder raises a contradiction, the answer `change R<n> to: …` leaves `spec.md` showing the new words marked `(changed by D<n>)`, and the next review round reads them.
- For the person at ship: settle `impact: major`, since a skill is removed.

## Boundaries

- **Always:** the edit is the script's fixed edit, run only on the person's ticked blocking answer, between agent sessions. It keeps the requirement's number, writes only `spec.md`, and commits nothing.
- **Ask first:** anything that would change what an existing answer form (`move …`, `add a requirement:`, `upgrade to Tier 2`) does, and removing `/sdlc:spec` or `sdlc.py lookup`, which the intent keeps.
- **Never:** an agent's `Edit` of `spec.md`, autopilot taking a change or drop, a migration of past records or transcripts that name the retired skill, or a deprecation entry for a skill that keeps no shim.

