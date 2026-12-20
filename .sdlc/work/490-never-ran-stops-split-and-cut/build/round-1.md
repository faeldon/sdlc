I've built all of it, R1 to R14, and the full gate passed: 7424 passed, 69 skipped, ruff clean, `claude plugin validate --strict` passed. Nothing is committed; the work is in the worktree. This reply replaces the last one: its retro and modules test run was cited from a piped call, so I ran it again on its own (9 passed).

## What was built

- **One judgement, two views (R5, R6).** The judge in `evidence.py` now produces each problem once. `evidence_problems()` returns the same words as before, and a new `never_ran_findings()` returns, for each citation refused as never ran, the citation, the calls the refusal names and its shape. Every existing test in `test_evidence_record.py` passes unchanged. A file read cited and a copied reply's refusal get no finding.
- **The `&&` chain reading (R8–R10).** A citation joined by `&&` alone, not led by `! `, whose commands each ran, is now judged as those commands. Each command's problem is named against the chain, and the chain passes when each command does. Chains joined by `;` or `||`, piped chains, `! `-led ones and chains with any unrun command are still refused.
  - **A fix the gate caught:** the first version split a leading `cd <home>` off as an ordinary command, which slipped past the existing rule for `cd` home. Now a chain led by `cd` home judges its commands as run at home, and a chain holding any other `cd`, `pushd` or `popd` is never read as its commands.
- **The record (R1–R4).** When `agent` runs a mend whose causes include `never-run`, it reads the findings before the session writes over the reply. It then appends one JSON line per finding to `runs/never-ran.jsonl`, next to its `runs/mend-causes` line. The citation and calls are written the way the evidence record writes them: the checkout path as `<path-to-clone>` and secrets and host `redact` matches as `<redacted>`.
- **The figures (R7, R12, R13).** The core keeps copies of `NEVER_RAN` and `NEVER_RAN_SHAPES`, pinned by the shared-names test. `autonomy_counts()` gains `never_ran` (by role, by shape, and `unshaped`). The retrospective sums it into `spurious_stops.never_ran` and adds the never-ran part of the spurious-stops line only when the window has a never-run mend.
- **The prompt and the docs (R11, R14).** The behaviour check's `## Evidence` paragraph now has the three rules, and REFERENCE.md, RETRO-SCORECARD.md, the factory README's table and `evidence.py`'s docstring describe the change. `checks.md` holds both acceptance checks, and both pass. I switched the second check from `rg` to `grep` because `rg` isn't on `sh`'s path.

## Tests added

- **R1:** `test_a_never_ran_mend_records_each_refused_citation` checks every field of the line for a behaviour mend with the piped-pytest example. Shape `pipe`.
- **R2:** `test_only_a_never_ran_refusal_is_recorded` checks that a red-run-only mend writes no line, and that file-read and copied refusals have no finding.
- **R3:** `test_the_never_ran_record_is_written_as_the_evidence_record_is` checks that no token, host-redact match, checkout path or bare folder number reaches the file.
- **R4:** `test_the_never_ran_record_decides_nothing` writes the file absent, garbled and present and finds `verdicts`, `land-verdicts`, `status --json` and the board unchanged. It also checks there is one writer in the factory and one reader in the core.
  - It leaves out the board's clock and its list of the folder's file names, which change for any new file.
- **R5:** `test_a_never_ran_finding_agrees_with_its_problem`.
- **R6:** `test_a_never_ran_citation_has_its_shape` (10 cases, including the piped pytest as `pipe` and the `;` chain as `chain`), and `test_the_shapes_are_the_factory_s`.
- **R7:** the asserted set in `test_every_shared_name_is_the_factorys`.
- **R8:** `test_an_and_chain_is_read_as_its_commands`.
- **R9:** `test_other_chains_still_never_ran` (7 cases).
- **R10:** `test_a_copied_reply_s_chain_counts_as_run`.
- **R12:** `test_autonomy_counts_split_never_ran`.
- **R13:** `test_retro_autonomy_splits_never_ran` and `test_autonomy_text_names_never_ran`.

Each new test failed for the expected reason before its code existed. R9's tests pass both before and after, because they guard what must stay refused.

Existing tests I changed:
- The exact `spurious_stops` comparison in `test_retro_autonomy_counts_auto_landed_from_the_change_commit` now includes `never_ran`.
- `EVIDENCE_NAMES` in `test_modules.py` lists the new `evidence.py` names.
- The new evidence tests that go through the existing `_judged` and `_replied` helpers are not marked `portable`, because those helpers write without `newline=` and I left them alone.

## plan.md and notes.md

`plan.md` now also describes the nested `found()` helper, `_ran_as_cited()`, the `cd` and `MOVES` handling in `_and_chain()`, the name `never_ran_line()`, `_never_ran()` in the core, and R4 as a sibling test rather than an extension of the old one.

`notes.md` has one open item, the finding below.

## Raised

- FINDING: The judge reads a reply through `_placeholders()` but the evidence record is written through `_own_folder()` first. So a citation of the change's own folder by its bare number, `ls .sdlc/work/NNN/build`, is read as `work/<NNN>/…` while the record holds `work/NNN-slug/…`, and a citation of exactly what ran is refused as never ran. Reading the reply through `_own_folder()` first would fix it. It changes what the judge matches, so it is in `notes.md`, not this change.
- DECISION: [default: spec] Count only the mends `causes` already counts (build and landing mends, not a reask's line) in `never_ran`'s roles, shapes and `unshaped`? Going ahead with that unless told otherwise.
  - OPTION: counted mends only — matches `causes` and `roles`, so `mends` and `by_shape` cover the same stops; a reask's refused citations go uncounted
  - OPTION: every line in the file — no citation left out; `by_shape` then covers stops that `mends` doesn't
  - WHY: `autonomy_counts()` already says "a reask counts in neither", and R12 reads its never-run mends from those lines
- DECISION: [default: spec] Write `by shape, over 0 citations: none` when every never-run mend is unshaped? Going ahead unless told otherwise.
  - OPTION: `none` — R13's clause shape holds, and the line still reads
  - OPTION: drop the shape clause when it is empty — shorter, but the line's shape depends on the data
  - WHY: R13 gives the clause's form and adds it whenever the window has a never-run mend

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 490
$ uv run --quiet --script scripts/sdlc.py accept 490
$ uv run --group dev ruff format --check tests/ && uv run --group dev ruff check tests/ && uv run --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py tests/test_windows.py tests/test_factory_agent.py -k "line_between or forbidden or helpers_name_their_encoding or never_ran or named_code_lives or shared_name"
$ uv run --group dev pytest -q tests/test_retro.py tests/test_modules.py -k "never_ran or shared_name_is or auto_landed_from_the_change or read_each_mend_cause or stops_by_cause"
```
