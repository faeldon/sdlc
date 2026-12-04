---
id: 271
slug: light-last-round-doc-rework
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 271 — A light run's last round can rework a doc-only kept change · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts checked in the code, which these requirements rest on:
- `loop_state()` (`plugins/factory/scripts/run_state.py`) sets `exhausted` once the last complete round has CHANGES with something kept and `last["round"] - first + 1 >= run["rounds"]`. It names `rework` only while that count is below `run["rounds"]`.
- `depth()` (`factory.py`) makes a run full once any reviewed round's place passes `[light] rounds` (`beyond`). So an extra light round would deepen the run unless it is excused.
- A doc is a path the docs reviewer reads: `reviewed_docs(root, base)`, built from the base branch's `[docs] context` and `[docs] reviewed`.
- A kept change's path is `_change_path(change)`.
- What a round's build changed is `reworked(folder, n)`, read from the build snapshots.
- The defaults are `[light] rounds = 2` and `rounds = 3`.

In this spec, "the docs round" means the one extra round a light run may take.

1. R1. A light run is offered the docs round when all of these hold:
   - its last complete, arbitrated round is its last light round (place `== [light] rounds`, counted from `first`);
   - that round keeps at least one change, and every kept change's path is in `reviewed_docs()`;
   - the round is neither stuck nor untestable (`early_stop()`);
   - the base branch's `[light] rounds` is below its `rounds`.

   When all hold, `verdicts` names `rework` for that round instead of `approve`, with `exhausted: false`. `test_a_light_run_whose_last_round_keeps_only_a_doc_edit_gets_one_more_round` (`tests/test_factory_depth.py`) fails if `next` is `approve`. The test keeps one change on `README.md` in round 2, with `README.md` in the base branch's `[docs] context`.
2. R2. A light run whose last round keeps any change on a path outside `reviewed_docs()` still exhausts. This includes code, tests, and the change's own folder, and it holds even if the other kept changes are docs. `test_a_light_run_whose_last_round_keeps_a_code_edit_exhausts` fails if `next` is anything but `approve` with `exhausted: true`. A second case keeps one doc change and one code change.
3. R3. A full-depth run never gets the docs round. A kept doc-only change in its last round exhausts as today. `test_a_full_run_s_last_round_never_gets_a_docs_round` fails otherwise. The test sets a sensitive path the diff touches.
4. R4. With `[light] rounds` equal to `rounds`, a light run's last round exhausts as today, even when it keeps only doc changes. `test_no_docs_round_when_light_rounds_equal_full_rounds` fails otherwise.
5. R5. A run gets the docs round at most once. A restart or an upgrade starts a new run, which can get it again. If the docs round itself keeps a change, `verdicts` names `approve` with `exhausted: true`. `test_the_docs_round_s_own_kept_change_exhausts` fails if a second extra round is named.
6. R6. The docs round's build is reviewed by the docs reviewer alone. Its round is `complete` once `docs` has replied.
   - Before the review, `verdicts` names `review` with `missing == ["docs"]`.
   - The run's `depth` stays `light`, because `depth()` doesn't count the docs round as beyond `[light]`.

   This holds only when the round's delta (`reworked()`) is non-empty and lies wholly inside `reviewed_docs()`. `test_the_docs_round_is_reviewed_by_the_docs_reviewer_alone` fails if another reviewer is expected or the depth turns full.
7. R7. A docs round whose delta touches a path outside `reviewed_docs()` falls back to the existing rule. So does one with no snapshot to read the delta from. In either case the round counts as beyond `[light]`, the run turns full, and the full depth's reviewers review it. `test_a_docs_round_that_strays_from_the_docs_turns_the_run_full` fails if the run stays light or only `docs` is expected.
8. R8. The gate runs on the docs round's build before its review, as on every round. `test_the_docs_round_is_gated` fails if `verdicts` names `review` before a green gate on that build.
9. R9. The builder's prompt for the docs-round rework does three things:
   - It says this is the docs-only round.
   - It names the kept changes' paths as the only paths it may edit.
   - It hands no cheap nits (`handed` is `[]`).

   The text is a new `docs` part of `prompts/rework.md`, declared in `PROMPT_PARTS`. `test_the_docs_round_rework_prompt_names_only_doc_paths` fails if the part is missing or nits are handed.
10. R10. `verdicts`' `limit`, and so `runs/step.md`'s `LIMIT:`, counts the docs round once it is offered or taken. So the board reads `round 3 of 3`, not `3 of 2`. `test_the_docs_round_raises_the_limit_by_one` fails otherwise.
11. R11. The build's question and its preview name the docs round, but only where it can happen: a sensitive list is set, and `[light] rounds < rounds`.
    - The question's light parenthesis reads `(or <light reviewers> in up to <n> rounds, plus one docs-only round when the last keeps only doc changes, when the diff touches no sensitive path)`.
    - The preview's `Rounds:` line adds `, plus one docs-only round` after the light list.
    - The build skill's template in `plugins/factory/skills/build/SKILL.md` carries the same words.

    These test assertions are updated: `test_the_build_question_names_the_base_branch_s_gate_and_light_depth` (`tests/test_factory_depth.py`) and `test_the_build_verifies_before_rework_and_states_its_depths` (`tests/test_skills.py`). A new case, `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full`, pins the omission.
12. R12. `max_runs()` is unchanged. A light run that takes the docs round never runs more agents than `max_runs()`. `test_a_light_run_with_its_docs_round_stays_within_max_runs` fails otherwise. At the defaults, it counts the agents of 2 light rounds plus the docs round against `max_runs()`.
13. R13. The factory README's *Depth follows risk* bullet says when a light run gets its docs round and when it exhausts. `test_readme_names_the_docs_round` (`tests/test_factory_depth.py`) fails if the README doesn't name it.

## Design

**One reading, from files alone.** A new `docs_round()` in `factory.py` returns round `n`'s reading as the docs round, or None. It lives in `factory.py` because `_rounds_at_depth()` and `depth()` both call it, and only `factory.py` code calls them (the `tests/test_modules.py` line). It is modelled on `answer_round()`: a dict holding `round`, `reviewers`, `delta` and `why`. It holds only when:
- the run so far is light (no sensitive hit; no earlier round beyond `[light]` other than this one);
- `cfg["light"]["rounds"] < cfg["rounds"]`;
- round `n - 1` is this run's last light round: `n - 1 - first + 1 == light rounds`, complete, arbitrated, with a non-empty `kept`;
- every kept change's `_change_path()` is in `reviewed_docs(root, base)`;
- round `n - 1` is neither stuck nor untestable;
- once round `n` is built, `reworked(folder, n)` is non-empty and a subset of `reviewed_docs()`.

The whole judgement is paths, snapshots and the arbiter's file. No agent's word decides it, and no new record is written. That keeps `verdicts` deciding from the rounds alone, as the intent's constraint asks.

**`_rounds_at_depth()`** works out the reviewed docs and `first` before it calls `depth()`, then asks `docs_round()` about the round after the last light one. It passes that round number to `depth()`, which leaves it out of `beyond`. A docs round whose delta strays gets no reading, so `beyond` fires and the run turns full (R7). That is the existing "a run never lightens" rule, which only adds review. The reading goes into `run["docs_round"]`. When judging `complete` for that round, the expected reviewers are `["docs"]`, the same way `run["answered"]` narrows an answer's round.

**`loop_state()`.** At the last light round:
- When the docs round would be due (every check of `docs_round()` but the delta, since round `n` isn't built yet), `exhausted` stays False and the `rework` branch is taken. The branch condition becomes "rounds left, or the docs round due".
- `out["docs_round"] = True` tells `agent`'s rework task to use the new `docs` prompt part (R9). `out["handed"]` is `[]` for it.
- `out["limit"]` becomes `first + run["rounds"]` once the docs round is due or under way (R10).
- At the docs round itself, the existing `>= run["rounds"]` count already holds, so a kept change there exhausts (R5).
- The `review` branch's `expected` reads `run["docs_round"]` before `run["answered"]`.

**The rest is unchanged.** The gate (R8), the arbiter, the approver, mends, parks and the landing all run as they do now. The landing judges its own round by `depth()`, which still reads `light` for the run.

**The question and preview.** `build_question()` and `build_preview()` read `start["light"]["rounds"]` and `start["rounds"]` (already in `start`'s output), and add the clause only when the first is below the second (R11). `start` needs no new field.

**`max_runs` (R12).** It is the full depth's bound: `2 + rounds × (reviewers + ui + 1 + 2 + GATE_FIXES)`. A light run has light-rounds + 1 ≤ `rounds` rounds when R1's last check holds. The docs round runs at most 5 agents (docs reviewer, arbiter, builder resume, 2 gate fixes), and that is ≤ any full round's count. So the bound holds with no change to the formula.

## Contracts touched

- **`verdicts` decides from the rounds alone** (AGENTS.md, *The factory*; `run_state.py`'s docstring). The design reads only round files, snapshots, the base branch's config and the checkout's file list (`reviewed_docs()`, already read every reading). It adds no state file. No agent's judgement says what is a doc.
- **A run never lightens; the depth is the script's** (`depth()`, README *Depth follows risk*). The docs round is light only while its delta stays inside the docs. A stray delta turns the run full through the existing rule. Nothing lets a change lighten its own review: `reviewed_docs()` and `[review] sensitive` are read from the base branch.
- **The build's WAIT approves the rounds** (AGENTS.md *Invariants*, the WAIT and preview rules). The question and preview change together from the same `start` output, so they can't disagree. The skill still asks `start`'s `question` literally. `test_every_wait_names_its_preview` is untouched.
- **The `run_state.py` / `factory.py` line** (`tests/test_modules.py`). `docs_round()` goes in `factory.py` because `_rounds_at_depth()` and `depth()` call it. `loop_state()` only reads its result.
- **Prompt files** (`PROMPT_PARTS`, `_prompt_file()`). The new `docs` part of `rework.md` is declared with the placeholders it fills, or `_prompt_file()` refuses the file.
- **The factory README's step table** (`STEPS`). There is no new step: the docs round uses `rework`, `gate`, `review`, `arbitrate` and `approve` as they are.

No invariant needs to change.

## Alternatives rejected

- **Let the arbiter or approver judge a kept change as "only wording".** That is an agent's judgement, which the intent rules out. A path is the only signal the script can trust.
- **Let the approver carry a doc-only kept change to the landing.** The approver would be passing a known-unaddressed finding. The person would still get an escalation-shaped record, and the word would stay wrong.
- **Raise `[light] rounds` to 3 by default.** Every light run would pay for a third full light review over a case that only needs the docs reviewer. The factory README's evidence table keeps `[light] rounds` at 2 for cost reasons.
- **Grow `max_runs` by one docs round instead of requiring `[light] rounds < rounds`.** This would change the number every build question shows, for every run, to cover a config (light rounds equal to full rounds) where the light depth already gets as many rounds as the full one. Rejected unless the person wants the docs round there too (see the questions below).
- **Stop the run when the docs round's delta strays outside the docs.** A rerun can't clear that stop; the person would have to revert by hand. Turning the run full reuses a rule that only adds review, within a cost the person already approved.
- **Review the docs round with the reviewer who raised the change.** The intent asks for a docs-only review, and the docs reviewer is the one whose brief is a doc's truth. A code reviewer's word about a README is checked as well by the docs reviewer.

## Verification

- `uv run --group dev pytest -q tests/test_factory_depth.py tests/test_factory_loop.py tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py -n auto`: all pass, including R1–R13's new tests by name.
- `./check.sh`: ruff, format check, the full pytest and `claude plugin validate --strict` all green. No `drift` is reported, since `defaults/` and `guide/` are untouched.
- `uv run --quiet --script plugins/factory/scripts/factory.py start <NNN>` on a scratch change in a repo with `[review] sensitive` set. The printed `question` carries `, plus one docs-only round when the last keeps only doc changes,` inside the light parenthesis. With `[light] rounds = 3` and `rounds = 3`, it doesn't.
- The person's check: the next light factory run whose last round keeps only a doc edit should show `rework`, then `gate`, then `review` with `missing: ["docs"]`, then `approve` with `exhausted: false`. It should not escalate. This needs a real (paid) run, so no requirement rests on it.

