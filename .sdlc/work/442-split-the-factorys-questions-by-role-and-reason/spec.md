---
id: 442
slug: split-the-factorys-questions-by-role-and-reason
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 442 — Split the factory's questions by role and reason · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-18-8

Assumptions checked in the code, this checkout:

- `RAISED_RE` (`plugins/factory/scripts/factory.py`) is the only reader of an agent's `- DECISION: [blocking|default]` line. It is used in `raised_decisions()`, and in `raised_findings()` as a boundary.
- `LEDGER_RE` has a copy in `scripts/factory_records.py`, pinned by `tests/test_modules.py` (`RECORD_NAMES`).
- A ledger line's alternatives are the indented `- OPTION:`/`- WHY:` run under it. `sub_lines()` reads that run and stops at the first other line, and no `LEDGER_RE` matches an indented line.
- Every `D` line's source is `<role> round <N>`: `_reply_sources()` writes `builder round N` and `<reviewer> round N`, and `cmd_decisions()` writes `approver round R` for a look.
- `autonomy_counts()` counts `asked`'s questions as blocking lines answered, defaults kept or changed, and looks seen or checked. Each is a line the person ticked, never an autopilot, settled, superseded, confirmed or open line, and never a finding.

R1. An agent can give a reason inside the kind's brackets: `- DECISION: [blocking: spec] …` or `- DECISION: [default: scope] (supersedes D2) …`. The extended `RAISED_RE` reads all of these shapes:
- no reason;
- `: spec`;
- `:spec`;
- ` :  Spec `;
- `: spec gap`;
- `: ` with nothing after it;
- any of these before `(supersedes D<n>)`.

Each shape is filed as one ledger line, with the same kind and the same text the bare `[blocking]`/`[default]` form gives today. Check: `test_a_raised_decision_reads_its_reason_in_every_shape` (`tests/test_factory_decisions.py`). It fails if any shape files no line, two lines, or another text.

R2. The reason is normalised before it is filed:
- a word in `QUESTION_REASONS` (`spec`, `policy`, `scope`, `version`) is filed as itself, with case and surrounding spaces ignored;
- any other non-empty reason is filed as `other`;
- an empty reason, or none, files no reason at all.

Check: the same test, which asserts the word filed for each shape.

R3. `factory.py decisions` files a reason as one indented line, `  - REASON: <word>` (`QUESTION_REASON_RE`), under the new ledger line and after its `- OPTION:`/`- WHY:` run. A raise with no reason files exactly the bytes it files today. Check: `test_a_reasonless_raise_files_the_ledger_it_did` compares the whole `decisions.md` a reasonless reply files against a fixed expected text, and `test_a_reason_is_filed_last_under_its_line` (`tests/test_factory_decisions.py`).

R4. A reason is filed only when its line is. None of these adds, changes or removes a `- REASON:` line:
- a later raise already filed (by text, first line or alternatives);
- a re-raise of an answered line (`reraised`);
- a rerun.

When `fill()` adds alternatives to a line that has a reason, they go above the reason line, so `sub_lines()` still reads them. Check: `test_a_reason_is_filed_once_and_options_fill_above_it` (`tests/test_factory_decisions.py`).

R5. Every reader of the ledger reads a ledger that has `- REASON:` lines as it reads the same ledger without them. That covers:
- `factory.py`'s `read_ledger()`;
- `factory_records.py`'s `sub_lines()`, `open_ledger()`, `confirmed_defaults()`, `run_counts()`'s ledger counts and `autonomy_counts()`'s existing keys.

The writers keep each `- REASON:` line under its own ledger line: `answer` (the person's and `--by autopilot`), `decisions`' supersede and settle marks, and ship's `--confirmed` ticks. Check: `test_every_ledger_reader_ignores_a_reason_line` (parametrised over the readers, comparing their output with and without the lines) and `test_a_tick_keeps_the_reason_under_its_line` (`tests/test_factory_decisions.py`).

R6. A reason decides nothing. Take a run whose replies carry reasons and the same run with the reasons removed. These give equal output for both:
- `decisions`' JSON (`added`, `pending`, `assumed`, `bare`, `reraised`, `superseded`);
- `verdicts`;
- `land-check`'s signals.

Check: `test_a_reason_changes_no_stop_hold_or_signal` (`tests/test_factory_decisions.py`).

R7. `factory_records.autonomy_counts()` returns three new counts, `asked_roles`, `asked_rounds` and `asked_reasons`, over exactly the questions its `asked` figure is built from, and no others:
- **Role:** the source's word before ` round <N>`, with `RENAMED` applied. A source of any other shape is `unknown`.
- **Round:** `first` for round 1, `later` for any later round, `unknown` for a source with no round.
- **Reason:** the line's `- REASON:` word (a word not in `QUESTION_REASONS` counts as `other`), `look` for a look line, and `unknown` for a blocking or default line with no reason.

Check: `test_autonomy_counts_split_the_questions_by_role_round_and_reason` (`tests/test_retro.py`). Its ledger holds:
- builder, code, security and approver lines over rounds 1 and 2;
- each reason, plus one unlisted word;
- lines with no reason;
- open, autopilot, settled, superseded, confirmed and finding lines, none of which may be counted.

R8. A ledger with no `- REASON:` line, which is every ledger filed before this change, gives the same values as today for every existing key of `autonomy_counts()`. Every one of its questions counts under reason `unknown`, so the total doesn't change. Check: `test_autonomy_counts_read_an_old_ledger_as_before` (`tests/test_retro.py`), over the existing `AUTOPILOT_LEDGER` fixture and a ledger of the shape `test_autonomy_counts_read_each_ledger_answer_by_its_mark` builds.

R9. `retro`'s `autonomy.asked` gains these keys:
- `questions`: the sum `blocking + default + look`;
- `by_role`, `by_round` and `by_reason`. Each sums to `questions` and is ordered by `_stop_order()`: commonest first, `unknown` last.

`blocking`, `default`, `look`, `per_change`, `n` and `missing_because` are unchanged. With no factory change, `questions` is 0, each split is `{}` and `per_change` stays null. Check: `test_retro_autonomy_splits_the_questions` (`tests/test_retro.py`, a repo whose history holds factory changes with and without reasons) and `test_retro_says_what_autonomy_cannot_count`, which stays green.

R10. The report's `## Autonomy` gains one line right after *Questions answered*: `- Questions by role: …; by round: …; by reason: … (over <questions> questions).` The line is left out when `questions` is 0, and for a report from before this change, with no `by_role` key. Check: `test_autonomy_text_names_questions_by_role_and_reason` (`tests/test_retro.py`), asserting both the line and its absence.

R11. `QUESTION_REASON_RE` and `QUESTION_REASONS` are defined in `factory.py`, and copies of them in `scripts/factory_records.py` under the same names. Both names go into `RECORD_NAMES`, so the copies are pinned equal. Check: `tests/test_modules.py`'s existing pin test, which fails while either copy differs or is missing.

R12. The docs say how to give a reason:
- `plugins/factory/agents/builder.md`, and each reviewer prompt that teaches `- DECISION:` lines (`reviewer-code`, `-security`, `-test`, `-behaviour`, `-ui`, `-ux`, `-docs`), give the form and the four reasons with one line each on what it means. They say a reason is optional and decides nothing. Each keeps the plain `- DECISION: [blocking]` and `- DECISION: [default]` forms that `tests/test_skills.py` asserts.
- The factory README's *Decisions that are yours* and `factory.py`'s module docstring describe the `- REASON:` line.
- `docs/REFERENCE.md`'s *Retrospectives* paragraph on `asked` names `questions`, `by_role`, `by_round` and `by_reason`, and `unknown` for a line filed before reasons were kept.

Check: the `checks.md` section *Reasons are taught and described*, a `grep` for each named string in each file.

R13. Nit 2026-12-18-8. Both copies of `read_instructions()`, in `factory.py` and `scripts/factory_records.py`, refuse a `line` row whose `words` isn't a `str`, or whose `names` or `points` isn't a list of `str`. They report it as `line <n>: not a line or close row` and leave it out of the rows, so `instruction_state()`, `status`, `start` and the board never meet it. Check:
- `test_a_row_of_the_wrong_types_is_a_problem` (`tests/test_supervisor.py`), over rows with `words: 3`, `names: "8"`, `names: [8]`, `points: null` and `points: ["x", 1]`;
- the same rows added to `INSTRUCTION_TEXTS` in `tests/test_modules.py`, so `test_the_instruction_readers_are_the_factorys` pins the two copies on them.

## Design

**The agent's line.** `RAISED_RE` becomes `^\s*- DECISION:\s*\[(blocking|default)(?:\s*:\s*([^\]]*))?\]\s*(.+?)\s*$`. The kind stays group 1, the raw reason is group 2 (None or text), and the question text moves to group 3. `raised_decisions()` returns one more field, the normalised reason. `normal_reason(raw)` gives the `QUESTION_REASONS` word, `other`, or None; it is a pure function in `factory.py`. The question text and `first` are exactly what they are today, so these are untouched:
- `SUPERSEDES_RE` on the text;
- `by_text` and `by_alts` matching;
- `reraise_of()`;
- `question_lines()`.

`raised_findings()`' boundary call needs only `.match`. Its group numbers aren't read.

The pattern takes anything but `]` after the colon, so no shape of reason loses the question, which is the review doc's *A reader of what an agent writes, built for one shape*. A line the old pattern matched is matched the same way: it has no colon inside the brackets.

**The ledger.** In `cmd_decisions()`, where a new line is filed, the reason line goes after `sub_text(options, why)`:

```
- [ ] D3 (code round 2, default): Log the draft id? Assuming no.
  - OPTION: no — less to keep; harder to trace
  - OPTION: yes — easy to trace; a draft id in the log
  - WHY: the spec's logging section
  - REASON: policy
```

The ledger line is byte for byte what it is today, so these are unchanged:
- `LEDGER_RE` and its copy;
- every reader of the line's groups;
- `GARBLED_LEDGER`'s check of open boxes.

`sub_lines()` stops at the `- REASON:` line, which is the last line of the run, so the alternatives read the same. `fill()` inserts its `sub_text` right after the ledger line, so a later fill lands above an existing reason line. That keeps the run whole, which is R4. The in-place tick in `cmd_decisions()` (`marks`) and the in-place edits of `answer` and ship's `--confirmed` rewrite only the `D` line. R5 pins that against a ledger with reason lines.

`read_ledger()` doesn't read the reason. No code in `factory.py` but the writer names `QUESTION_REASON_RE`, which is R6.

**Core's reading.** `scripts/factory_records.py` gets copies of `QUESTION_REASON_RE` and `QUESTION_REASONS`, pinned (R11). It also gets one helper of its own, `ledger_reasons(lines) -> dict[str, str]`. For each `LEDGER_RE` line, the helper scans the indented lines straight under it, stopping at the first unindented line, and takes the first `QUESTION_REASON_RE` match. The helper parses no record shape that `factory.py` reads back, so it is core's own rule and not a copy. Like `_stop_order()`'s neighbours, it is named in the module's docstring.

`autonomy_counts()` builds three `dict[str, int]`s (`asked_roles`, `asked_rounds`, `asked_reasons`) in the same loop that sorts lines into `blocking`, `defaults` and `looks`. Only these branches add to them:
- `blocking["answered"]`;
- `defaults["kept"]` and `defaults["changed"]`;
- `looks["seen"]` and `looks["checked"]`.

That is the same set retro's `asked` sums, so each split sums to it. The role is parsed with `re.fullmatch(r"(\S+) round (\d+)", source)` and `RENAMED`. A look's reason is `look`: the approver files a look from its own `- ESCALATED:` line, which has no slot for a reason, and its kind already says why it asks.

**The retro.** `_autonomy()` sums the three counts across `found` into `Counter`s and adds them under `asked` as `by_role`, `by_round` and `by_reason`, each through `_stop_order()`. `by_reason` uses the names `QUESTION_REASONS + ("other", "look")` to break ties, and `by_round` uses `("first", "later")`. `questions` is the sum the existing `asked` total already computes; this design reuses that variable and doesn't build another. `_autonomy_text()` gets a helper beside `_stops_by()`, `_asked_by(asked)`, which returns the line or nothing.

The `Autonomy` insight bundle already carries `autonomy` whole (`INSIGHT_PILLARS` paths), so the `sdlc:insight` agent sees the splits with no change. The scorecard's headline (`Questions answered per factory change`) is unchanged.

**The nit.** In both copies of `read_instructions()`, a `line` row passes only if all of these hold:
- `isinstance(row["words"], str)`;
- `names` and `points` are lists;
- every item of `names` and `points` is a `str`.

A row that fails goes to the existing `not a line or close row` problem. The two copies stay one text, pinned by the existing test.

**Edge cases.**
- A superseding default carries its own reason, and the line it supersedes keeps its own.
- A reraised question files nothing, so no reason is filed for it either.
- An autopilot-answered, settled, superseded or confirmed line is outside `asked` and outside every split.
- A finding never had a reason and never counts.
- A hand-edited reason line with an unknown word counts as `other`.

## Contracts touched

- **Core's copies of a run's records live in `factory_records.py` alone, under `factory.py`'s names, pinned** (AGENTS.md, *The factory*). The two new names are copied there and added to `RECORD_NAMES`. `ledger_reasons()` is core's own reader of a line it doesn't copy a parser for, and no other core file names the record.
- **`factory.py` never imports `sdlc.py`.** Nothing new crosses: the retro reads the ledger text from the change's commit through `_records_at()`, as it already does.
- **A ledger a host already committed reads the same.** `LEDGER_RE` and the ledger line are unchanged, and the reason sits on a line no existing reader matches. An older core or board reading a newer ledger (the plugins updated apart, or the review doc's *Two versions of the plugin's code in one run*) reads every `D` line and its alternatives as before.
- **The retrospective is read-only but for its report, and runs nothing new.** It reads only `decisions.md` from commits it already walks.
- **Every figure carries its `n`; a rate is null, never 0, at `n` 0.** The splits are counts over `questions`, carried beside them, and `per_change` keeps its null.
- **Metrics' trailer contract** (`scripts/metrics.py`): untouched. No trailer is added; the split is read from the committed ledger, as `autonomy_counts()` already is.
- **No agent edits an approved spec, and only `decisions` writes `D` lines.** The reason is filed by `decisions` from the reply, and no agent writes the ledger.
- **Windows.** The new code writes through the existing `path.write_text(..., newline="\n")` in `cmd_decisions()`, and nothing imports a platform module.
- **Skills' invariants.** No skill's `SKILL.md`, rules or WAIT changes. The agent prompts change, and `tests/test_skills.py`'s literal checks of them stay true.

No invariant needs to move.

## Alternatives rejected

- **The reason inside the ledger line's parenthetical**, `(builder round 1, default, spec)`. This changes `LEDGER_RE` in both copies, and a core older than the factory, which happens when the plugins are updated apart, would stop matching every new line. `status`, the board and ship would then silently miss open decisions.
- **The reason as a prefix of the ledger text**, `… default): [spec] Log the draft id?`. Every reader would show it, and it would change the text that `by_text`, `reraise_of()` and the landing's question match and show. A line with no reason would still read as today, but a line with one would read differently everywhere.
- **A `- REASON:` sub-line in the agent's reply**, like `- OPTION:`. `question_lines()` folds every deeper-indented line that isn't `- OPTION:`/`- WHY:` into the question's text. So the sub-line would land in the question unless that reader changed too, and it is the reader the review doc calls the most frequent escape.
- **A reason inferred later from the question's words.** The intent rules it out: it would be a guess the retro counts as fact.
- **A free-text reason.** It would split into as many kinds as there are questions. Unknown words collapse to `other`, as unknown mend causes do (290).
- **Requiring a reason, mending a reply without one.** A reason decides nothing, and a mend costs a session and the run's one mend a round. Absent means `unknown`.
- **Reading reasons from the committed replies instead of the ledger.** Core would have to repeat `decisions`' matching of a raise to its line (text, first line, alternatives, supersedes, re-raises), a second copy of judgment the factory owns.
- **The subtraction: replacing `asked`'s blocking/default/look kinds with the new splits.** The kinds are read by the report, the scorecard headline and past reports' comparisons. The splits sit beside them over the same questions, so nothing that reads `asked` today changes.
- **A reason for looks.** The approver's `- ESCALATED: look:` line has no slot for one, and adding a slot is a change to the approver's contract that this intent doesn't ask for. The kind stands for the reason: `look`.

## Verification

- `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict`, all green.
- `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_retro.py tests/test_modules.py tests/test_supervisor.py tests/test_skills.py -n auto --dist worksteal`: green, the new tests among them.
- `uv run --quiet --script scripts/sdlc.py retro --json`, run from the change's checkout. Healthy output shows:
  - `autonomy.asked.questions` equal to `blocking + default + look`;
  - `by_role`, `by_round` and `by_reason` each summing to it;
  - `by_reason` all `unknown` or `look`, since no ledger in history carries a reason yet;
  - every other `autonomy` value equal to the same command's output on the base branch.
- The report's `## Autonomy` shows the new line after *Questions answered*.
- The `checks.md` section *Reasons are taught and described* passes.
- The person's (no requirement's check): once a few factory changes have landed after this one, read the next retrospective and see whether most questions carry a reason other than `unknown`. That is the intent's Moves O6. If agents rarely give one, the prompts need a firmer word, which is another change.

Boundaries: the change always keeps a reasonless line's bytes, and every reader's output on an old ledger, exactly as today. It asks first before changing the approver's contract to give looks a reason. It never lets a reason reach a stop, hold, depth, signal, autopilot answer or display in `status`, the board, `decide` or the landing's question.

