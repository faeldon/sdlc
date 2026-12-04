---
id: 240
slug: spec-failure-metrics
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 240 — The retrospective measures requirement failures, not just spec edits in the person's session · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.

## Requirements

Nits taken in: none

What this spec assumes, each checked in the code:

- A Tier 2 change's own commit (`closed_changes()`'s `sha`) holds `spec.md`, and on a factory
  run `runs/spec-draft.md`, `runs/spec-writer.sessions`, `runs/costs.jsonl`, `decisions.md`,
  `decision.md`, every `decision-<n>.md`, every `build/round-<N>.md` builder report and every
  `build/round-<R>.restart.md`. Close reads them on the branch (`_branch_files()`), and the
  retrospective reads them at that commit (`_records_at()`).
- `write-spec` copies `runs/spec-draft.md` into `spec.md` byte for byte (`cmd_write_spec()`), so
  any difference between the two at landing is drift after the yes.
- `(person, revise)` lines in `decisions.md` (`factory.py`'s `REVISION_RE`) number the person's
  revisions with `R<k>` ids of their own. Those ids are not requirement ids, and neither are
  `(person, restart)` ids (`RESTART_WORDS_RE`).
- The spec-writer's model is recorded only in `runs/costs.jsonl`, on rows whose `role` is
  `spec-writer` (`factory.py agent`). `start`'s `models_at` is printed and never kept.
- A builder report's `- UNTESTABLE: R<n>: <why>` lines stay in `build/round-<N>.md`. The copies in
  `runs/step.md` and `runs/stopped.md` are overwritten or removed, so they are not a record.

R1. `scripts/factory_records.py` holds copies of three pieces of `factory.py` under the same names:
    `REVISION_RE`, `RESTART_RE` and `reconsider_section()`. Each is listed in `RECORD_NAMES`
    (`tests/test_modules.py`). `test_every_shared_name_is_the_factorys` fails if either regex
    differs from the factory's. A new test, `test_reconsider_section_is_the_factorys`, fails if the
    two `reconsider_section()`s give different text for the same decision fixtures (one with the
    section, one without, one where the section is followed by another `## ` heading).

R2. `metrics.requirements(text)` returns a spec's requirements in order, as `{id: text}`, where the
    text has its whitespace collapsed. It reads only the `## Requirements` section, up to the next
    `## ` heading. An item is a line that starts, after an optional list marker and `**`, with
    `R<n>.`, `R<n>:` or `R<n>)`, and its id is `R<n>`. When the section has no such item, each
    top-level `<n>.` item counts instead, with id `R<n>`. An item's text includes the indented lines
    that continue it. `test_requirements_are_read_from_their_section_alone` fails if any of these
    is wrong: a spec with `R1.`…`R19.` gives 19; a spec with `1.`/`2.` items gives `R1`, `R2`; an
    `R5` named in `## Design` is not counted; a spec with no Requirements section gives `{}`.

R3. `factory_records.spec_counts(show, listing)` returns what a run left about its spec, or None
    when the folder has none of `runs/spec-draft.md`, `runs/spec-writer.sessions` and
    `decision.md`. It never raises. Otherwise it returns a dict with:
    - `draft`: the draft's text, or None.
    - `writer`: whether a draft or a spec-writer session exists.
    - `models`: the distinct, sorted models of the `costs.jsonl` rows whose role is `spec-writer`.
    - `revisions`: the `REVISION_RE` lines in `decisions.md` when a draft exists (0 when it has
      none), else None.
    - `untestable`: the distinct `UNTESTABLE_RE` entries across every `build/round-<N>.md`, keyed
      by their leading `R<n>` id, or by their whole text when they have no id.
    - `decisions`: one entry each for `decision.md` and every `decision-<n>.md` (`ARCHIVE_RE`). Each
      entry is `{rel, escalate, said}`, where `said` is the text of its `reasons()` lines plus its
      `reconsider_section()`.
    - `restarts`: the archive each readable restart record names (`RESTART_RE`).

    A decision file whose answer `opening()` can't read has `escalate: False`. None of this reads
    the git history itself: it uses the caller's `show` and `listing`, as `autonomy_counts()`
    does. `test_spec_counts_reads_a_runs_records` fails if any of these fields is wrong on a
    fixture folder. The fixture has two builder reports naming `R7` as untestable (counted once),
    one restart, one archived ESCALATE, one current ESCALATE, two revision lines, and a costs row
    for each of two roles.

R4. `metrics.spec_line(spec, counts, tier)` builds the `Sdlc-Spec` line from the committed
    `spec.md` text and `spec_counts()`' result. It returns None unless `tier` is 2 and `spec` is
    text. The fields come in this order, and every field not listed as always written is left out
    when it can't be known (never written as 0):
    - `requirements=<n>`: `len(requirements(spec))`, 0 included. Always written.
    - `model=<word>`: always written. The `,`-joined `_model_word()` of `counts["models"]`, or
      `unknown` when `counts["writer"]` is set but no model is recorded, or `hand` when `counts`
      is None or `writer` is false.
    - `revisions=<n>`: only when it is not None.
    - `drift=<lines>`: only with a draft. The lines added plus the lines removed in a `difflib`
      line diff of the draft against `spec`.
    - `drift_reqs=<n>`: only with a draft. How many requirement ids were added, removed or had
      their text changed between `requirements(draft)` and `requirements(spec)`.
    - `drift_ids=R<a>,R<b>`: only when `drift_reqs` is more than 0, sorted by number.
    - `untestable=<n>`: only when `counts["decisions"]` isn't empty.
    - `escalations=<n>`: only on a factory run; how many decisions escalate.
    - `escalations_cited=<n>`: only on a factory run. How many escalating decisions have, in
      `said`, an id from the draft's or the spec's requirements, as a whole word
      (`(?<![\w-])R\d+(?![\w-])`).
    - `restarts=<n>` and `restarts_cited=<n>`: only on a factory run. A restart is cited when its
      archive is a cited escalation.

    `test_spec_line_counts_what_failed` fails if a fixture like the host's case (19 requirements,
    `R7` untestable in two runs, both ESCALATE naming `R7`, one restart) doesn't give
    `requirements=19 … untestable=1 escalations=2 escalations_cited=2 restarts=1
    restarts_cited=1`. It also fails if a hand-written spec gives any field but `requirements` and
    `model=hand`. Finally, it fails if a reason naming `D3`, or `R99` when the spec has no `R99`,
    or a `(person, revise)` id in `decisions.md`, counts as cited.

R5. Close's measure step (`measure_change()`'s `finish()`) puts the line on a Tier 2 change's
    `Close` commit, after `Sdlc-Runtime`. It reads `spec.md` and the records from the branch
    through `_branch_files()`, so the line is written whether the change was measured from its
    transcripts or from history alone. A change with `stage: dropped` gets no line. If building the
    line raises, the line is left out and `Sdlc-Coverage` gains ` spec=failed`; close goes on.
    `tests/test_archive.py` gains two tests:
    - `test_close_writes_the_spec_line`, which fails if a Tier 2 fixture's trailers lack the line,
      or if a Tier 1's or a dropped change's have it.
    - `test_a_spec_line_that_fails_never_stops_close`, which makes `spec_counts` raise and fails if
      close refuses or the coverage word is missing.

R6. The line holds numbers and names only. `test_the_spec_line_holds_no_text` gives a draft, a
    reason and a model containing a path, spaces and a sentence. It fails unless every field
    matches `^[a-z_]+=(\d+|[A-Za-z0-9_.,-]+)$`, and unless `drift_ids` holds only `R\d+` ids.

R7. `parse_trailers()` reads the line back as `spec`: numbers as ints, `model` and `drift_ids` as
    text. `Sdlc-Rework`'s `spec_edits` and `spec_lines` keep their meaning and their code: the
    spec edits the transcripts show after design. `test_spec_line_round_trips` fails if a line
    doesn't parse back to the dict it was built from. `test_the_spec_line_leaves_rework_alone`
    fails if adding the line changes any `Sdlc-Rework` field on a fixture whose spec drifted.

R8. The retrospective's `spec` block (`report_figures()`, and `retro()`'s `spec` key) takes each
    closed Tier 2 change in the window from its `Sdlc-Spec` (`source: trailer`). For a change with
    no line, it works the figures out from the change's own commit with the same `spec_counts()`
    and `spec_line()`, then `parse_trailers()` (`source: history`). It never writes 0 for a change
    it can't read. A change whose commit holds no `spec.md` is counted under `missing_because` as
    `no spec.md`. `test_history_gives_what_close_would_have` fails if, on one fixture change, the
    figures from history differ from the trailer close writes.

R9. The `spec` block groups changes by tier, by requirement-count band (`0`, `1-5`, `6-10`,
    `11-20`, `21+`) and by `model`. Each group gives its `n`, and each figure its own `n` (the
    changes in the group that recorded that field) with a share or median that is null when that
    `n` is 0:
    - `revised`: share with `revisions` above 0.
    - `drifted`: share with `drift` above 0.
    - `drift_median`
    - `untestable`: share with `untestable` above 0.
    - `escalated`: share with `escalations_cited` above 0.
    - `restarted`: share with `restarts_cited` above 0.

    The block also gives `where`, counting changes that failed at each point: `at_yes`
    (`revisions` above 0), `in_build` (`untestable`, `escalations_cited` or `restarts_cited` above
    0) and `after_yes` (`drift` above 0). Each change's own row appears only with `--metrics`
    (`_lean_out()`); the groups always appear. `test_spec_figures_by_group` fails on a mixed
    window if a share, an `n` or a null is wrong, or if a change counts under a field it didn't
    record.

R10. The report's Quality section (`render_report()`'s `quality` parts) gains a *Specs*
     paragraph. It shows `where`, a table by model and a table by band, and a coverage line saying
     how many Tier 2 changes it rests on, how many came from history, and why the rest are missing.
     With no Tier 2 change in the window it reads "Not measured: no Tier 2 change closed". No
     template changes. `test_the_report_shows_spec_figures` fails if the paragraph is missing from
     a scored report, or if the no-Tier-2 sentence is missing.

R11. The docs say what the code now does:
     - `scripts/metrics.py`'s docstring gains the `Sdlc-Spec` paragraph and says `spec_edits`
       counts only the edits the transcripts show.
     - `docs/REFERENCE.md` gains the line in *Metrics* and the `spec` block in *Retrospectives*.
     - `docs/FEATURES.md` gains an `Sdlc-Spec` entry. `test_every_fixed_term_has_an_entry` fails
       without it.

## Design

**Where each piece lives.**

| Piece | Module | Why there |
|---|---|---|
| `REVISION_RE`, `RESTART_RE`, `reconsider_section()`, `spec_counts()` | `factory_records.py` | It is the one place core names or parses a factory record (`tests/test_modules.py`). |
| `requirements()`, `spec_line()` | `metrics.py` | They are pure, and they read `spec.md`, core's own artifact, plus whatever `spec_counts()` hands them. |
| The call at close | `closing.py` | It sits in `finish()` beside the runtime line, with the same try/except and coverage word. |
| `spec_view()` and `_spec_text()` | `retro.py` | `spec_view()` builds the block and `_spec_text()` the paragraph. |

`metrics.py` never spells a record's path. It gets the draft as text from `spec_counts()`.

**At close.** `finish()` already has `tier`, `text` (the intent) and `_branch_files(main, branch,
folder)`. Close then does three steps:

1. When `tier == 2` and the intent's `stage` isn't `dropped`, it calls
   `sdlc.factory_records.spec_counts(show, listing)`.
2. It reads `spec.md` with `show("spec.md")` and calls `sdlc.metrics.spec_line(spec, counts,
   tier)`.
3. It appends the result to `tail`.

If any step raises, close adds ` spec=failed` to `summary["coverage"]` and writes no line, as the
runtime line does. Because the line reads git alone, the `from_history()` path (no transcripts)
writes it too.

**Drift.** `difflib.unified_diff(draft.splitlines(), spec.splitlines(), lineterm="")` gives the
line count: the `+`/`-` lines, not counting the two file-header lines. Requirement drift compares
`requirements(draft)` with `requirements(spec)` by id. Because `write-spec` copies byte for byte, a
clean run reads `drift=0 drift_reqs=0`. Drift is landed against approved, so it can't say whether
an edit came in the build or at landing. The retrospective calls it `after_yes` and claims nothing
finer.

**A requirement cited.** The whole-word `R<n>` match runs only over a decision file's
`- ESCALATED: gate|look:` lines (`reasons()`, which already skips `D<n>` lines) and its
`## Reconsider the approach` section. Only ids in the draft's or the spec's requirement set count,
so a stray `R99` or a ledger id is never a citation. `decisions.md` is never read for citations,
because its `R<k>` ids are revisions and restart words.

**Untestable.** Two runs that both mark `R7` count as one requirement (`untestable=1`). The two
runs show up as `restarts=1` and `escalations=2`, which is the case the intent's Problem describes.

**The model.** The model comes from `costs.jsonl` rows with `role == "spec-writer"`. When several
models ran (a rerun on another model), they are joined with `,` and the group is named by the
whole string. When there is no draft and no spec-writer session, the model is `hand`: the spec was
written with `/sdlc:spec`, even if the factory built the change afterwards. When a draft or session
exists but no row names a model, the model is `unknown`, which covers older runs.

**At the retrospective.** `spec_view(home, changes)` goes over the window's Tier 2 changes:
- `rec["metrics"]["spec"]` when the `Close` commit has one;
- else `parse_trailers(spec_line(show("spec.md"), spec_counts(show, listing), 2))` with
  `_records_at(home, rec)`;
- else, with no `spec.md`, the change goes under `missing_because`.

It is read-only and uses git reads alone, like `_autonomy()`. A change's own rows go through
`_lean_out()`, as other per-change numbers do. `hosts_figures()` is untouched: `_host_safe()` lets
through only the trailers it names, so `spec` never leaves a host and never mixes with another
repo's figures.

### Boundaries

- **Always:** a Tier 2 `Close` commit gets the line, or ` spec=failed` on its coverage. A figure
  that can't be known is left out.
- **Ask first:** any change to `Sdlc-Rework`'s fields, the retro template, `defaults/` or
  `templates/`. None is planned.
- **Never:** a sentence, path or requirement's text in a trailer; a refused close; a read of a
  transcript or of `factory.py` from the retrospective; a new config key.

## Contracts touched

- **Metrics trailers are a contract: extend them, never redefine them (`metrics.py`'s
  docstring).** This change adds one line and redefines nothing. `spec_edits` and `spec_lines`
  keep their code and meaning; the docstring only says plainly that they cover what the
  transcripts show. R7 pins this.
- **Measuring never refuses.** The new step sits inside `finish()`'s pattern: one try/except, a
  coverage word, no line (R5).
- **Numbers and names only in trailers.** Values are ints, `_model_word()` words, `hand`,
  `unknown` or `R<n>` ids (R6). Spec text and reasons are read only to count.
- **Modules loaded by path, and `factory_records.py` and `metrics.py` stay pure.** Neither gains
  a subprocess, an import of `sdlc.py` or one of `factory.py`. Git reads come in through the
  caller's `show` and `listing`. New copies of factory parsing live in `factory_records.py` alone
  and are pinned (R1). `retro.py` and `closing.py` reach them through `sdlc.factory_records` and
  `sdlc.metrics`.
- **Retrospectives are read-only, from history.** `spec_view()` uses git reads alone; it runs no
  host command and reads no transcript.
- **Hosts are never pooled.** `hosts_figures()` and `_host_safe()` are untouched, and the new
  figures never pass them.
- **`[review] sensitive`.** `scripts/closing.py` is on the list, so ship's deep review applies.
  The edit there is limited to `finish()`.
- **The scripts run on Windows.** `difflib` and regex only; no new `subprocess`, `open()` or
  `write_text`.
- **Fixed terms have feature-map entries (`tests/test_feature_map.py`).** `Sdlc-Spec` gets one
  (R11).
- **Release.** No config key, template heading or `RETIRED_KEYS` entry, so nothing is `breaking`.
  A host's old `Close` commits read as before; they just have no `spec`, and the retrospective
  fills it from history (R8).

## Alternatives rejected

- **Make `spec_edits` count agent sessions and landings too.** This would change what every
  existing `Close` commit's figure means, against the constraint. It would also depend on
  transcripts, which another machine doesn't have. Drift from git is exact everywhere.
- **Count edits to `spec.md` in agent transcripts instead of diffing.** This is the same
  transcript dependency, and it measures effort, not divergence from what the person approved.
- **Record a hash of `spec.md` when `/sdlc:spec` ends, so hand specs get drift.** This needs a new
  write in a skill's flow, with its own WAIT question, and it is beyond what the intent's
  Affected lists. It is left to the person (open questions).
- **Read untestable requirements from `runs/step.md` or `runs/stopped.md`.** Both are overwritten
  or removed as the run goes on. The builder reports are what history keeps.
- **Count a decision as citing a requirement when its run had any `UNTESTABLE` line.** That counts
  a run stopped for a stuck review as a spec failure. An `R<n>` the approver actually names is
  evidence.
- **Read `R<n>` mentions anywhere in `decisions.md`.** Revision and restart ids share the `R<k>`
  form there and would be counted as requirements.
- **Take the model from `start`'s `models_at`.** It is printed, never kept, so history can't
  answer it.
- **Only compute figures at retro time, with no trailer.** The intent asks for the trailer, and
  the line keeps close's reading for any reader of `Sdlc-*` trailers without a factory-records
  reader. R8's equality test keeps the two from drifting.
- **Split drift into build and landing.** No record holds `spec.md` between the build and the
  landing. Adding one is a factory change the intent didn't ask for.

## Verification

- `uv run --group dev pytest -q tests/test_metrics.py tests/test_modules.py tests/test_archive.py
  tests/test_retro.py tests/test_feature_map.py -n auto`: every test named in R1–R11 passes, and
  so do the existing `Sdlc-Rework`, `Sdlc-Runtime` and `test_every_shared_name_is_the_factorys`
  tests, unchanged.
- `uv run --group dev pytest -q -m portable`: passes. No new platform-specific code.
- `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` all
  green.
- `uv run --quiet --script scripts/sdlc.py retro`, run from this change's worktree against the
  base branch's history, writes nothing. Its JSON has a `spec` block in which:
  - the past Tier 2 factory changes appear with `source: history`;
  - their `model` is a model word, not `hand`;
  - at least one of them shows `drift` above 0 (the intent's 15-line case);
  - hand-specced changes count under `model: hand`, with `drifted.n` excluding them.
- `uv run --quiet --script scripts/sdlc.py retro --report` shows the *Specs* paragraph under
  Quality.

