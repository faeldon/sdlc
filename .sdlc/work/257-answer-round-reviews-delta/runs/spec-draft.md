---
id: 257
slug: answer-round-reviews-delta
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 257 — answer round reviews delta · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

A round's *delta* below is `run_state.reworked(folder, N)`: the paths whose hash differs between
`build/round-<N>.files` and `build/round-<N-1>.files`. An *answer round* is round `N` whose report
`build/round-<N>.md` only `agent --task decided` ever wrote.

R1. `agent --task decided` that creates `build/round-<N>.md` (the target didn't exist, so `append`
   is false) then writes `build/round-<N>.answered.md`: one `ANSWERED: <id>` line, then
   `REPORT: <hash>`, where the hash is `_record_digest()` of the report as just written. Before
   writing, it vouches for the record through `_vouch()`. A test in `tests/test_factory_agent.py`,
   using a stand-in `_claude()`, fails if the record is missing, names another id, holds another
   hash, or `vouched()` is false for it.
R2. A second `decided` that appends to round `N`, where `N`'s answered record is vouched and its
   `REPORT:` hash matches the report before the append, rewrites the record (vouched again). The
   new record holds both `ANSWERED:` lines and the new report's hash. A `decided` that appends to
   a report with no such record writes no record: say a builder's own unreviewed round, or a round
   a rework wrote. Tests in `tests/test_factory_agent.py` fail on either case going the other way.
R3. When round `N` passes every rule in R4, `verdicts` for `review` round `N` gives a narrowed
   `missing`. It keeps, in the run's own order, those of `run["reviewers"]` that are:
   - `code`, `test` or `behaviour`;
   - `docs`, when `docs_review(docs, [], delta, root)` holds;
   - `ui` or `ux`, when the run's `[ui]` joins (`run["ui"]`) and `risk_paths(delta, ui.paths)` is
     non-empty.

   `security` is never in a narrowed list. A test in `tests/test_factory_loop.py` (a decided round
   whose delta is one non-sensitive path, in a full run) fails if `missing` holds `security` or
   lacks `code`, `test` or `behaviour`.
R4. Round `N` reviews with the run's full `reviewers`, as today, whenever any of these holds. Each
   has its own test in `tests/test_factory_loop.py`, and each test asserts the full list and the
   `why` named here:
   - The answered record is missing, isn't vouched, or its `REPORT:` hash differs from the report
     as it stands, for example after a gate `fix` or a builder mend appended to it. Why: `round N's
     report holds work besides the answer`.
   - Snapshot `N` or `N-1` is missing (`reworked()` is None). Why: `no snapshot to read round N's
     delta from`.
   - Round `N-1` isn't in `state["rounds"]`, isn't `complete`, is before the run's `first`, holds a
     `CHANGES` verdict it never arbitrated, or its `verified.md` keeps a change. Why: `round N-1
     isn't a settled round of this run`, or `round N-1 kept changes no rework made`.
   - The delta touches a path in the base branch's `[review] sensitive` (`risk_paths()`). The test
     asserts `security` is back in `missing`. Why: `the delta touches sensitive path(s) <paths>`.
   - The delta holds more than `ANSWER_DELTA_PATHS` (5) paths. Why: `the delta changes <k> paths,
     past 5`.
   - The narrowed list would be empty. Why: `no reviewer of this run is one an answer's delta calls
     for`.
R5. A round with other new work keeps the full list. In the test, a rework writes round `N`, then a
   `decided` appends to it. `verdicts` names every one of the run's reviewers as `missing`. A test
   in `tests/test_factory_loop.py` fails otherwise.
R6. A restart's round (`build/round-<R>.restart.md`, with or without `WORDS:`) always reviews with
   the full list, and never gets an answered record, since its report comes from `--task build`. A
   test in `tests/test_factory_loop.py` fails if a restart round's `missing` is narrowed.
R7. A narrowed round is `complete` (in `_rounds_at_depth()`) once every reviewer of its narrowed
   list has filed. With all verdicts `PASS`, `verdicts` then names `approve`. With a `CHANGES`
   verdict, it names `arbitrate`. In neither case does it name `review` with the dropped reviewers
   as `missing`. A test in `tests/test_factory_loop.py` fails otherwise. If a rule flips later (say
   the base branch's sensitive list grows to cover the delta), the round reads incomplete again,
   and the reviewers it lacks are asked. A second test pins this.
R8. `verdicts`' output gains `answered`:
   - When the step is `review` and round `round` has an answered record file, it is
     `{"round", "narrowed", "why", "decisions", "delta", "reviewers"}`:
     - `decisions` holds the `ANSWERED:` ids;
     - `delta` holds the delta's paths, or null with no snapshot;
     - `reviewers` is the list the round is judged against.
   - It is null at every other step and for a round with no record.
   - A narrowed reading's `why` is `round N's only new work is the answer to <ids>, on <k> path(s)`.

   Tests in `tests/test_factory_loop.py` assert the narrowed shape, the null case, and each R4 `why`.
R9. The run's depth is untouched. Two readings of the same change are compared, one with the
   answered record and one without it. `depth`, the run-level `why`, `reviewers`, `sensitive`,
   `limit` and `first` must be equal in both. A test in `tests/test_factory_depth.py` fails
   otherwise.
R10. The `review` prompt for a narrowed round:
   - holds the new `answered` part, filled with: the round; the round before it; each decision as
     `<id>: <answer>` from the ledger (`read_ledger()`), joined by `; `; the delta's paths (or
     `nothing`); and `settled`;
   - doesn't hold the `reworked` part.

   A round reviewed in full gets the same prompt as today. A test in `tests/test_factory_agent.py`
   checks both prompts through a stand-in `_claude()` that captures `argv`. Another test fails if
   `agent --task review --role security` isn't refused for a narrowed round, through the existing
   `isn't among round N's missing reviewers` refusal.
R11. `plugins/factory/prompts/review.md` holds an `## answered` part whose placeholders are exactly
   `PROMPT_PARTS["review"]["answered"]`, that is `round before answers delta settled`. The part
   tells the reviewer its review covers what the answer changed. It doesn't tell the reviewer to
   run `checks.md`. `_prompt_file("review")` loads it without refusal (the existing prompt-file
   tests), and `test_no_agent_but_the_builder_runs_checks` stays green.
R12. `RECORD_GLOBS` includes `build/round-*.answered.md`, so `landing.forged_records()` names an
   answered record the script didn't write. A test in `tests/test_evidence_record.py` (beside the
   existing `RECORD_GLOBS` assertion) fails otherwise.
R13. `plugins/factory/README.md` describes the answered round in its round and depth text: the
   record, when a round narrows, the fixed reviewer rule, and each return to the full list.
   `cmd_verdicts`' docstring names `answered`. A test in `tests/test_factory_loop.py` fails if the
   README doesn't name `round-<N>.answered.md` and `ANSWER_DELTA_PATHS`.
R14. `./check.sh` passes: ruff, the format check, the whole suite (`tests/test_modules.py`'s
   placement rule included) and `claude plugin validate --strict`.

## Design

**What the script reads, and nothing else.** Whether a round is an answer round comes from four
things:
- a record only the script writes (`build/round-<N>.answered.md`, vouched by the records ledger
  like a gate record);
- the two snapshots `reworked()` already compares;
- the review rounds `read_rounds()` already reads;
- the base branch's `[review] sensitive` and `[ui]` / `[docs]` lists, which `depth()`,
  `ui_review()` and `reviewed_docs()` already resolve.

No agent decides any of it. The builder's reply text can't forge it: the record is a separate file
whose hash must be in the ledger in the git common dir, and a builder that edits it in the
worktree only makes it unvouched, which reads as the full list (R4).

**Writing the record (`cmd_agent`, task `decided`).** `_task_prompt()` already decides
`append = target.is_file() and built == reviewed + 1`. After the reply is written to the target:
- With `append` false (the file was created), write the record with this one id.
- With `append` true, and the existing record both `vouched()` and matching the report's hash
  before the append, rewrite it with the new id added.
- Otherwise write nothing.

The script reads the report's hash before the append, so `cmd_agent` takes it just before
`target.write_text`. The record is written through a new helper `answered_path(folder, n)` and a
writer that calls `_vouch()` first, then `write_text(..., newline="\n")`, as the gate record does.
If `_vouch()` raises OSError, no record is written, the round reads full, and the reply still
stands. A failed session writes neither reply nor record, as today.

Record shape, read by `read_answered(folder, n)`, which returns `{"decisions": [...], "report":
hash}` or None when the record is missing or won't parse:

    ANSWERED: D3
    ANSWERED: D4
    REPORT: <sha256 hex>

**Reading it: `answer_round()` in `factory.py`, beside `depth()`.** It takes the root, folder,
config, the run (from `depth()` plus `ui`/`docs`), the rounds, round `n` and the run's `first`.
It returns `{"round", "narrowed", "why", "decisions", "delta", "reviewers"}`, or None when round
`n` has no `round-<n>.answered.md` file at all. It checks the R4 rules in R4's order, and the first
that holds sets `why` and the full list. Otherwise it builds the R3 list.
- **The delta** is `reworked(folder, n)`. That function lives in `run_state.py`, and
  `factory.py` reaches it as `run_state.reworked`. It is now called from `factory.py` too, so
  under `tests/test_modules.py`'s rule it moves to `factory.py`, and `run_state` calls it as
  `factory.reworked` (`out["reworked"]` unchanged). This is the one move the change makes between
  the two files.
- **The sensitive test** reuses `run["sensitive"]`'s source: `risk_paths(delta,
  _sensitive(root, base))`.
- **The docs test** reuses `docs_review()` with `rounds=[]`. Rule (d), "an earlier round ran it",
  is about the run, not the delta, so it doesn't apply here.
- **The UI test** reuses `risk_paths(delta, cfg["ui"]["paths"])` under `run["ui"]`.
- **The size bound** is a new constant `ANSWER_DELTA_PATHS = 5`, beside `GATE_FIXES`.

**Where it plugs in.**
- `_rounds_at_depth()` computes `answer_round()` for every round that has a record and for
  `build_round(folder)`. It keeps them in `run["answered"]` (round → reading), and sets each
  review round's `complete` against its reading's `reviewers` when narrowed, else against the run's
  `reviewers` as now (R7). The landing's readers of `complete` (`resolution_signals()`,
  `land_verdicts()`'s `run["reviewers"]`) then see a narrowed round as complete with its own list.
  `land_verdicts()` keeps the run's full list for a landing review, so a landing never narrows.
  `landing.py` itself isn't edited.
- `loop_state()` makes its only change in the two `review` branches. Where it now sets
  `missing = list(run["reviewers"])` (unreviewed) or `[r for r in run["reviewers"] if r not in
  last["reviews"]]` (incomplete), it uses the round's reading's `reviewers` when one exists. It sets
  `out["answered"]` to that reading at a `review` step, else None. The `rework`/`exhausted` rule
  and the `UNTESTABLE`/`PERSON` lines, which change 250 edits, aren't touched.
- `_task_prompt()`'s `review` branch: when `state["answered"]` is narrowed, it adds the `answered`
  part (R10) in place of `reworked` and `raise-again`. In a narrowed round, round `N-1` kept no
  change, so there's nothing to raise again. `handed` and `earlier` stay as they are.
- `PROMPT_PARTS["review"]` gains `"answered": "round before answers delta settled"`, and
  `prompts/review.md` the part. Its text is one line: "Round ${round}'s only new work is the
  answer to ${answers}. It changed, since round ${before}, the last reviewed: ${delta}. Your review
  covers what that answer changed: read those paths, and the change only as far as they reach.
  Settled, never raise again: ${settled}."
- `cmd_verdicts`' docstring names `answered`. `step_text()` and `runs/step.md` aren't changed, so
  `scripts/factory_records.py` and its pins aren't touched.

**Edge cases.**
- An answer that changed no file has an empty delta, and still narrows. Its reviewers are
  code/test/behaviour (docs only if `docs_review` says so on `[]`, which it doesn't), told the
  delta is `nothing`.
- Several answers in one dialog append in turn, and the record collects each id (R2).
- An answer whose round then goes red at the gate gets a `fix` appended. The report's hash changes,
  so the round reviews in full (R4). That is conservative on purpose.
- An autopilot answer (`answer --by autopilot` then `decided`) is read exactly like a person's.
  The script, not the answerer, decides the narrowing.
- `upgrade` never runs `decided`, and `move` runs it after its fixed `spec.md` edit, which is in
  the change folder and so outside every delta.
- A restart round is written by `--task build`, so it never has a record (R6).

## Contracts touched

- **`verdicts` decides from the rounds alone** (`run_state.py`'s docstring). The new input is a
  round file under `build/`, read only while the records ledger vouches for it, exactly as gate
  records already are. Beyond that, the reading uses only the snapshots, `reviews/`, the ledger
  and the base branch's config, all of which it reads today. No new state file, no clock, no agent
  judgement.
- **The depth never lightens across a run** (`depth()`). `depth()` isn't edited, and its
  `depth`/`why`/`reviewers`/`rounds` are computed before and apart from `answer_round()` (R9). A
  narrowed round can't make a full run look light either: its reviews still hold `test` or
  `behaviour`, which `depth()`'s `beyond` counts, and the run's depth comes from the whole diff's
  sensitive hit anyway. Only one round's `missing` and prompt narrow, and the round count and
  `limit` don't change.
- **`[review] sensitive` is matched by the script** (`risk_paths()`). The delta is matched by the
  same function against the same base-branch list. A hit brings back the full list, security
  included. No reviewer or builder says whether a path is sensitive. "Trust boundary" means the
  sensitive list itself, so no new config key, and `RETIRED_KEYS`/`CONFIG_KEYS` don't change.
- **Agents that judge have no Write; no agent but the builder runs `checks.md`.** No agent file
  changes. The new prompt part only reads, and never names `checks.md`.
- **Records the ledger vouches for.** The new record joins `RECORD_GLOBS`. It is written after
  `_vouch()` succeeds, never before, so a record the ledger doesn't hold is never one. `landing.py`
  (a `[review] sensitive` path) isn't edited. It picks up the new glob through
  `factory.RECORD_GLOBS`.
- **`tests/test_modules.py`'s placement rule.** `reworked()` moves to `factory.py` because
  `factory.py` now calls it. `answer_round()` lives in `factory.py` because `_rounds_at_depth()`,
  which `landing.py` calls too, calls it.
- **Change 250** edits `loop_state()`'s rework/exhausted rule and the `UNTESTABLE`/`PERSON` lines.
  This change touches only the two `review` branches' `missing` and the new `answered` key, so the
  two merge as separate hunks.
- **Windows.** The record is written with `newline="\n"`, and its hash is `_record_digest()`,
  which reads CRLF as LF.
- **Cost figures and records** keep their shape. A narrowed round simply has fewer review rows in
  `costs.jsonl`, each with its usual `purpose`, `task` and `round`.

## Alternatives rejected

- **Telling a decided round from `runs/costs.jsonl`'s `task: decided` rows.** That is a state file
  `verdicts` must not read, and its rows are figures, not records the ledger vouches for.
- **A header line (`Decided: D3`) in the round report itself, as `Judged:` heads land-checks.**
  The builder writes the report's text, so a rework reply could open with the line and narrow its
  own review.
- **Marking the round from `decisions.md` alone** ("a line ticked since the last reviewed round").
  It can't tell a round the answer alone wrote from a rework's round that a later answer appended
  to, which the intent requires to review in full.
- **Narrowing a restart's round with its words.** A restart is a fresh builder rebuilding after an
  ESCALATE, possibly on a new approach. Its delta against the last reviewed round has no bound, so
  it never meets "only the answer's work".
- **Keeping narrowing across a gate `fix`.** Allowing it would mean tracking each appended part of
  the report. The intent's rule is "doubt means the full list", and a fix is the builder's own new
  work.
- **A map from path kinds to roles for `test`** (tests/ → test). Like any change, an answer can
  change what the tests must show, and the factory has no test-path setting. `test`, `code` and
  `behaviour` always review a narrowed round.
- **Choosing a round's reviewers from those who last reviewed its paths.** Reviews don't record
  the paths they read, so this would be the script guessing.
- **A config key for the size bound or the trust boundary.** The intent asked for no new key, and
  a fixed constant keeps `drift`, `CONFIG_KEYS` and setup untouched.
- **Lighter `depth()` for the round, or fewer rounds.** That breaks "a run never lightens". The
  change narrows who reviews one round and what they're told, never the run's depth.

## Verification

Commands, from the worktree:

    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_modules.py
    ./check.sh

Healthy output: every test passes, and `./check.sh` ends with ruff clean, no reformat needed, the
suite green and `claude plugin validate --strict` passing.

Checks only a person runs (paid, not unattended):

- A real factory run in which a reviewer raises a blocking decision and the person answers it. The
  next `verdicts` shows `answered.narrowed: true` with `security` absent from `missing`. The round
  after costs fewer review rows in `runs/costs.jsonl` than the round before. The reviewers' replies
  speak to the answer's paths.
- The same run with an answer that edits a `[review] sensitive` path. `answered.narrowed` is false,
  its `why` names the path, and every reviewer runs.
```

---

Open questions resolved:
- **How the script tells a round's only new work was an answer:** from a vouched record,
  `build/round-<N>.answered.md`. `agent --task decided` writes it only when it creates the round's
  report, or appends to a report it alone wrote. The record carries the report's hash, so any
  other write (a rework, a gate `fix`, a mend) reads as other work. That is the "marked by the
  script" candidate, made forgery-proof by the records ledger, as `RECORD_GLOBS` already is for
  gate records.
- **Which reviewers a delta calls for:** a fixed rule, read from the code:
  - `code`, `test` and `behaviour` always;
  - `docs` by `docs_review()` on the delta;
  - `ui`/`ux` by `[ui] paths` on the delta;
  - `security` never in a narrowed round. It returns only when the full list returns.
- **What counts as a trust-boundary path:** `[review] sensitive` alone, with no new key.
- **When the full list returns:**
  - a sensitive hit;
  - more than `ANSWER_DELTA_PATHS` (5) paths;
  - a kept change still open in round `N-1`, or `N-1` unsettled or outside this run;
  - a missing snapshot;
  - an unvouched or stale record;
  - an empty narrowed list.
- **Whether a restart narrows:** no. A restart is a fresh builder's rebuild, so its round always
  reviews in full. Only the `decided` step narrows. This drops the restart half of the intent's
  first Outcome bullet, and R6 pins it.

Left for the person:
- **The size bound.** 5 paths is a fixed constant, a judgement call with no data behind it. Raising
  it narrows more answer rounds. Lowering it sends more of them to the full list. Making it a key
  would add config surface the intent didn't ask for.
- **Whether a gate `fix` after an answer should keep the narrowing.** This spec chooses the full
  list. Keeping the narrowing would save more on answers that go red at the gate, at the cost of
  tracking the report's parts.
