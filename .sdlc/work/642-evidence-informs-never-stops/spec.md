---
id: 642
slug: evidence-informs-never-stops
kind: spec
created: 2026-12-28
updated: 2026-12-28
---

# 642 — The evidence check informs the reviewers and never stops a build · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. A builder's report is never stopped for what its `## Evidence` cites or how it is worded. `verdicts` reads a build round whose builder report has a vouched record holding at least one call that started and gave an exit. It names no `stop`, `mend` or `reask` for the builder, and lists no problem for its report, whichever of these the report has: no `## Evidence` section, a section citing nothing, a cited file read, a citation the record shows never ran, a red run, a run with no exit, a piped or chained part, a run the harness refused, or a run a hook refused. There is one test case in `tests/test_evidence_record.py` per former cause (`no-evidence`, `read-cited`, `never-run`, `no-exit`, `red-run`, `part-run`, `refused`, `hook-refused`), and each fails while `_judged()` still reads citations.

R2. The same holds for a patch round's builder report. `patch_verdicts()` goes on to `gate` for each R1 case and never names `mend` for the builder. Its test is in `tests/test_patch_round.py`.

R3. A builder's report whose session never ran anything still stops. When no run in the report's vouched record holds a call that started and gave an exit, `verdicts` names `stop` with `way: mend` for the builder, its problem naming `RAN_NOTHING` and the record's path. Its mend's line in `runs/mend-causes` is `no-evidence`. The same holds for a patch round's report under `patch_verdicts()`. The tests fail if such a report passes, in a build round or a patch round.

R4. The record's own checks still stop a builder report as they do today. Each of these is a `no-record` problem whose words say no command can be checked: no record, a record the ledger doesn't vouch for, a `runs/unrecorded` line for the report, or an unvouched `runs/unrecorded`. The existing tests of these cases pass, and a test fails if any of them lets the report through.

R5. The behaviour check is judged exactly as before: its record's latest run alone, `RAN_NOTHING` when it holds no call that started and gave an exit. `test_a_behaviour_check_that_ran_nothing_stops`, `test_a_behaviour_check_is_judged_by_its_record_alone`, `test_a_behaviour_check_s_red_is_not_a_stop` and `test_a_behaviour_mend_says_what_the_script_checks` (`tests/test_evidence_record.py`) pass with their assertions unchanged.

R6. The record is written as before. An `agent` run of the builder, the resolver or the behaviour check writes its `build/<kind>-<n>[.<role>].evidence.md`, vouched before it is written: each call's command, real exit or `Exit: none (<why>)`, `Stages:` when its pipe's stage exits were captured, and its output's last 20 lines, with credentials and `[evidence] redact` matches as `<redacted>`. A record written before this change reads back call for call through `read_evidence_record()`, its `Replaced:` lines skipped. The existing record, redaction, stage-capture and `session_calls()` tests pass, among them the tests of `capture_joiner()` and `staged_calls()`. No new run section holds a `Replaced:` line, and a test fails if a mend's run writes one.

R7. No run writes an evidence citation's mend causes or never-ran findings any more. After a builder mend answering R3's stop, `runs/mend-causes` holds `no-evidence` alone and no `runs/never-ran.jsonl` exists. A test in `tests/test_factory_agent.py` fails if either is written otherwise.

R8. The retrospective still reads past windows. A closed change whose `runs/mend-causes` names `never-run`, `red-run`, `no-exit`, `part-run`, `read-cited`, `refused` or `hook-refused`, and whose `runs/never-ran.jsonl` holds shaped lines, counts under `autonomy.spurious_stops.by_cause` and `never_ran` exactly as before. `run_records.MEND_CAUSE_NAMES` and `NEVER_RAN_SHAPES` keep every name. `test_autonomy_counts_read_each_mend_cause`, `test_autonomy_counts_split_never_ran` and `test_retro_autonomy_splits_never_ran` (`tests/test_retro.py`) pass with their assertions unchanged.

R9. The retrospective counts reviewers' findings that rest on a record. `autonomy` gains `record_findings`: `count`, the reviewers' `- CHANGE:` lines across a factory change's `reviews/*/<role>.md` (the arbiter's `verified.md` left out) that name an evidence record (a path ending `.evidence.md`); `changes`, the changes holding any; and `n`, the factory changes read. The report states it beside the spurious stops. A change closed before this one counts 0, never `unknown`. A test in `tests/test_retro.py` fails if a fixture's CHANGE line naming `build/round-1.evidence.md` isn't counted, or if one naming another path is. (Open: the person may answer "count nothing", which drops this requirement; see the questions.)

R10. No agent prompt asks for a citation. `plugins/factory/agents/builder.md` and `resolver.md` close their report with `## Evidence` in prose: what was run and what it showed, never parsed. They keep no `$ <command>` citation rule, no `! ` negation rule and no paragraph on pipes, chains or stage exits. `builder.md`'s docs search is no longer "cited". `prompts/mend.md`'s `evidence` part asks for what R3 checks, as `behaviour-evidence` does, without the verdict clause. `prompts/patch.md`, `resolve.md` and `train-resolve.md` ask for no citation. `skills/build/SKILL.md`'s mend line names a report whose session ran nothing or whose record is missing, never a cited command. Check: `checks.md`, *No prompt asks for a citation*.

R11. The code and test reviewers and the approver are told where the record is. `agents/reviewer-code.md`, `reviewer-test.md` and `approver.md` each name the record beside the builder's and the resolver's report (`build/<kind>-<n>.evidence.md`) and what it holds. They say that a claim in the report the record contradicts is a finding weighed like any other, named with the record's path, and never a refusal of the report's form. Check: `checks.md`, *The reviewers and the approver read the record*.

R12. `evidence.py` keeps the record and loses the citation judge. None of these is defined in the module or anywhere else in `plugins/factory/scripts/` or `scripts/`: `cited_commands`, `citations_digest`, `never_ran_findings`, `_never_ran_shape`, `_expected_run`, `_found`, `_wrong`, `_inside_run`, `_unread_run`, `CITED_NEVER_RAN`, `CITED_RED_RUN`, `CITED_PART_RUN`, `CITED_NO_EXIT`, `CITED_REFUSED`, `CITED_HOOK_REFUSED`, `READ_NOT_RUN`, `EVIDENCE_NO_SECTION`, `EVIDENCE_CITES_NOTHING`, `SHAPE_*`. `factory.py` loses `replaced_digest()`, `never_ran_line()` and their markers in `MEND_MARKERS`. The module is at most 1,200 lines (1,763 today). `tests/test_modules.py`'s `EVIDENCE_NAMES` lists what remains, and its docstring-rules test names the record's rules, not the citation's. Check: `checks.md`, *The citation judge is gone*, beside the updated `test_the_evidence_lives_in_evidence`.

R13. The docs say what the record is for now. The factory README's *Shown, not said* reads as the person's principle: working, high-quality code over a step that adds nothing to it, proof welcome and never required. It says the record is written for the reviewers and stops a report only when its session ran nothing or the record can't be trusted. The README's other mentions of the judge (the module paragraph, the mend paragraph, the `runs/never-ran.jsonl` row, the reply rows) agree. So do `docs/REFERENCE.md`'s retrospective fields (the citation causes and `never_ran` come only from earlier changes; `record_findings` described), `docs/RETRO-SCORECARD.md`'s spurious-stops entry, `docs/FEATURES.md`'s `command-run` line (stage exits recorded for the record, not "for the evidence check") and `.sdlc/REVIEW.md`'s *A reader of what an agent writes* (no longer naming the evidence check's citations). `evidence.py`'s docstring and `EVIDENCE_NOTE` (the header a new record carries) no longer say a reply's citations are checked. Check: `checks.md`, *The docs drop the citation judge*, with `test_the_docs_point_to_the_evidence_module`.

R14. `./check.sh` passes: ruff, the format check, the whole suite and `claude plugin validate --strict`.

## Design

**One judge, reading the record alone.** `evidence.py`'s `_judged()` stays the one judge, and `evidence_problems()` its one entry, so `run_state.py`, `patch_round.py` and `landing.py` call it unchanged. Its first half stays as it is, the record's own checks: an `unrecorded()` line, no record, an unvouched record, each a `no-record` problem (R4). After that it reads nothing of the reply's text, for any role:

- **The behaviour check** (`RUNS_THE_CHANGE`): as today, its latest run must hold a call that started and gave an exit, else `RAN_NOTHING` (R5).
- **The builder's report:** any run of its record must hold such a call, else `RAN_NOTHING` with the record's path (R3).

The builder's check is "any run" on purpose. Today a report resumed for a gate fix, or after a decision, may rest on an earlier session's runs and pass. "Latest run" would newly stop it. "Any run" stops exactly the report that never ran anything, as the intent's constraint keeps. `_problem()`'s `never_ran` field goes, and `_judged()` returns plain words again.

**What leaves `evidence.py`.** It loses the citation reader (`cited_commands()`, `_still_open()`), the readings a citation is matched by (`_expected_run()`, `_bare_cd()`, `_chain()`, `_found()`, `_run_in()`, `_named()`, `_keys()`, `_rows()`, `_part_exit()`, `_pipefail()`, `_piped()`, `_final_stages()`, `_flipped()`, `_nested()`, `_inside_run()`, `_unread_run()`, `_wrong()`, `_cloned()`, `_unescaped()`, `_command_key()`) and the never-ran shapes. It also loses `citations_digest()` and the refusals' words. The plan settles which helpers the stage capture still needs, by what `capture_joiner()` calls. `command_parts()`, `_split()`, the heredoc readers, `COMPOUND_WORDS`, `_final_start()` and `_compound()` serve `capture_joiner()` and stay. So do `_refused()` and `_hook_refused()`, which serve `staged_calls()`, and `session_calls()`, which `unrun_reply()` reads too. The docstring is rewritten to the record's rules: what is written, redaction, vouching, the unrecorded note, stage capture, refused and hook-refused calls as the record marks them, and the one judgement above. `EVIDENCE_NOTE` says the record is written for the reviewers and the person. Only new records carry the new note; nothing reads the note, so old records read as before.

**`factory.py`.**
- `agent` no longer computes `replaced_digest()` or never-ran findings, and so writes no `Replaced:` header and no `runs/never-ran.jsonl` line (R6, R7). It still writes `runs/mended` and `runs/mend-causes` for every mend.
- `MEND_MARKERS` keeps `RAN_NOTHING` → `no-evidence` and `EVIDENCE_NO_RECORD` → `no-record`, and drops the citation markers. `mend_causes()` is otherwise unchanged.
- `evidence_mend()` stays: a builder's mend (R3's and R4's stops) gets the reworded `mend.md` `evidence` part, and a behaviour check's gets `behaviour-evidence`, unchanged.
- `holds()` still picks a builder's or resolver's reply by its `## Evidence` heading, which R10 keeps as a prose section. A reply without it is filed as the last reply, as today, and stops nothing.
- `EVIDENCE_ROLES` stays: it decides which roles get a record.

**The resolver.** No reader judges its citations today. `evidence_problems()`'s callers are the build round's builder report (`run_state.py`), the patch report and patch-round behaviour checks (`patch_round.py`) and the landing's behaviour check (`landing.py`). So its change is only its prompt (R10). Its record is still written, and `train.py`'s list of the resolution's own records (`evidence_record()`, `UNRECORDED`) is unchanged. The landing review that re-reviews a resolved conflict now reads the record through the reviewers' new pointer (R11).

**The retrospective.** `run_records.autonomy_counts()` is unchanged in what it reads of `runs/mend-causes` and `runs/never-ran.jsonl`, so past windows count as before (R8). It gains the `record_findings` reading (R9): for each reviewer reply under `reviews/` in the closed change (`listing()`), its `CHANGE_RE` lines whose text names a path ending `.evidence.md`. `retro.py` sums it like the other `autonomy` parts and adds one clause to the spurious-stops line. If `tests/test_feature_map.py` maps `retro`'s `surface`, `docs/FEATURES.md` gets its line.

**Unchanged, though the intent's Affected list names them.** `scripts/sdlc.py`'s `never ran: <why>`, `scripts/closing.py`'s "never ran" and `scripts/board.html`'s `never ran:` are all the deploy's, and the board's mend label is generic (`mending the <role>`). None of them reads an evidence mend cause. `landing.py`, `train.py` and `run_state.py` need no edit, because their calls into `evidence_problems()` and `evidence_record()` keep their signatures.

**Edge cases.**
- A builder report resumed after a decision, running nothing new: passes on its earlier runs (R3's "any run").
- A record whose every call ran in the background: `RAN_NOTHING`, as today, where such citations were `no-exit`.
- A mend of a reply written before this change, with `## Evidence` citations: its run writes no `Replaced:`, and its causes are read as R3 and R4 say.
- A change built partly before and partly after this lands: its `runs/mend-causes` may hold both kinds. The retrospective counts each line as written.

**Boundaries.** This change always keeps the record, its vouching, its redaction and the stage capture, and keeps the behaviour check's stop and every stop on a reply that won't parse. It asks first before touching `RAN_NOTHING` for the behaviour check, the stage capture's existence, or any `Sdlc-*` trailer. It never deletes a committed record or a past `runs/never-ran.jsonl`, never renames a mend cause, and never adds a new stop.

## Contracts touched

- **The records ledger** (AGENTS.md, *The factory*: "A record is a verdict only while the records ledger vouches for it"). Unchanged. The record is still vouched before every write, and the judge still refuses an unvouched one (R4, R6).
- **What a host already has means** (`.sdlc/SDLC.md`, *Always Tier 2*: a file the plugin writes, "its writing stopped"). `runs/never-ran.jsonl` and seven mend-cause tokens stop being written, and a builder report's `## Evidence` changes meaning from citations to prose. This is why the change is Tier 2. Past records keep their meaning: every reader of them stays (R8), and `MEND_CAUSE_NAMES` keeps every name.
- **Metrics and trailers** (AGENTS.md, *Metrics*: "extend them, never redefine"). Not touched: no `Sdlc-*` trailer carries a mend cause (`scripts/metrics.py` names none). `record_findings` is a new read-only field in `retro`'s JSON, which the process doc treats as additive.
- **Module pins** (AGENTS.md, *Modules loaded by path*; `tests/test_modules.py`). `evidence.py` stays loaded by path and bound to `factory.py`'s names. `EVIDENCE_REACHES` keeps `vouched`, `_vouch`, `_placeholders`, `_own_folder` and `evidence_redact`, which the record writer uses. `EVIDENCE_NAMES` shrinks to what remains. `run_records.py` keeps its constants and loads no evidence code.
- **No agent but the builder runs `checks.md`; agents that judge have no Write** (AGENTS.md, *The factory*). Unchanged: the reviewers and the approver only read one more file, and the approver still has no shell.
- **Narrow `allowed-tools` and the skills' shape** (`tests/test_skills.py`). The build skill's edit is prose in a step that already exists, with no new command and no new rule.
- **This repo's process docs hold only its answers** (`tests/test_defaults.py`). The `.sdlc/REVIEW.md` edit stays under the heading it already has, and restates nothing from the guide.
- **Delete before adding** (`.sdlc/PRODUCT.md`, *Principles*). This change removes a judge, its stop, its mend causes and five prompts' citation rules. It adds three short pointers and one count. The count is a figure, not a prescription: it is how the Bet "a removal that moves escapes the wrong way is put back" can be read.

No invariant needs to move.

## Alternatives rejected

- **Keep the stop and teach it more shapes.** 582, 607 and 611 did this. The audit of 62 stops found none that caught a false claim of success, and 17 that were the check misreading the record. More rules would mean more prose to the model (against O7) and more false stops (against O6).
- **Turn the judge's refusals into advisory findings.** This keeps all the matching code, and at the audit's rate (one claim in 62 false, and that one false in the safe direction) the reviewers and the person would mostly read noise. A reviewer reading the record does the same job with judgement.
- **Remove the record too** (the subtraction under the addition). It costs nothing to write and is the only thing a reviewer can check a claim against. The intent keeps it.
- **Remove the pipe stage capture now.** Its first reason, the judge, is gone. But the record's `Stages:` line is what shows a reviewer a red `pytest` behind a green `tail`, and the intent keeps the record as it is. It is a candidate for a change of its own, weighed against the wrapper's own risk (it rewrites piped Bash calls).
- **Drop the `## Evidence` heading from the builder's and resolver's reports.** `holds()` picks which of a session's replies is the report by that heading. Without it the picker would need a guess, and a background notice answered after the report could be filed in its place. Prose under the heading costs one line and is the behaviour check's shape already.
- **"Latest run" for the builder's ran-nothing check, as the behaviour check has.** It would newly stop a resumed builder whose report rests on its earlier session's runs, a stop the intent never asked for.
- **Tell reviewers to read the record only on a deep diff or a sensitive path.** That would be a conditional rule in the prompt. The pointer is one line either way, and the reviewer already decides which claims its review rests on.
- **Count nothing in place of the citation causes.** No figure would then show a rise in false claims after the guard leaves, which is exactly what the product's Bet says would put a removal back. (Still the person's call; see the questions.)

## Verification

- `./check.sh`: ruff and the format check clean, pytest green with no test deselected, `claude plugin validate --strict` passing. The summary line shows the suite ran a non-zero count.
- `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_patch_round.py tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py`: all pass. R1's eight cases and R3's and R4's stops are among them.
- `uv run --quiet --script plugins/factory/scripts/factory.py accept <NNN>` (the landing's run of `checks.md`): each section named in R10 to R13 exits 0.
- `wc -l plugins/factory/scripts/evidence.py`: 1,200 or fewer.
- **The person's:** the next factory builds after this lands. Their `runs/mend-causes` hold no `never-run`, `red-run`, `no-exit`, `part-run`, `read-cited`, `refused` or `hook-refused`, and no `runs/never-ran.jsonl` appears. The next `/sdlc:retro` shows those causes only for changes closed before this one, and `record_findings` with its `n`. A factory run is a paid session, so it is never a requirement's check.

