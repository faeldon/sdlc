---
id: 290
slug: spurious-stops-by-cause
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 290 — The factory's spurious stops are counted by cause, and the commonest, the behaviour brief's `cat`, goes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. Each mend and reask `factory.py agent` files (`--task mend`, `land-mend`, `reask`, `land-reask`) also appends one line to a new record, `runs/mend-causes`. The line is the exact line it appends to `runs/mended`, then one space, then the stop's causes: each distinct cause once, joined by `,`, in `MEND_CAUSE_NAMES` order. Examples are `builder 2 never-run,no-exit`, `behaviour land-1 read-cited` and `approver 1 reask decision-lines`. The cause line is written just before the `runs/mended` line. A session that fails (the `problem` path that calls `_unrecord_mend()`) writes neither line. Check: `test_a_mend_records_its_cause_beside_its_line` in `tests/test_factory_agent.py` runs a build mend, a reask, a landing mend and a landing reask through `cmd_agent` with a stand-in `_claude()`. It asserts each `runs/mend-causes` line, and that a failed session leaves both files as they were.
2. R2. `runs/mended` keeps its current shape byte for byte: `<role> <round>`, `<role> land-<n>`, `… reask`. `mended()`, `reasked()`, `landing.land_mended()`, `landing.land_reasked()` and `factory_records.autonomy_counts()` read it unchanged. Check: the existing `tests/test_land.py` assertion that `runs/mended` reads exactly `behaviour land-1\n` after a landing mend still passes. R1's test also asserts that `runs/mended` holds no cause token.
3. R3. A stop's cause comes from the problems that the verdict state the mend's prompt is built from names for the reply the mend writes: those starting with the target's path relative to the folder, the rule `evidence_mend()` already uses. A build mend or reask reads them from `run_state.loop_state()`, and a landing mend or reask from `landing.land_verdict()`. One classifier, `mend_causes(role, problems)` in `factory.py`, maps each problem to one cause of `MEND_CAUSE_NAMES`:
   - `no-evidence`: no `## Evidence` section, or one that cites no command.
   - `no-record`: no evidence record, one the script didn't write, or one `runs/unrecorded` names.
   - `read-cited`: a cited `cat`, `head`, `tail` or `sed -n` of a file that never ran, the `READ_NOT_RUN` wording.
   - `never-run`: a citation the session never ran.
   - `no-exit`: its last run has no exit.
   - `red-run`: its last run exited non-zero, or `!` saw 0.
   - `part-run`: it ran only as part of a pipe or compound whose exit doesn't tell.
   - `verdict-lines`: `_no_verdict()`.
   - `decision-lines`: `NO_DECISION`.
   - `uncarried-default`: `UNCARRIED`.
   - `no-reason`: `NO_REASON`.
   - `arbiter-answers`: any problem in the arbiter's `verified.md`.
   - `other`: any problem of no known shape, and the cause given when no problem names the target.

   Check: `test_each_mend_cause_comes_from_its_own_stop` in `tests/test_factory_agent.py`, parametrised over every cause but `other`. It builds the problem with the real function that makes it (`evidence_problems()` on a fixture reply and vouched record, `_no_verdict()`, `read_decision()`, `run_state.uncarried_text()`, `run_state.unreasoned()`, `read_verified()`), not a copied string, and asserts `mend_causes()` names that cause. A rewording that the classifier stops matching fails the test. One more case asserts that an unknown string gives `other`.
4. R4. A behaviour check that cites `cat .sdlc/work/<change>/build/round-1.gate.md` without running it is recorded as `read-cited`, not `never-run`. This is the cause 2026-12-07-5 names, kept apart so the next retrospective shows whether R9 removed it. Check: a case of R3's test that runs `evidence_problems()` on such a reply.
5. R5. `factory_records.autonomy_counts()` gains `causes` and `roles`.
   - `causes` counts each build and landing mend, the same lines `mends` counts (reask lines stay uncounted, as now), once under every cause its `runs/mend-causes` line names. A mend with no cause line is counted as `unknown`, which is never written. A cause token outside `MEND_CAUSE_NAMES` is counted as `other`.
   - `roles` counts the same mends by role, with `RENAMED` applied, so `verifier 1` counts as `arbiter`.
   - `mends` is unchanged. A change with no `runs/mended` gives `{}` for both.

   Check: `test_autonomy_counts_read_each_mend_cause` in `tests/test_retro.py` covers four cases:
   - a record from before, with no `runs/mend-causes`: every mend is `unknown`.
   - a mixed record, where a cause line has no mend line and isn't counted.
   - a reask line, which isn't counted.
   - an unknown token, which counts as `other`.
6. R6. `retro`'s `autonomy.spurious_stops` gains `by_cause` and `by_role`, summed over the window's factory changes. Its existing keys (`build`, `landing`, `changes`, `per_change`, `n`) keep their values. Check: `test_retro_autonomy_counts_auto_landed_from_the_change_commit` asserts the whole `spurious_stops` dict, with `"by_cause": {"unknown": 2}` and `"by_role": {"builder": 1, "code": 1}` for its fixture. A new case with a `runs/mend-causes` file asserts named causes.
7. R7. `## Autonomy`'s spurious-stops line names the causes, commonest first, with ties in `MEND_CAUSE_NAMES` order and `unknown` last, then the roles in the same way. For example: `…; by cause: never-run 4, red-run 2, unknown 9; by role: builder 7, behaviour 6.` The line says that a mend with two causes counts under each. With no mends it has no cause or role clause. Check: `test_autonomy_text_names_stops_by_cause` in `tests/test_retro.py` covers the order, the tie and the clause dropped at zero.
8. R8. `scripts/factory_records.py` holds copies of `MEND_CAUSES` (the path `runs/mend-causes`) and `MEND_CAUSE_NAMES`, equal to `factory.py`'s. Check: both names are added to `RECORD_NAMES` in `tests/test_modules.py`, whose existing pin compares each copy with the factory's.
9. R9. `plugins/factory/agents/reviewer-behaviour.md` no longer names a `cat` of the gate record or asks for it to be cited as run. It names `build/round-N.gate.md` in prose as the suite's result, which the evidence names in prose. "A file you read with the Read tool is no command" is still said twice, at the gate record and at `## Evidence`. Check: `test_no_agent_prompt_lets_a_read_leave_its_exit_off` in `tests/test_factory_depth.py` changes its line-295 assertion to the reverse. It fails if the flattened brief holds `cat .sdlc/work`, or `gate.md` followed by `in a shell` or `cite it as you ran it`. `test_the_behaviour_brief_cites_only_what_ran_in_a_shell` and `test_skills.py`'s `build/round-N.gate.md` and "never run the gate again yourself" assertions still pass.
10. R10. `runs/mend-causes` decides nothing. `verdicts`, `land-verdicts`, `mended()`, `reasked()`, `land_mended()` and `land_reasked()` never read it, and the step record, board and `status` are unchanged by it. Check: `test_mend_causes_decide_nothing` in `tests/test_factory_agent.py` puts a garbled `runs/mend-causes` into a run stopped for a mend. It asserts that `verdicts`' JSON and `mended()`/`reasked()` are identical with and without the file. A source assertion checks that `MEND_CAUSES` appears in `factory.py` only in its definition and `cmd_agent`'s writer, and in no other script under `plugins/factory/scripts/`.
11. R11. `docs/REFERENCE.md`'s retrospective `autonomy` paragraph names `runs/mend-causes`, `by_cause` (with `unknown` for a record from before) and `by_role`. `docs/RETRO-SCORECARD.md`'s spurious-stops **Where** and **Status** name them too. Check: `test_the_reference_names_stops_by_cause` in `tests/test_retro.py` asserts that each doc names `mend-causes` and `by_cause`.

## Design

**The record.** `runs/mended` is the allowance: the once-a-round rule of five readers in two plugins, and the source `factory_records.autonomy_counts()` counts mends from. It stays untouched (R2). The cause goes in a separate append-only record in the same folder, `runs/mend-causes`, defined in `factory.py` beside `MENDED`:

- `MEND_CAUSES = Path("runs") / "mend-causes"`
- `MEND_CAUSE_NAMES`, the fixed tuple of R3, in the order R1 and R7 use.

Each line is the `runs/mended` line it explains, then a space, then the causes. A reader splits it at its last space, `line.rpartition(" ")`: causes hold no space, and the prefix is matched to a `runs/mended` line by exact text. The pair (role, round, kind) is unique, because the allowance permits one mend and one reask per role per round. So there is one cause line per mend line and nothing to deduplicate. The file is committed with the change, like the rest of `runs/`, so `retro` reads it at the change's commit through the same `show()` that reads `runs/mended`.

**The writer**, in `cmd_agent()` and nowhere else:

- Once `_task()` or `_land_task()` returns a target for a mend or reask, it computes `causes = mend_causes(role, owed)`. `owed` is the problems the task's verdict state names that start with `target.relative_to(folder).as_posix()`.
- A build mend or reask reads `state["problems"]`, the `loop_state()` that `cmd_agent` already holds.
- A landing mend or reask calls `landing.land_verdict()` once more with the same arguments `_land_task()` used. Alternatively, `_land_task()` hands back the problems it filtered; that choice is the plan's.
- The causes are worked out before the session starts, so they describe the stop the mend answers, not the reply it produces.
- After the session, where `cmd_agent` now writes `f"{role} {rnd}{kind}\n"` to `runs/mended`, it first writes `f"{role} {rnd}{kind} {','.join(causes)}\n"` to `runs/mend-causes`, with `encoding="utf-8"` and `newline="\n"`.
- A crash between the two writes leaves a cause line with no mend line. Readers ignore it (R5) and the allowance never sees it.

**The classifier**, `mend_causes(role, problems) -> list[str]`, is pure, and its result is distinct and in `MEND_CAUSE_NAMES` order.

- **Arbiter:** every problem it holds is `arbiter-answers`.
- **Any other role:** each problem is matched against a fixed marker, in this order, so the more specific match wins:
  1. `NO_DECISION` → `decision-lines`
  2. `UNCARRIED` → `uncarried-default`
  3. `NO_REASON` → `no-reason`
  4. "holds no VERDICT" (`_no_verdict()`) → `verdict-lines`
  5. the `## Evidence` section missing or citing nothing → `no-evidence`
  6. "evidence record" → `no-record`
  7. `READ_NOT_RUN` → `read-cited`, before 8
  8. "the session never ran it" → `never-run`
  9. "has no exit" → `no-exit`
  10. "ran only as part of" → `part-run`
  11. "last run exited" → `red-run`
  12. anything else → `other`
- **Shared wording:** the evidence markers become named constants in `factory.py`, which `evidence_problems()` formats into its messages and the classifier matches. Each wording then lives in one place. R3's test builds each problem through its real constructor, so a rewording the constants miss still fails.

**The reader.** `factory_records.autonomy_counts()` holds copies of `MEND_CAUSES` and `MEND_CAUSE_NAMES` (R8). It already has `RENAMED`. It reads `runs/mend-causes` into a map from line prefix to causes. For each `runs/mended` line it already counts as a build or landing mend:

- It adds one to `roles[RENAMED.get(role, role)]`.
- It adds one to `causes[c]` for each cause in the line's entry, `other` for a token it doesn't know, or `unknown` when there is no entry.

It still never raises: a malformed cause line is just not in the map. Reask lines are read but not counted, as today, so `spurious_stops` keeps its meaning (see Alternatives rejected).

**The retrospective.** `retro._autonomy()` sums `causes` and `roles` over `found` into `spurious_stops["by_cause"]` and `["by_role"]`, as plain dicts sorted by count, highest first, with ties in `MEND_CAUSE_NAMES` order and `unknown` last. `_autonomy_text()` adds the clause described in R7. The insights agent reads `autonomy` as it already does, so the Autonomy pillar sees the split with no change to `retro --insights`.

**The brief** (R9). The sentence "To show the suite's result in your evidence, run `cat …round-N.gate.md` in a shell and cite it as you ran it, as you cite any command, or name the record in prose" becomes a prose-only statement. The gate record is the suite's result for the round, and the evidence names it in prose, never as a `$ ` line, since the script already holds the record. The next sentence, "A file you read with the Read tool is no command…", stays where it is. 278's count of two still holds.

**Edge cases:**

- A mend whose role's problems are empty gets `other`, so its stop is still counted.
- A landing mend's line prefix is `role land-<n>`, matched exactly, so it never joins a build mend's line.
- A record from before this change has no `runs/mend-causes`, so all its mends count as `unknown`. The first retrospective after landing will show mostly `unknown` for the window. It shows an honest split only for changes built after the landing.

## Contracts touched

- **`factory.py` never imports `sdlc.py`; core reads the factory's records only through `scripts/factory_records.py`, under `factory.py`'s names, pinned by `tests/test_modules.py`.** The new path and cause names are copied there under the same names and added to `RECORD_NAMES` (R8). No other core file names the record.
- **`verdicts` reads no state file but `runs/mended` and the vouched records it lists (AGENTS.md, *The factory*).** It doesn't read `runs/mend-causes` (R10), so a run's decisions don't depend on the new file and that sentence stays true.
- **A role is mended once a round, then asked afresh once (`mended()`, `reasked()`, `land_mended()`, `land_reasked()`).** Their record, parsing and refusals are unchanged (R2). An older installed `sdlc` core reading a newer factory's change reads `runs/mended` as before and ignores the new file. No mend goes uncounted, and no second mend is allowed.
- **`retro` is read-only but for its report, and every figure carries `n`.** The new keys are nested in `spurious_stops`, whose `n` covers them. `retro` writes nothing new.
- **Metrics' trailer format is a contract to extend, never redefine.** No trailer is added: the cause is read from the change's own commit, as the rest of `autonomy` is.
- **The scripts run on Windows.** The new write uses `encoding="utf-8"` and `newline="\n"`.
- **Agents that judge have no Write; no agent edits an approved spec.** The brief edit changes words only, and no agent's tools.
- **A doc's claim the change made false (REVIEW.md).** REFERENCE.md and RETRO-SCORECARD.md are updated (R11). AGENTS.md's *The factory* section names `runs/mended` as `verdicts`' input, which stays true. No policy changes.

## Alternatives rejected

- **Append the cause to the `runs/mended` line.** `mended()` splits off the round with `partition(" ")` and requires the rest to be digits, so `builder 2 never-run` would not count as a mend and a second mend would be allowed. `land_mended()` compares the rest to `land-<n>` exactly, and `factory_records` uses `re.fullmatch(r"\S+ \d+")`. All five readers would have to change together. An installed `sdlc` core older than the factory would silently undercount mends, since the two plugins are versioned separately in a host. A separate record leaves every existing reader correct.
- **Classify in `retro`, from the reply files at the change's commit.** The verdict depends on the evidence record's vouching in the records ledger in the git common dir, which history doesn't hold, and on the code that judged at the time. Judging again later, with newer rules, would count a different stop from the one that happened. The cause is recorded when the stop is mended.
- **Make `evidence_problems()` return tagged tuples.** It is the one judge, read by `verdicts`, `land-verdicts`, the mend prompts and the board's copies. Changing its return type would touch all of them for a figure only `retro` reads. Shared constants plus R3's tests through the real constructors give the same guarantee.
- **Count each mend once, under a single primary cause.** That needs a ranking of causes no one has chosen, and it hides the second cause of a multi-problem mend. Counting a mend under each of its causes, and saying so in the line, keeps every cause visible. `build` plus `landing` stays the stop count.
- **Count reasks in `spurious_stops`.** That would change a series the last three retrospectives reported, in the middle of the series. Reask lines do record their cause, so a later change can count them without new data.
- **Add a `Sdlc-Stops:` trailer at close.** It would duplicate what the change's commit already holds and extend the metrics contract for nothing.
- **Delete the gate-record sentence from the brief.** The reviewer still needs to know where the suite's result is, so it stays, in prose.

## Verification

- `./check.sh` passes: ruff, the format check, the full pytest run under xdist, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_land.py tests/test_skills.py -n auto` passes. The new tests pass, and the updated whole-dict assertion on `spurious_stops` passes with `by_cause` and `by_role` present.
- `uv run --quiet --script scripts/sdlc.py retro --json` on this repo, which writes only its report, shows `autonomy.spurious_stops.by_cause` holding only `unknown`. Every change in the window predates the record. `by_role` splits the same total.
- `rg -n 'cat \.sdlc/work' plugins/factory/agents/` prints nothing.
- **The person's:** after the next factory change that stops for a mend lands, open its `runs/mend-causes` and check that the cause matches the stop the board showed. At the next retrospective, read the spurious-stops line in `## Autonomy` and check that it names a commonest cause other than `unknown` for the changes built since. Both are factory runs, which are paid, so they are not requirement checks.

