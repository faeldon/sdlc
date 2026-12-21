---
id: 513
slug: autopilot-takes-scoped-seeds
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 513 — Autopilot takes unranked seeds the person scoped in, under a ranking they approve · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Unless a requirement says otherwise, its tests are in `tests/test_autopilot.py` and drive `autopilot.py` through the fixtures that file already has (`ITEMS`, `_change`, `_on_main`, `fake_sdlc`, `run_step`'s stand-ins). No test makes a paid call.

1. **A named unranked seed is a candidate at the preview.** With no run state (`state` None), `candidates()` keeps a seed in `next_up`'s `decide` group when `bounds["seeds"]` names it. It never keeps an unnamed `decide` seed. With no `--seeds`, it keeps only the `ready` group, as today. `test_candidates_are_the_ready_group_within_bounds` changes on purpose: its `named` case expects `["2026-11-21-2", "2026-11-21-3"]` now, not `"never decide"`. A new `test_an_unnamed_unranked_seed_stays_out` fails if a `decide` seed enters with no `--seeds`, or with a `--seeds` that doesn't name it.
2. **Inside a run, an unranked seed needs the approved ranking.** When `state` is given, a `decide` seed is a candidate only when `state["ranking"]` names it. A state with no `ranking` key (a run begun before this change, or one whose candidates were all `ready` at `--begin`) keeps today's `ready`-only pool. `test_a_run_takes_an_unranked_seed_only_from_its_ranking` covers three states: no key, a ranking naming the seed, and a ranking leaving it out.
3. **The approved order is the candidates' order.** Under a ranking (the run's, or a valid one the preview read), `candidates()` returns the ranked seeds in the ranking's order, then any other `ready` candidate in `next_up`'s order. `test_a_ranking_orders_the_candidates` fails if a ranked seed comes out of its place, or if an unranked `ready` seed comes before a ranked one.
4. **A theme goal keeps a named seed of its theme.** `goal_scope()` for `theme:<name>` lists the theme's seeds of either group, so a named `decide` seed of the theme isn't narrowed out. `candidates()` still lets in only the named ones. `test_a_theme_goal_keeps_a_named_unranked_seed` fails if the scope drops it, or if an unnamed `decide` seed of the theme becomes a candidate.
5. **The ranking is read from one file.** `RANKING_FILE` in `autopilot.py` is `.sdlc/reports/autopilot-ranking.md`, in the main checkout. `read_ranking()` reads it into lines `{"seed", "place", "priority", "by", "why"}` and lists any problems:
   - Each ranking line has the shape `<n>. <seed> — <high|normal|low> — <named|judged> — <why>`.
   - It accepts several shapes: an em dash or ` -- ` between parts, a seed in backticks, `<n>)` for `<n>.`, any case for the priority and the source, and extra spaces.
   - It skips fenced blocks, headings and prose.
   - A file that is missing, or holds no ranking line, reads as no ranking.

   `test_the_ranking_reads_in_several_shapes` checks every shape above against the same lines.
6. **Each problem with a ranking says how to fix it.** `read_ranking()` checks the file against the candidates and names each problem in one line saying how to fix it. The problems are:
   - a seed on a line with no number
   - numbers that don't run 1 to n, each once
   - a priority other than high, normal or low
   - a source other than named or judged
   - an empty why
   - a seed placed twice
   - a seed that isn't a candidate
   - a candidate the ranking leaves out

   `test_each_ranking_problem_says_how_to_fix_it` is parametrized over each problem.
7. **The preview shows the ranking and still writes nothing.** `preview()` returns `ranking`: `{"path", "needed", "hash", "lines", "problems"}`.
   - `needed` is true when a candidate is from the `decide` group.
   - `hash` is the sha256 of the file's bytes, or null with no ranking.
   - With a ranking, `shown` holds a block right after the goal and its alternatives, so the 40-line cut keeps it:
     - a first line, `Ranking (proposed by the supervisor, yours to change before the yes; the run's own, never written to the register):`
     - one line per seed, `<n>. <seed> <priority>, <named by you|judged in scope by the supervisor>: <why>`
   - That block replaces the `First candidates toward the goal` list.

   `test_the_preview_shows_the_ranking` checks each line's place, priority, source and why. `test_autopilot_preview_writes_nothing` gains a case with a ranking file present, and still asserts that the tree is unchanged.
8. **No question without a valid ranking when one is needed.** When `ranking.needed` is true and there is no ranking, or a ranking has problems, `question` is null. `warnings` then names the file to write, or the problems. `test_the_preview_asks_nothing_without_a_needed_ranking` fails if a question comes back in either case.
9. **The question offers a change of the ranking.** With a ranking, `preview_question()` adds `, in the order of the ranking shown (the run's own, never written to the register)` after `within these bounds`, and ends `(yes / change the ranking / no)`. Without a ranking it is today's question, word for word. `test_the_question_offers_a_change_of_ranking` checks both, and `test_the_skill_quotes_the_preview_question` still passes unchanged.
10. **`--begin` fixes the ranking that was shown, or refuses.** `autopilot --begin` takes `--ranking <hash>`, a hex digest and never free text. It re-reads the file and checks it against the candidates as they are now. It refuses, writing nothing, in each of these cases:
    - a `decide` candidate and no `--ranking`
    - `--ranking` with no file
    - a file whose hash differs (`the ranking changed since the preview showed it: run --preview again and ask again`)
    - a ranking with problems against the candidates now

    Each case is a new row in `test_autopilot_begin_refusals`.
11. **On success, `--begin` takes the file into the run's state.** `--begin` writes the ranking's lines into the state as `ranking` and prints them, then removes `RANKING_FILE`, so no later preview reads a stale one. With no ranking it writes no `ranking` key. `test_begin_fixes_the_ranking_and_removes_its_file` fails if the state's lines differ from the file's, or if the file is left behind.
12. **The planner is given the approved order.** Under a ranking, `wave_brief()` titles the candidates `## Candidates, in the order the person approved`. Each line carries its priority, its source and its why, and one line says: open them in this order, and hold one back only with a WAITS or LEAVE line saying why. With no ranking, the brief is today's. `test_the_wave_brief_gives_the_approved_order` checks both.
13. **The planner can't reorder silently.** Under a ranking, `read_plan()` refuses WAVE lines whose seeds don't follow the candidates' order. The refusal says `WAVE <b> comes before <a>, out of the approved order: keep the order, or hold <a> back with a WAITS line saying why`, and the planner's one mend applies as for any refusal. With no ranking, the order is free, as today. `test_the_planner_keeps_the_approved_order` covers an in-order plan, an out-of-order one, and one that holds a seed back with WAITS.
14. **The register is never written.** A run under a ranking (`--begin`, one `plan_wave()` and `open_wave()` with stand-in replies, then `end_run()`) leaves `.sdlc/work/inbox.md` byte for byte as it was. No `Priority:` line is added, changed or removed. `test_a_ranked_run_leaves_the_register_as_it_was` fails on any difference.
15. **The summary lists the ranking it ran under.** `summary()` returns `ranking`, the state's lines or an empty list. `summary.md` gets a `## Ranking` section after `## Goal`: each line as the preview showed it, or `- none: the candidates kept the register's order`. `test_the_summary_lists_the_ranking` checks both forms and that the section is defused like the rest.
16. **The skill drafts the ranking the script reads.** `plugins/factory/skills/autopilot/SKILL.md` says:
    - Step 1: when `--preview`'s `ranking.needed` is true, or the person named seeds, the session drafts the ranking from its reading of the person's instruction. It covers every candidate, gives each a priority and whether the person named it or the session judged it in scope, and adds one line on why. The session writes it with `Write` to the path `ranking.path` names, then runs `--preview` again.
    - Step 2: `change the ranking` is a dialog answer that approves nothing. The session asks what to change, rewrites the file, runs `--preview` again and asks again.
    - Step 3: the session passes `--ranking <ranking.hash>`.

    `test_the_skill_drafts_the_ranking_the_script_reads` fails if the skill's path isn't `RANKING_FILE.as_posix()`, or if any of the three is missing. `test_autopilot_grants_no_other_skills_writes` still passes unchanged: no `Write` in `allowed-tools`.
17. **The docs say it.** These are acceptance checks, each a `## ` section of the change's `checks.md`:
    - `planner-reads-the-ranking`: `plugins/factory/agents/autopilot-planner.md` names the approved order and the WAITS/LEAVE rule.
    - `readme-autopilot-takes-named-seeds`: the factory README's *Autopilot* (*What it takes*, *How it plans*) names the named `decide` seeds, `autopilot-ranking.md`, `--ranking` and the order check.
    - `agents-md-ninth-write`: AGENTS.md's *Writes before a WAIT* lists the ranking file and counts nine.

## Design

**The pool (`candidates()`).** It gets one more argument, `ranking: list[dict] | None`, and drops `item.get("group") != "ready"` as an unconditional skip. A `decide` item stays in only when:
- `bounds["seeds"]` names it, and
- with `state` given, the ranking names it.

Every other filter stays where it is and runs as before: the run's taken seeds, the goal's scope, the seeds and the themes, and an `Issue:` line counting only when named. Then, when `ranking` is given, the found list is sorted with the ranked seeds first by `place` and the rest after in `next_up`'s order. A seed `next_up` leaves out of its items (waiting on an `After:`, or taken by an open change) is still no candidate: naming it changes nothing. Callers:
- `preview()` passes the file's ranking when it has no problems.
- `plan_wave()`, `begin_refusals()` and the loop's other calls pass `state.get("ranking")`.
- `propose_goal()` passes none, so its counts are the pool as named.

**The ranking file.** The skill's session writes it, in the main checkout (`_main(root)`), under `.sdlc/reports/`, which ignores itself. It is the supervisor's draft and never the person's words. Shape:

```
# Ranking

1. 2026-11-21-3 — high — judged — fixes the crash the person's instruction led with
2. 2026-11-21-7 — normal — named — named by the person; shares no file with 1
3. 2026-11-21-9 — low — named — several changes; last, so only if there is room
```

`read_ranking(main, found)` returns `(lines, problems, hash)`. It splits each part on `PLAN_SEP_RE`, as `read_plan()` does, with `maxsplit=3`, so a why may hold a dash. It skips fenced blocks with `factory.FENCE_RE`. Seeds are matched as whole ids (`SEED_ID_RE`), never by prefix. A why is free text and goes only to the preview, the brief and the summary. Nothing parses it again.

**Preview (`preview()`, `preview_question()`).** The preview reads the file, hashes its bytes (`hashlib.sha256`, as `factory._sha` does) and builds `ranking`. It writes nothing, and the existing test pins that. The question gains its clause and its third answer only when `ranking["lines"]` is non-empty and free of problems. A needed but missing or broken ranking gives `question` null, as `goal` null already does, so the skill has nothing to ask until the file is right.

**Begin.** `cmd_autopilot()` gains `ranking: str | None = None`, as its last keyword, so the existing positional calls in the tests stay valid, and the CLI gains `arg("--ranking", metavar="SHA")`. `begin_refusals()` gains the four refusals of R10:
- It reads `status_read()` once more, as `begin_goal()` does, so the check is against the register as it is at the yes.
- It compares the hash the person was shown with the file's.

On success the ranking's lines go into the state beside `bounds` and `goal`, and the file is unlinked. A state written by `--begin` never changes its ranking: no step of the loop writes the key.

**The planner.** `wave_brief()` reads `state.get("ranking")`. `read_plan()` gains `ordered: bool`, true when the state has a ranking. It then checks that the seeds of the WAVE lines, in order, are a subsequence of `found`'s order, and names the first pair out of place. Every candidate is still placed exactly once, so a seed the planner holds back always sits on a WAITS or LEAVE line with its reason: that is the only way left to depart from the order. The planner doc gains a paragraph under *What you're given* saying so.

**Summary.** `summary()` adds `ranking`. `write_summary()` adds the section of R15 through the same `_placeholders()` defusing, and `plan_lines()` is unchanged. Step 3 of the skill names `ranking` among the JSON keys it reports.

**The skill.** Step 1's heading becomes *The bounds and the ranking (writes only the ranking)*. Its flow:
1. Run `--preview` with the person's bounds.
2. If `ranking.needed` is true, or the person named seeds, draft the ranking over `candidates`, and `Write` it to `ranking.path`. A run that needs none, with a file left from an abandoned preview, gets the file written empty, which reads as no ranking.
3. Run `--preview` again and show `shown`.

`allowed-tools` doesn't change: `--preview *` and `--begin *` already cover the new flag, and `Write` isn't granted (see *Alternatives rejected*). So the harness asks the person to allow the write, at the keyboard, before the WAIT. Step 2 lists three answers when the question has three. Step 3's command gains `--ranking <ranking.hash>`, left out when the preview gave none.

**What priority does.** Only the order decides what is opened first: the run reads the ranking as an order. Each line's priority and why go to the planner and the person as context, and nothing in the script branches on `low`. (This is open question 3, left to the person.)

## Contracts touched

- **Autopilot's WAIT: one yes approves one bounded run, and nothing outside it** (AGENTS.md *Autopilot*; the skill's opening). The yes now approves the ranking too. The ranking is shown in `shown`, its hash is fixed by `--begin`, it is refused when it changed, and nothing in the run edits it. `change the ranking` is a dialog answer that approves nothing, like `show the details` elsewhere. Changing what a WAIT approves keeps this change at Tier 2 (`.sdlc/SDLC.md`, *Always Tier 2*).
- **Writes before a WAIT: AGENTS.md names eight, each a named exception.** **This change adds a ninth, and that is a policy edit.** The skill's session writes `.sdlc/reports/autopilot-ranking.md` in the main checkout before the WAIT. It is ignored, it dirties no checkout, and it decides nothing until `--begin` takes it, and only by the hash the person was shown. `--begin` removes it. AGENTS.md's paragraph is edited to say *Nine* and to name it (R17). If the person prefers no new exception, the only other place for the ranking is the command line, which the intent's constraint rules out.
- **The register is only read by autopilot** (AGENTS.md *Autopilot*; *The register*). Nothing in this design opens `inbox.md` for writing, and R14 pins it on a whole run.
- **`[review] sensitive` names `autopilot.py`.** The change gets the deep review. Nothing here moves code into or out of the file.
- **`test_only_autopilot_names_by_autopilot` and 216 R7's `test_autopilot_grants_no_other_skills_writes`.** The skill's bash blocks gain no `--by`, and its `allowed-tools` doesn't change, `Write` still absent. Both tests pass unedited.
- **Skills' invariants** (`tests/test_skills.py`):
  - The skill still has one WAIT heading.
  - Its dialog has three answers, within 2–4.
  - Each yes option's `preview` is still `--preview`'s `shown`.
  - Every bash command is covered by an existing rule.
- **The review doc's failure classes, designed for here:**
  - *A reader of what an agent writes, built for one shape*: R5's shapes and R6's one-try refusals.
  - *A new rule blind to a kind already there*: a state with no `ranking` key, a ranked `ready` seed and an unranked `ready` seed are each tested (R2, R3).
  - *Two versions of the plugin's code in one run*: a run's state is read by the loop that began it, and `code_changed()` already ends a run whose code moves. A state begun before this change has no `ranking` and runs as today.
  - *A doc's claim the change made false*: the README's *What it takes* says "the register's ready seeds", and R17 rewrites it.
- **The scripts run on Windows.** The file is read with `encoding="utf-8"`, the path is printed `as_posix()`, and removing it is `Path.unlink(missing_ok=True)`. Nothing is written with `write_text` here but the state, which already passes `newline="\n"`.
- **Nothing about a project.** Test data uses the neutral ids the file already has (`2026-11-21-n`).

## Alternatives rejected

- **Mark each seed `Priority: high` with `/sdlc:idea`.** It works today, but it takes nine questions and nine yeses. It writes "urgent" into the register as the person's word, when they meant "in tonight's scope", and it outlives the run, so a seed the run didn't reach stays high.
- **Let `--seeds` alone widen the pool, with no ranking.** The person said there is "still a requirement for it to have some ranking". With no ranking, the order falls back to `next_up`, whose order says nothing about the instruction.
- **Let the planner rank on its own.** The planner runs after the yes, unseen, and never heard the instruction. The person wants the ranking from the session that heard it, approved before the run.
- **The subtraction: drop the `ready`/`decide` split from `candidates()`, so autopilot takes every seed.** The split is what keeps an unattended run from building what nobody judged worth building. It stays right for a run with no named seeds, and for `status`. Only seeds named by id get through, and only under a ranking the person saw.
- **Pass the ranking on the command line** (`--rank <id>:<priority>`). The whys are free text, and the intent's constraint keeps free text off command lines. A file hashed into the preview is the pattern the seed path already uses for its drafts.
- **Have `--preview` write the hash to a file, as the seed path's `shown` does.** `--preview` is pinned to write nothing (`test_autopilot_preview_writes_nothing`). The hash goes back through `--begin --ranking`, a hex digest, so the preview stays write-free.
- **Grant `Write` in the autopilot skill's `allowed-tools`.** A grant writes any file with no prompt, in the one skill whose yes starts unattended work. 216 R7's test pins its absence. A permission prompt for one file, at the keyboard before the WAIT, costs a click.
- **A ranking only for the unranked seeds, placed among the rest by `next_up`'s order.** The intent's Outcome asks for "an order across the run's candidates". One order for the whole run is what the person approves and what the planner follows.
- **`low` means "only if there is room", enforced by the script.** That would be a second rule beside the order, and the order already puts `low` seeds last. It is left to the person as open question 3.

## Verification

- `./check.sh` passes: ruff, the format check, the whole suite, and `claude plugin validate --strict`. The new and changed tests of R1–R16 are among those collected. A run that collects none of them is a failure.
- `uv run --group dev pytest tests/test_autopilot.py tests/test_skills.py -q` passes. Healthy output lists no failure and no error, and `test_autopilot_grants_no_other_skills_writes` and `test_only_autopilot_names_by_autopilot` pass unedited.
- Each `checks.md` section of R17 exits 0 through `factory.py accept`.
- **The person's:**
  - In a session on this checkout (`claude --plugin-dir <path-to-clone>`), run `/sdlc-factory:autopilot` with `--seeds` naming two or more unranked ideas, and a goal. Check four things:
    - The first preview says a ranking is needed and asks nothing.
    - The session drafts the ranking and the harness asks to allow the write.
    - The second preview's `shown` holds the ranking right after the goal, and the dialog offers `yes`, `change the ranking` and `no`.
    - `change the ranking` approves nothing and comes back with the ranking changed.
  - Then answer `no`. Nothing is written but the ranking file. An overnight run under a ranking is a paid run and the person's alone. Its `summary.md` should hold a `## Ranking` section, and `git diff` on `.sdlc/work/inbox.md` should be empty once it ends.

