---
id: 292
slug: evidence-module
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 292 — The factory's evidence check has a module of its own · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code on the base branch:

- The evidence code is one contiguous block, `factory.py` ~2270–2845 (`EVIDENCE_ROLES` through `write_evidence_record()`).
- The stream reader is a second block, ~6698–6785 (`EXIT_CODE_RE`, `ECHO_EXIT_RE`, `_result_text()`, `session_calls()`, `_read_result()`).
- The three shared words it builds on are `EVIDENCE`, `EXIT_RE` and `RUNS_THE_CHANGE` (354–360).
- Outside `factory.py`, only these read the evidence code: `landing.py` (`evidence_problems`, `evidence_record`, `UNRECORDED`, `RUNS_THE_CHANGE`), `run_state.py` (`evidence_problems`, `RUNS_THE_CHANGE`), `tests/factory_helpers.py`, `tests/test_evidence_record.py`, `tests/test_factory_agent.py`, `tests/test_land.py`, `tests/train_driver.py` and `tests/test_modules.py` (the `EXIT_RE` pin, 244 R11).
- `scripts/factory_records.py` holds no copy of any evidence name. Its shared names (`MEND_CAUSES`, `MEND_CAUSE_NAMES`) stay with `mend_causes()` in `factory.py`.
- No doc outside `AGENTS.md` and the factory README names an evidence function.

1. R1. `plugins/factory/scripts/evidence.py` defines every name in a new `EVIDENCE_NAMES` set in `tests/test_modules.py`, and `factory.py` defines none of them. If one stays behind or goes missing, `test_the_named_code_lives_in_its_module[evidence]` and `test_the_evidence_lives_in_evidence` fail. The set:
   - `EVIDENCE`, `EXIT_RE`, `RUNS_THE_CHANGE`, `EVIDENCE_ROLES`, `UNRECORDED`
   - `EVIDENCE_TAIL`, `EVIDENCE_WIDTH`, `EVIDENCE_INDENT`, `EVIDENCE_NOTE`
   - `REPLY_RE`, `RECORD_EXIT_RE`, `REDACTED`, `SECRET_NAME`, `SECRET_SHAPES`
   - `_redacted`, `redacted_calls`, `_record_evidence`, `_note_unrecorded`, `unrecorded`
   - `evidence_record`, `_indented`, `evidence_run_text`, `read_evidence_record`, `write_evidence_record`
   - `_command_key`, `HEREDOC_RE`, `_still_open`, `cited_commands`, `command_parts`
   - `_pipefail`, `_piped`, `_part_exit`, `_part_run`, `NEGATED`, `_expected_run`, `_flipped`
   - `EVIDENCE_NO_SECTION`, `EVIDENCE_CITES_NOTHING`, `EVIDENCE_NO_RECORD`
   - `CITED_NEVER_RAN`, `CITED_NO_EXIT`, `CITED_PART_RUN`, `CITED_RED_RUN`
   - `FILE_READERS`, `READ_NOT_RUN`, `_reads_a_file`, `evidence_problems`
   - `EXIT_CODE_RE`, `ECHO_EXIT_RE`, `_result_text`, `session_calls`, `_read_result`

   Every name keeps its present name and signature.
2. R2. `factory.py` loads `evidence.py` by path exactly once, never by an import or a `sys.path` edit, and binds it to a live view of its own globals as `factory`, the way `landing.py` is bound. `tests/test_modules.py` gains an `evidence` entry in `PAIRS` and in the parametrized lists of `test_the_named_code_lives_in_its_module`, `test_the_modules_read_nothing_while_loading` and `test_the_factory_never_loads_sdlc_py`. `test_the_modules_are_bound_live` asserts `factory.evidence.factory.__dict__ is vars(factory)`. If the module is imported, loaded twice, bound to a copy, or reads a `factory.<name>` while it loads, one of those tests fails.
3. R3. The line between script and module holds as it does for `landing.py`. `factory.py` reaches into `evidence` only for named entries, and no `factory.py` function stays behind that only `evidence.py` calls. `test_the_line_between_script_and_module_holds[evidence]` fails otherwise. Its siblings are `landing.py`, `run_state.py` and `autopilot.py`.
4. R4. The module has no subprocess of its own. It imports neither `subprocess` nor `importlib`, and the only `factory.<name>` it reaches are `vouched`, `_vouch`, `_placeholders` and `_own_folder`, so that the records ledger, the placeholders and the folder-naming stay `factory.py`'s single implementations. A new `test_evidence_reaches_only_its_named_factory_names` in `tests/test_modules.py` reads the module's AST and fails on any other import or any other `factory.` attribute.
5. R5. The behaviour is unchanged: same refusals in the same words, same records, same redaction, same mend causes. Every test in `tests/test_evidence_record.py` passes, and the only edits to them are references (`factory.<name>` becomes `factory.evidence.<name>` for a moved name, or `monkeypatch.setattr(factory, "_vouch", …)` left as it is). No assertion, fixture, expected string or test name changes. Any change of wording or record shape fails a test there, such as `test_a_command_never_run_is_named`, `test_the_record_round_trips` or `test_no_secret_reaches_the_record`. The same holds for the moved references in `tests/factory_helpers.py`, `tests/test_factory_agent.py`, `tests/test_land.py` and `tests/train_driver.py`.
6. R6. `mend_causes()` stays in `factory.py` and reads every refusal's words from the module. `MEND_MARKERS` names `evidence.EVIDENCE_NO_SECTION`, `evidence.EVIDENCE_CITES_NOTHING`, `evidence.EVIDENCE_NO_RECORD`, `evidence.READ_NOT_RUN` and the four `evidence.CITED_*`. A new `test_the_mend_markers_are_the_evidence_wordings` (in `tests/test_evidence_record.py`) asserts that each of those markers is the module's object itself (`is`). R1's test already fails if `factory.py` defines any of them again.
7. R7. The 244 R11 pin now reads the module. `test_modules.py`'s `EXIT_RE` check reads `_pattern(EVIDENCE_PY, "EXIT_RE")` against `sdlc.py`'s `EVIDENCE_EXIT_RE`, and it still fails if either pattern drifts. `test_every_shared_name_is_the_factorys` stays unchanged and green, since `factory_records.py` copies no evidence name.
8. R8. The module follows the Windows rules. `tests/test_windows.py`'s `SCRIPTS` lists `plugins/factory/scripts/evidence.py`, so its `write_text`/`open()` `newline="\n"`, `encoding="utf-8"` and top-level-import checks cover it. Leave it out of the list, or break any of those rules in it, and `test_windows.py` fails.
9. R9. The module's docstring is the contract for the evidence rules. It states every rule the factory README's *Shown, not said* bullet states today:
   - `## Evidence` citations as `$ <command>`, judged against the session's own record and never the reply's `exit:` lines.
   - The record's shape: last 20 lines, `<redacted>` credential shapes, and vouched.
   - Whitespace-insensitive matching against the latest run.
   - A part of a `|`, `;`, `&&` or `||` chain counts, with the builder/resolver exit rule and `set -o pipefail`.
   - Multi-line citations.
   - The `! ` prefix.
   - The behaviour check's red is a finding, not a stop.
   - With no trusted record, including `runs/unrecorded`, the reply is one problem naming the record.

   A new `test_the_evidence_docstring_holds_the_rules` asserts that the docstring holds each of `## Evidence`, `$ <command>`, `<redacted>`, `pipefail`, `` `! ` ``, `runs/unrecorded` and `RUNS_THE_CHANGE`, and fails if one is dropped.
10. R10. The factory README and `AGENTS.md` point to that docstring and stop restating the rules.
    - Each names `scripts/evidence.py`. The README adds it to the closing section on modules beside `landing.py` and `autopilot.py`, and `AGENTS.md`'s factory paragraph names it where it now names `session_calls()` and `unrecorded()`.
    - Neither names any function `evidence.py` defines except `evidence_problems()`.
    - The README's *Shown, not said* bullet keeps only what a person running the factory acts on: a reply ends with `## Evidence` citing `$ <command>`, checked against the session's own record, and a failed check is a stop its mend names. The matching rules are left to the docstring.

    A new `test_the_docs_point_to_the_evidence_module` reads both files and the module's AST. It fails if either doc does not name `evidence.py`, or names a `<function>()` the module defines other than `evidence_problems()`.
11. R11. No test is removed, skipped or renamed. The count goes up only by the new cases R2, R4, R6 and R9–R10 add. Checked by the gate's `pytest` run, and the plan's test list names each new case.

## Design

**The module.** `plugins/factory/scripts/evidence.py` holds the two blocks named in R1, moved verbatim except for the binding prefixes:

- From `factory.py`'s evidence section: the record, redaction, citations, command parts, the judge and the record writer.
- From the stream section: `session_calls()` and the readers it alone calls.
- The three words the evidence code is built on, `EVIDENCE`, `EXIT_RE` and `RUNS_THE_CHANGE`. They move with it because every module-level constant in the block is built from them (`EVIDENCE_ROLES = ("builder", "resolver", *RUNS_THE_CHANGE)`, `EVIDENCE_NO_SECTION = f"has no `{EVIDENCE}` section"`), and a bound module may read no `factory.<name>` while it loads (`test_the_modules_read_nothing_while_loading`).

Its shape copies `landing.py`'s: a docstring that is its contract (R9) and says where the line with `factory.py` falls, `from __future__ import annotations`, its own stdlib imports (`json`, `re`, `shlex`, `pathlib`), and a top-level `factory = None` that the loader replaces.

At run time it reaches `factory.vouched`, `factory._vouch`, `factory._placeholders` and `factory._own_folder` and nothing else (R4). The records ledger, its lock and the placeholder rules stay single implementations in `factory.py`, and a test's stand-in on `factory._vouch` still reaches `write_evidence_record()` (`test_a_failed_record_files_the_reply_and_is_named` relies on this).

**Loading early.** `landing`, `run_state` and `autopilot` are loaded at the end of `factory.py`. `evidence` can't be, because `factory.py` reads its names while it loads:
- `MEND_MARKERS` (~7323) is a module-level tuple of the refusal wordings.
- Several module-level constants and prompt builders name `EVIDENCE` and `RUNS_THE_CHANGE`.

So `factory.py` moves `_Names` up next to its imports and defines `_load_evidence()` there. It sets `evidence = _load_evidence()` before the first module-level use (before line ~350, where `EVIDENCE` stood). This is safe because the module reads nothing of `factory`'s at load: the binding is `_Names(globals())`, a live view of the same dict, so the names `factory.py` defines afterwards are visible to the module by the time any of its functions runs.

**Callers.**
- `factory.py`'s uses become `evidence.<name>`: `holds()`, `_mend_prompt()`'s builder/behaviour branch, `MEND_MARKERS`, `cmd_agent()`'s `EVIDENCE_ROLES` / `evidence_record()` / `_record_evidence()` call, `_claude()`'s `session_calls()`, and the rest.
- `landing.py`'s and `run_state.py`'s become `factory.evidence.<name>` (`evidence_problems`, `evidence_record`, `UNRECORDED`, `RUNS_THE_CHANGE`).
- `factory.py` has two locals named `evidence`: one at ~4388 inside the findings writer, and the `on_paths(evidence, …)` parameter at ~8684. Both are renamed (`cited`, `said`) so that `evidence` names the module everywhere in the file. Neither function calls the module, but a later edit there would otherwise read a string where it meant the module.

**What stays in `factory.py`:**
- `mend_causes()`, `MEND_MARKERS`, `MEND_CAUSE_NAMES` and `MEND_CAUSES`. These belong to the mend, and `factory_records.py` pins its copies of them by `factory.py`'s names.
- `evidence_mend()` and `_mend_prompt()`. They are the mend's prompts.
- `vouched()`/`_vouch()` and the ledger, which every record kind uses.
- `_stream()` and `_figures()`. They read the same stream for replies and cost, not for evidence.

**Docs.**
- The README's *Shown, not said* bullet shrinks to what a person acts on and points to `scripts/evidence.py`.
- A short paragraph joins the README's closing section on modules: evidence lives in `scripts/evidence.py`, loaded and bound like `landing.py`, and its docstring is the rules.
- In `AGENTS.md`'s factory paragraph, the evidence sentence keeps its run rules (mend, reask, `hand`), which are the run's and not the module's. The rules themselves go to the docstring, naming `plugins/factory/scripts/evidence.py` and `evidence_problems()` alone.
- The docstring's text is the union of what the README bullet and the `factory.py` comments (2270–2298, 2711–2712, 350–360) say today, in their words. Nothing new is decided there.

**Edge cases the requirements name.**
- A test that patches `factory.<moved name>` would silently stop reaching the code. The only such patch today is `_vouch`, which stays in `factory.py`. R5 forbids any edit beyond references, so a patch target that moved shows up as a failing test, not a silent pass.
- `test_every_shared_name_is_the_factorys` compares `vars(factory_records)` with `vars(factory)`. A moved name is no longer in `vars(factory)`, but no moved name is in `factory_records.py`, so the shared set is unchanged (R7).

## Contracts touched

- **Modules loaded by path** (`AGENTS.md`, *Architecture*). Modules are loaded by path and never imported, bound to a live view of the script's globals, and each module's docstring is its contract. The design loads `evidence.py` exactly as `landing.py` is loaded, binds it as `factory`, and makes its docstring the contract (R2, R9). It differs in one respect: it loads early rather than at the end of the file. That stays inside the rule `test_the_modules_read_nothing_while_loading` enforces, because the module reads nothing of `factory`'s at load.
- **"`factory.py` never imports `sdlc.py`"** (`AGENTS.md`, *The factory*). `evidence.py` joins `test_the_factory_never_loads_sdlc_py`'s list (R2).
- **"core's copies of a run's records live in `scripts/factory_records.py` alone, under `factory.py`'s names"**. Core copies no evidence name. If a later change copies one, it would be pinned under `factory.py`'s name, which no longer holds it. This spec adds no copy. If one is ever needed, its pin must read `evidence.py`; R7 notes this for the `EXIT_RE` pin, the one cross-plugin pin on these names.
- **"A builder report and a behaviour check end with `## Evidence` … which `evidence_problems()` alone judges"** (`AGENTS.md`). This is unchanged: `evidence_problems()` is still the one judge, and only its home moves (R5, R10).
- **"No agent but the builder runs `checks.md`"**, the records ledger, and vouching. Untouched: `write_evidence_record()` still vouches before writing, through `factory._vouch` (R4).
- **The scripts run on Windows** (`AGENTS.md`). The new file is added to the Windows test's list (R8).
- **"A doc's claim the change made false"** (`.sdlc/REVIEW.md`). R10's test turns the grep this review asks for into a check for the evidence names.
- **"Nothing about a project or a workspace"**. The docstring cites change numbers (244, 249, 263, 278, 280) as the existing comments do, which is this repo's own history, not a host's. No paths.
- No invariant needs to change.

## Alternatives rejected

- **A pure module like `factory_records.py`, unbound, with `factory.py` passing in `vouched`, a ledger writer and the placeholder function as arguments.** This would make `evidence_problems()` and `write_evidence_record()` change signature at every caller, and break the stand-in seam tests use on `factory._vouch`. It would also put a second, different loading pattern into the factory's scripts. The intent asks for the module to be loaded "as `landing.py` and `autopilot.py` are" and "pure where it can be". The binding keeps the four impure calls in `factory.py` and the module free of any subprocess or ledger code (R4).
- **Re-export aliases in `factory.py` (`evidence_problems = evidence.evidence_problems`) so that callers don't change.** This would defeat the point: R1's test reads every assignment as a definition. A stand-in on the alias would also miss the module's internal calls, so a test could pass while patching nothing.
- **Leave `EVIDENCE`, `EXIT_RE` and `RUNS_THE_CHANGE` in `factory.py` and keep the module's constants as literal copies, pinned by a test.** That makes two definitions of the same words inside one plugin and a pin to keep them equal. Moving the three words costs about a dozen call-site edits.
- **Split the stream reader (`session_calls()`) into its own module, apart from the judge.** It produces the calls the record holds, and the intent names it among the evidence code. Two modules would split one contract across two docstrings.
- **Move `mend_causes()` and `MEND_MARKERS` too.** They belong to the mend, not to the evidence. `MEND_MARKERS` also names non-evidence wordings (`NO_DECISION`, `UNCARRIED`, `NO_REASON`), and `factory_records.py` pins `MEND_CAUSE_NAMES` by `factory.py`'s name.
- **Rename the moved private names (`_record_evidence` to `record_evidence`, …) while moving them.** That is a behaviour-neutral churn the intent didn't ask for, and it makes the move harder to review as a move.

## Verification

```bash
./check.sh
```
This is healthy when ruff check and ruff format report nothing, pytest is all green with a count equal to the base branch's count plus the new cases R11 names, and `claude plugin validate --strict` passes.

```bash
uv run --group dev pytest -q tests/test_modules.py tests/test_evidence_record.py tests/test_windows.py
```
This is healthy when every case passes, including the `[evidence]` parametrizations and the new tests from R4, R6, R9 and R10.

```bash
uv run --group dev pytest -q -m portable
```
This is what CI's Windows job runs. It is healthy when all of it passes, `test_modules.py` and `test_windows.py` included.

```bash
git grep -nE '^(def |class )?(session_calls|evidence_problems|cited_commands|command_parts|write_evidence_record)\b' -- plugins/factory/scripts/factory.py
```
This is healthy when it prints nothing.

A person's check, not a requirement's: run one factory build on a small Tier 1 change after this lands, and see a builder report's evidence judged and its record written, `build/round-1.evidence.md` with `<redacted>` where a credential shape appeared, exactly as before. Each such run is a paid model call, so it never runs in the gate.

**Boundaries.**
- **Always:** move code verbatim but for its binding prefixes; keep every name, signature, wording and record shape; keep `evidence_problems()` the one judge.
- **Ask first:** adding `plugins/factory/scripts/evidence.py` to `[review] sensitive`; adding a row for it in `docs/CONTRIBUTING.md`'s file table, which today lists `landing.py` alone of the factory's modules; any rename.
- **Never:** change a refusal's words, the record format, the redaction shapes or the mend causes; copy an evidence name into `factory_records.py`; split the other modules M30 names in this change.

