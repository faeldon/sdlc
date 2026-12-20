---
id: 490
slug: never-ran-stops-split-and-cut
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 490 — Find why the behaviour check and the builder stop as "never ran", and cut the commonest cause · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What I took as given and checked in the code:

- Only one place decides a citation never ran. In the code that is the `call is None` branches near the end of `evidence_problems()` in `plugins/factory/scripts/evidence.py` (the `CITED_UNSPLIT` one and the plain `CITED_NEVER_RAN` one).
- The refusal already names up to three calls that start with the citation's first word (`alike`).
- `agent` in `plugins/factory/scripts/factory.py` reads a mend's causes before its session writes over the reply. It then appends `runs/mend-causes` after the session. Only the retrospective reads that file, through `scripts/factory_records.py`'s `autonomy_counts()`, which splits each line at its last space.
- `runs/` is committed with the change's folder, and the retrospective reads it from history with `show()`.
- The judge reads every run in a reply's evidence record, not just the latest. So a fresh mending session can cite a call an earlier session of the same reply ran.
- The record of a session's calls is written only after the session ends. So the script can't give a session its own calls before it replies.

R1. When `agent` runs a mending task (`mend`, `reask`, `land-mend`, `land-reask` or `patch-mend`) for a role in `EVIDENCE_ROLES`, and the stop's causes include `never-run`, it appends one JSON line to `runs/never-ran.jsonl` for each citation the judge refused as never run. The judgement is read before the session writes over the reply, at the same point `mend_causes()` is read now. Each line holds:
- `mend`: the mend's own `runs/mended` line, such as `behaviour 2` or `builder land-1 reask`.
- `reply`: the reply's path in the folder.
- `cited`: the citation as the judge read it.
- `shape`: one of R6's shapes.
- `named`: the calls the refusal names, in the order it names them, empty when it names none.

A test in `tests/test_factory_agent.py` runs `agent --task mend` with a stub session on a behaviour reply that cites a command no call ran. It fails if the line is missing or any field differs from what the refusal says.

R2. Only never-ran refusals get a line. These write none:
- a mend whose causes are only others (`red-run`, `no-exit`, `part-run`, `read-cited`, `copied`, `refused`, `hook-refused`, a verdict-line cause);
- a cited file read (`read-cited`);
- a copied reply's refusal (`copied`).

A test fails if any of these writes a line.

R3. `cited` and each `named` call are written as the evidence record writes them. That means through `_own_folder()` and `_placeholders()`, with each credential shape and each match of the base branch's `[evidence] redact` written as `<redacted>`. A test with a citation that holds a token and the checkout's absolute path fails if either reaches the file raw.

R4. `runs/never-ran.jsonl` decides nothing. `verdicts`, `land-verdicts`, `status --json` and the board read the same whether it is absent, garbled or present. Only `agent` writes it. `test_mend_causes_decide_nothing` (`tests/test_factory_agent.py`) is extended to the new file, or gets a sibling test that does the same. Either one fails if any of those readings changes, or if a second writer names the path.

R5. The judge stays the only judge. `evidence.py` gives one internal judgement that both `evidence_problems()` (the problem texts, as today) and a new `never_ran_findings()` (R1's structured entries) are read from. Every existing test in `tests/test_evidence_record.py` passes unchanged. A new test fails if any never-ran problem text and its finding disagree on the citation or the calls named.

R6. A refused citation's shape is the first of these, in this order, that holds. The tuple is `NEVER_RAN_SHAPES` in `factory.py`:
- `inside`: it ran inside a call `command_parts()` kept whole (the `CITED_UNSPLIT` refusal).
- `pipe`: it holds a `|` stage, and its text before the first `|` ran, whole or as a part.
- `chain`: it is two or more commands with no `|`, and each of them ran.
- `cd`: it starts with `cd`.
- `alike`: a call the session ran starts with its first word, which is the refusal's `it ran …`.
- `unseen`: none of the above.

A parametrized test in `tests/test_evidence_record.py` builds one record and citation for each shape. Two of the cases take their shapes from this session's examples (neutral data), and the test fails if any case comes out as another shape:
- the piped `uv run --group dev pytest tests/test_x.py -q -n 1 2>&1 | tail -5` gives `pipe`;
- a `;`-joined `ruff format . ; ruff check . ; pytest -q` gives `chain`.

R7. `scripts/factory_records.py` keeps copies of `NEVER_RAN` (the path `runs/never-ran.jsonl`) and `NEVER_RAN_SHAPES` under `factory.py`'s names. They are added to `test_every_shared_name_is_the_factorys`'s asserted set in `tests/test_modules.py`, which fails if either copy drifts or drops out.

R8. Some cited chains are read as the commands they join. This covers a citation joined by `&&` alone, not led by `! `, that no call ran whole or as a part, but each of whose commands ran: whole, as a part, as the rest of a `cd` home, or read undoubled. Each command is judged as a citation of its own, and each problem is named against the chain: no exit, a red run for the builder and the resolver, a part whose exit doesn't tell, a hook's refusal, or every run refused. It passes when each command does. For a role in `RUNS_THE_CHANGE`, a failing exit stays a finding, never a stop. Tests in `tests/test_evidence_record.py` fail on any of these, for a builder that ran `ruff format --check .`, `ruff check .` and `pytest -q` as three separate calls and cites them joined by `&&`:
- the citation is refused while all three exited 0;
- it passes while `pytest -q` exited 1, when it should be a red-run problem naming `pytest -q`;
- it isn't refused as never-ran while `pytest -q` never ran.

R9. Nothing unrun passes. These are still refused as never ran even when each of their commands ran on its own:
- a citation joined by `;` or `||`;
- one holding `|`;
- one led by `! `;
- one with any command no call ran.

A test fails if any of these passes.

R10. `_copied()` counts a chain as run when this session ran each of its commands (R8's reading). So a mended reply that cites such a chain is never refused as copied. A test fails if it is.

R11. The behaviour check's prompt, `plugins/factory/agents/reviewer-behaviour.md`, says in its `## Evidence` paragraph:
- `## Evidence` holds only calls this session made, each copied from the call as it was sent;
- it never holds a command composed for the person, such as a `cd <path-to-clone> && …` line, a script it didn't run as written, or a pipe or a flag it added after the run;
- a command for the person to try goes under `## Notes` with no `$ `.

Checked by `checks.md`'s section *The behaviour check cites only its own calls*, which greps the prompt for each of the three rules.

R12. `factory_records.autonomy_counts()` returns `never_ran` with three counts:
- `roles`: the mends whose `runs/mend-causes` line names `never-run`, by role, with `RENAMED` applied. These are read from history, so older changes count too.
- `shapes`: the refused citations in `runs/never-ran.jsonl` by shape, with any name not in `NEVER_RAN_SHAPES` counted as `other` and a line that isn't JSON skipped.
- `unshaped`: the never-run mends that have no line in the file.

It never raises. A unit test calls it with `show` and `listing` stand-ins, with and without the file and with a garbled line. It fails if any count differs.

R13. The retrospective's `autonomy.spurious_stops` gains `never_ran`, with `mends`, `by_role`, `by_shape` (each commonest first, as `_stop_order()` orders) and `unshaped`. The spurious-stops line in `_autonomy_text()` adds `; never ran by role: …; by shape, over <n> citations: …`. The line is added only when the window has a never-run mend. A report from before this change has no `never_ran`, so its line reads as it does today. A test in `tests/test_retro.py` fails on either.

R14. The docs say what the change does:
- `docs/REFERENCE.md`'s `spurious_stops` paragraph names `never_ran` and its parts;
- `docs/RETRO-SCORECARD.md`'s *spurious stops* entry names `runs/never-ran.jsonl`;
- the factory README's table of run files lists `runs/never-ran.jsonl`;
- `evidence.py`'s docstring states R8's reading and R6's shapes.

Checked by `checks.md`'s section *The never-ran record and the chain reading are documented*, one `rg` per file.

## Design

**One judgement, two views (R5).** In `evidence_problems()`, the loop body becomes a private `_judged(root, folder, reply, role)`. It returns one item per problem: `{"text", "never_ran"}`, where `never_ran` is `None` or `{"cited", "shape", "named"}`.
- `evidence_problems()` returns the texts and nothing else, so its callers and its words are unchanged.
- `never_ran_findings()` returns the `never_ran` dicts that aren't `None`.
- The two never-ran branches fill `named` from what they already compute: `[inside[0]["command"]]` for the unsplit branch, and `alike[:3]` for the plain one. So the record names exactly what the refusal names.
- `cited` is the redacted citation, `_shown()` aside.
- Every early return keeps its one problem with `never_ran: None`. That covers `unrecorded`, no record, an unvouched record and no section.

**Shapes (R6).** A pure `_never_ran_shape(calls, key, own, name)` uses only helpers that are already there:
- `_split()` for the parts;
- `_ran_in()` for "ran, whole, as a part, or as the rest of a `cd` home";
- `LEADING_CD_RE` and the `alike` rule.

It runs no process and reads no config, so `evidence.py`'s line with `factory.py` stays as its docstring states. `NEVER_RAN_SHAPES` lives in `factory.py` beside `MEND_CAUSE_NAMES`. `evidence.py` names its shapes as string constants, and a test checks that each is in the tuple.

**The chain reading (R8–R10).** After `lookup()` finds no run, no refusal and no printed line, and only for a citation that:
- isn't led by `! `,
- `_split()` cuts into two or more parts, and
- has every separator after the first `&&`.

Each part goes through `lookup()` and the undoubled retry, as a citation of its own. If any part has no run, the citation falls through to the never-ran branches as before, so R9 holds. Otherwise, each part's problem is said as `` `<chain>`: `<part>`: <words> ``. The words are the part's existing wording (`CITED_RED_RUN`, `CITED_NO_EXIT`, `CITED_PART_RUN`, `CITED_HOOK_REFUSED`, `CITED_REFUSED`), so `mend_causes()` still names each by its marker.

`_ran_in()` gets the same reading, which is what `_copied()` relies on (R10). Like everywhere else in the judge, a part is judged by its latest run, so a green part after a red one clears it, as 263 already allows.

**The record (R1–R4).** In `agent`, next to `causes = mend_causes(...)`: when `mending`, the role is in `evidence.EVIDENCE_ROLES` and `"never-run" in causes`, it reads `findings = evidence.never_ran_findings(root, folder, target, role)` before the session. After the session, in the `if mending:` block that appends `MEND_CAUSES`, it appends one `json.dumps(..., ensure_ascii=False)` line per finding. It opens the file with `encoding="utf-8", newline="\n"`, and `mend` is the exact line written to `MENDED`.

For a landing mend, the problems come from `landing.land_verdict()` as now. `never_ran_findings()` judges the target reply itself, so the two agree. Like `MEND_CAUSES`, the file isn't vouched: nothing in the run reads it, and R4 pins that. It is appended to and never rewritten.

**The prompt (R11).** The behaviour check already says "cite only a command you ran in a shell, written exactly as you ran it". Yet 31 of its 40 refusals were commands it never ran in any form, often a recipe written for the person who reads the evidence at the landing. So the edit gives the recipe somewhere else to go: `## Notes`, with no `$ `, which the judge never reads because `cited_commands()` reads only `## Evidence`. The edit also names the three forms seen: a `cd` line, a script, a pipe added afterwards. The builder's prompt is left alone, because R8 covers its commonest shape.

**The figures (R12, R13).**
- `autonomy_counts()` reads `NEVER_RAN` through `show()`, next to `MEND_CAUSES`. `roles` comes from the `MEND_CAUSES` lines that name `never-run`, so the split by role counts history from 290 on. Only the split by shape starts with this change.
- `_autonomy()` in `scripts/retro.py` adds them up with `Counter`s as it does `causes` and `roles`.
- `_stops_by()` adds the clause.
- `_stop_order()` orders both splits, with the shapes in `NEVER_RAN_SHAPES` order and then by count.

## Contracts touched

- **The evidence check judges a citation only against the session's own record, never the reply's `exit:` lines (244, 292).** R8 still reads only the vouched record's calls, through `lookup()`.

  **Said loudly:** R8 loosens exact-text matching for one shape. A cited `&&` chain that never ran as one call passes when each of its commands ran and passed. The intent's Outcome asks for this ("the check reads what it did run"), and no command that didn't run passes (R9). Still, a builder's chain citation then stands for runs that may have been against different trees. The judge already allows that for separate citations, since it reads each citation's latest run whatever came after. It is your call whether that reading is wanted. To leave it out, drop R8 to R10; R1 to R7 still record the shape as `chain`.
- **A citation the session didn't run is still refused (the intent's Constraint).** R9 pins it.
- **A record is vouched and never edited.** The evidence record isn't touched. `runs/never-ran.jsonl` isn't a verdict input, so it is left unvouched like `runs/mend-causes`, and R4 pins that nothing reads it but the retrospective.
- **The core's copies of a run's records live in `scripts/factory_records.py` alone, pinned (`tests/test_modules.py`).** R7.
- **`evidence.py` runs no process, and reaches only the ledger, `_placeholders()` and `_own_folder()` in `factory.py`.** The classifier is pure. R3 goes through the same two functions the evidence record already uses.
- **No transcript outside the change's records is read.** Every input is the change's own evidence record and reply.
- **Always Tier 2: a file the plugin writes, its meaning changed.** `runs/mend-causes` keeps its format and meaning. The new file and the new retro field are additive.
- **The scripts run on Windows.** The new file is opened with `encoding="utf-8", newline="\n"`, and the new code imports nothing platform-only.
- **Nothing about a project or a workspace.** The test data uses neutral commands (`tests/test_x.py`), and the record holds `<path-to-clone>`, never a home path (R3).
- **REVIEW.md, "A reader of what an agent writes, built for one shape".** R6's and R8's tests use the two shapes this session actually produced, a piped pytest with `2>&1` and a three-command `ruff`/`pytest` chain, plus the `;`, `||`, `|` and `! ` variants in R9. Each refusal still says how to fix it in one try.

## Alternatives rejected

- **Putting the citation on the `runs/mend-causes` line.** `autonomy_counts()` splits each line at its last space, and a command holds spaces and newlines. Changing that line's format would change what an existing record means, which is always Tier 2 and reaches every host's history.
- **The script giving the agent its recorded calls to cite from.** The record is written only after the session ends, so the earliest the calls could reach a session is its mend. That would cut reasks, not the stops M33 counts. A fresh mending session can already cite an earlier run's calls, because the judge reads every run in the record.
- **A `Stop` hook that judges the evidence inside the session.** It would read the session's transcript outside the change's records (the intent's Constraint), and it would add a second factory hook.
- **Looser matching for composed commands:** ignoring a leading `cd`, dropping a trailing `| tail`, matching by prefix. Each one lets a command that never ran as cited pass, against the Constraint.
- **Reading `;`, `||` and `|` citations as their parts.** A later pipe stage reads the earlier stage's output, `||` claims its right side ran only if its left failed, and the builder's prompt already forbids `;`. Only `&&` claims "each of these passed".
- **Working out the shapes in the retrospective from `cited` and `named` alone.** `named` holds only the calls that share the first word, so `pipe` and `chain` can't be told apart from it. The judge has all of the session's calls at refusal time.
- **Removing the check, the subtraction.** It is what keeps a reply's evidence true (292), and the intent rules it out. What this change removes instead is the gap between what an agent ran and what it cites: on the builder's side by reading what it ran, on the behaviour check's side by giving the recipe a place that isn't evidence.
- **Recording every evidence refusal, not just never-ran.** Not asked for. `runs/mend-causes` already counts the other causes.

## Verification

- `./check.sh`: ruff and the format check are clean, pytest is green with the new tests among those collected, and `claude plugin validate --strict` passes.
- `uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py -q -n auto`: green. R5–R10 and R1–R4, R7 fail on a revert of their code.
- `factory.py accept` on `checks.md`: both sections (R11, R14) exit 0.
- Yours to check: across the next window's factory runs, which are paid sessions, read `autonomy.spurious_stops.never_ran` in the next retrospective. Healthy means `by_shape` filled for each never-run mend after this lands (`unshaped` only for older ones), the behaviour check's `unseen` and `cd` falling, and the builder's `chain` near zero. M33's bar is judged from the same line: spurious stops under 0.3 per change, and never ran under a third of them.

