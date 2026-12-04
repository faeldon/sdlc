---
id: 254
slug: stopped-run-assumed-decisions
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 254 — A stopped factory change shipped by hand shows its assumed decisions · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code. `decision.md` is written only by the approver. `SHIP_BRANCHES["factory.md"]` keys on it alone (`scripts/sdlc.py`). `_passes_report()` treats a folder without one as built by hand, so ship's own passes already run on a stopped run. The ledger's line shape is `factory_records.LEDGER_RE`. The landing ticks every open default with `factory_records.DECIDED + factory_records.CONFIRMED` (`landing.py`, the `parts["assumed"]` loop) before it calls `sdlc.py ship`. Only the factory writes `decisions.md` today, so a change built by hand has none. An unticked `look` line that is no longer current is history that nobody answers (`factory.py read_ledger()`), so a closed ledger can still hold one.

1. **R1.** `preflight <NNN>` has a new `decisions` part, read from the change's `decisions.md` through `factory_records.py` alone. It holds three lists:
   - `assumed`: each unticked `default` line, as `{"id", "by", "text", "options", "why"}`. `options` lists the indented `- OPTION:` lines in order, the default first, and `why` is the first `- WHY:` line.
   - `blocking`: each unticked `blocking` line.
   - `problems`: `GARBLED_LEDGER` for an open box the ledger can't read, and one line for each open blocking line.

   `look` lines, open or not, and lines ticked as superseded, settled, decided or decided by autopilot are in none of the three. With no `decisions.md`, the part is `{"assumed": [], "blocking": [], "problems": []}`. `test_preflight_reads_the_ledger_s_open_lines` fails if a look line, a superseded line or a settled line is listed, or if a default comes without its options. `test_preflight_s_decisions_part_is_empty_without_a_ledger` fails if a folder with no ledger gets anything.
2. **R2.** `SHIP_BRANCHES` gains `assumed.md`, right after `factory.md`. It is named whenever the `decisions` part lists an assumed or a blocking line, with or without a `decision.md`. `factory.md` keeps its own condition. `test_ship_branches_condition` gains rows for:
   - a ledger with an open default and no `decision.md` (gives `["assumed.md"]`),
   - one with an open blocking line (gives `["assumed.md"]`),
   - a ledger with every line ticked (gives `[]`).

   The existing `test_preflight_names_the_branches_that_apply` passes unchanged. `test_ship_branches_are_the_files_beside_ship` fails until `skills/ship/assumed.md` exists.
3. **R3.** An open blocking line, or a garbled open box, adds a `decisions: …` entry to `preflight`'s `problems`, so `preflight` exits 1. The blocking line's entry names the line's id. Ship's yes never answers a blocking line: it has no default to confirm. `test_preflight_refuses_an_open_blocking_line` fails if `problems` is empty, or if the entry doesn't name the line's id.
4. **R4.** `preflight --question` reads the ledger itself, as it reads risk and CI, so the skill can't leave a default out. The question gains one clause, placed just before `with how to recover it shown`, whenever any default is open:
   - every default confirmed: `with assumed decisions D2 and D3 confirmed as shown`, or `with assumed decision D2 confirmed as shown` for one;
   - some changed: `with assumed decision D2 confirmed as shown and D4 changed as shown`;
   - every one changed: `with assumed decision D4 changed as shown`.

   `--changed D<n>` (repeatable) names an open default the person changed. Every open default not named that way is confirmed. `test_ship_question_confirms_each_open_default` and `test_ship_question_names_a_changed_default` fail if any open default is left out of the clause, or if a changed one is said to be confirmed.
5. **R5.** `preflight --question --changed D<n>` refuses, printing why and asking nothing, when D<n> is not an open default in the ledger. This mirrors the refusal for an issue that isn't on `closes:`. `test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default` fails otherwise.
6. **R6.** `preflight --preview` accepts `--changed` too: it is the one flag that is not refused with `--preview`. Each other question-only flag is refused there as it is today. The preview gains an `Assumed decisions:` block, placed after `Findings:` and before `Paths:`, with one line per open default:
   - confirmed: `D2 confirmed: <question> — assumed: <first OPTION>`, or without the `— assumed:` part when the line has no option;
   - changed: `D4 changed: <question>`.

   The 40-line cut applies to the preview as a whole. `test_ship_preview_lists_each_assumed_decision` fails if an open default is missing, or if a changed default reads as confirmed. `test_preview_refuses_question_only_flags_but_changed` fails if `--changed` is refused, or if `--nits` is accepted with `--preview`.
7. **R7.** `sdlc.py ship <NNN>` refuses, before writing anything, while `decisions.md` holds an unticked `default` or `blocking` line that `--confirmed` doesn't name, or a garbled open box. The refusal names each such line by its id and line number, says how each is answered (`--confirmed` after a yes that confirmed it, or ticked with the person's answer), and ends `Not stamping.`. Open `look` lines never cause it. `test_ship_refuses_an_open_ledger_line_then_ships_once_each_is_answered` fails if ship stamps with an open default or blocking line, or if it refuses over an unticked look line that is no longer current.
8. **R8.** `sdlc.py ship <NNN> --confirmed D2,D3` refuses, before writing anything, if a named id is neither an open default nor a default already ticked with exactly `DECIDED + CONFIRMED`. Otherwise, after every other refusal has passed, it ticks each open default it names, in place: `- [x] <rest of the line> → decided: the assumed default, confirmed when landing`. It uses `factory_records.DECIDED` and `factory_records.CONFIRMED`, so the line reads exactly as a landing's does. Every other byte of the file stays as it was, and the file is written with `newline="\n"`. A rerun after a tick is harmless.
   - `test_ship_confirmed_ticks_exactly_as_the_landing_does` fails if the ticked line differs from the one `landing.py`'s tick gives for the same input, or if any other line changes.
   - `test_ship_confirmed_refuses_a_blocking_or_unknown_id` fails if a blocking id or an unknown id is accepted.
   - `test_ship_confirmed_is_harmless_on_a_rerun` fails if a second run refuses or ticks twice.
   - `factory_records.autonomy_counts()` reads the ticked line as `confirmed` (asserted in the first test).
9. **R9.** Every reader of the ledger that this change adds in core uses copies in `factory_records.py` and nothing else. The new copies are `OPTION_RE`, `WHY_RE` and `sub_lines`, taken from `factory.py` under the same names and added to `RECORD_NAMES` in `tests/test_modules.py`. Those pinning tests fail if a copy drifts from `factory.py`'s, or if `sdlc.py` matches a ledger line with a regex of its own.
10. **R10.** A change with no `decisions.md` ships exactly as it does today. Nothing about it changes: its `preflight` parts other than the new empty `decisions` part, its `branches`, its question, its preview (no `Assumed decisions:` block) and `sdlc.py ship`. `test_a_change_without_a_ledger_ships_as_before` asserts the question and preview text for the existing fixture match their old values. The existing tests in `tests/test_preflight.py`, `tests/test_findings.py` and `tests/test_sdlc.py` pass unchanged.
11. **R11.** The factory's landing is unchanged. `landing.py` ticks the open defaults before its `sdlc.py ship` call, as it does now, so R7 never refuses it. `tests/test_land.py` and `tests/test_train.py` pass unchanged, with no edit to `plugins/factory/`.
12. **R12.** Ship's skill shows and confirms the decisions as these rules say, pinned by `tests/test_skills.py`.
    - **`skills/ship/assumed.md`** has a `## Step 0`, a `## Step 4` and a `## Step 6`. Its `## Step 4` shows each open default with its `- OPTION:` and `- WHY:` lines, the default first. It treats a change the person asks for as an "edit the message" answer, asked again with `--changed D<n>`. A changed default whose code must change becomes a finding with its `Fix:` line, or `open`. Its `## Step 6` ticks each changed default with the person's answer as `→ decided: <their words>`, and passes `--confirmed` the rest. Its `## Step 0` stops on R3's problem, naming `/sdlc-factory:decide <NNN>` when `config`'s `factory` is enabled.
    - **`skills/ship/factory.md`** no longer carries the open-defaults paragraph, so the rule is said once. It still shows the decision, the reviewers' verdicts, the settled lines and a `- CONFIRM:` reason, which it now places beside the default that `assumed.md` shows.
    - **`skills/ship/SKILL.md`**: Step 0's `branches` list, Step 5's example sentence and its list of what the approval covers, and Step 6's `ship` line (with `--confirmed`) name the new pieces.

    `test_ship_s_assumed_branch_confirms_and_changes_by_the_script` fails if `assumed.md` lacks `--changed`, `--confirmed` or the `→ decided:` tick, or if `factory.md` still has the open-defaults paragraph. `test_question_with_every_clause_matches_ship_s_example` fails until the example carries R4's clause. The existing tests on allowed-tools and bash rules pass with no new rule, since `preflight *` and `ship *` already cover the new flags.

## Design

**Reading the ledger (`factory_records.py`).** A new pure reader, `open_ledger(folder) -> {"assumed", "blocking", "problems"}`, built from copies of `LEDGER_RE`, `OPTION_RE`, `WHY_RE` and `sub_lines`:
- It walks `decisions.md` line by line. It skips `look` lines and every ticked line. For an unticked default it reads the indented lines below it through `sub_lines`. It adds `GARBLED_LEDGER` for an `OPEN_BOX` line that doesn't match.
- It never raises: an `OSError` becomes a problem.
- It is a copy of the rule that `reading()` and `card_reading()` already apply to `pending` and `assumed`, plus the options. Those two stay as they are, so the board and `status` don't move.

**Preflight (`scripts/sdlc.py`).**
- `cmd_preflight()` adds `"decisions": _decisions_report(path)`. Its `problems` are prefixed `decisions: ` with the other parts' problems.
- `SHIP_BRANCHES` gains `"assumed.md": lambda parts, path: bool(parts["decisions"]["assumed"] or parts["decisions"]["blocking"])`, right after `factory.md`. R2's table tests build `parts` with a `decisions` key, so `PLAIN` in `tests/test_preflight.py` gains an empty one.

**The question.**
- `ship_question()` gains `assumed: list[str] | None` (the ids of open defaults) and `changed: list[str] | None`, and words R4's clause from them.
- `cmd_ship_question()` reads `open_ledger()` itself and checks `--changed` against it (R5) before wording.
- `cli_preflight()` takes `--changed` (`action="append"`, values like `D4`). It leaves `--changed` out of the `given` list that `--preview` refuses, and passes it to both outputs.

**The preview.** `ship_preview()` gains `assumed: list[dict]` and `changed: set[str]`, and inserts the `Assumed decisions:` block (R6). `cmd_ship_preview()` reads the ledger as the question does.

**The stamp.** `cmd_ship()` gains `confirmed: list[str]`, with `cli_ship()`'s `--confirmed IDS` split as `--fixed` is.
- After the undone-items refusal, it reads `open_ledger()` and checks two things: every open default or blocking id must be in `confirmed`, and `confirmed` may name only open defaults or defaults already ticked as confirmed. Either failing refuses, with R7's or R8's text. All of this runs before any write, keeping the function's "every refusal comes before the first write" rule.
- Once the last refusal has passed and before `stamp_shipped`, it rewrites each named open line by line number: `"- [x]" + line[5:].rstrip() + DECIDED + CONFIRMED`. This is the same expression `landing.py` uses, so R8's test compares the two outputs.
- The ledger sits in the change's folder, so the existing staging carries it into the commit.

**The skill.**
- `skills/ship/assumed.md` takes over the open-default rules from `factory.md`'s Step 4: what each line is, how a superseded line is shown, and the OPTION and WHY lines. It adds:
  - **Step 0:** a blocking line stops ship. The yes can't answer it.
  - **Step 4:** each default is shown. A change the person asks for becomes `--changed D<n>`, and so does a finding when the code must follow.
  - **Step 6:** the changed defaults are ticked by `Edit` as `- [x] D<n> (<by>, default): <question> → decided: <their words>`, in the way the landing skill already writes `(person, fix)` lines into this file. `ship` runs with `--confirmed <the rest>`.
- `SKILL.md`'s Step 6 says the same thing as for undone items: if `ship` refuses over a ledger line, one was missed. Ask; never tick a line to get past the refusal.

**Edge cases.**
- A ledger whose every default is superseded or settled has nothing open. The branch isn't named, and ship asks nothing more.
- A stopped run with a `decision.md` from an earlier, escalated round: `factory.md` is named too, and the two files read side by side.
- A ledger line ticked by autopilot is already answered, so it is neither shown nor refused.
- `metrics.py`, retro and `autonomy_counts()` are untouched. `autonomy_counts()` returns `None` without a `decision.md`, so a stopped run's ticks are not counted. That gap is left as it is (Boundaries).

**Boundaries.**
- **Always:** ship shows every open default, and its question names every one. `ship` refuses while one is unanswered. A confirmed tick is exactly the landing's.
- **Asks first:** nothing new beyond ship's one WAIT. A changed default goes back to that same question.
- **Never:**
  - no new WAIT and no write before it: the ledger is written only in Step 6, after the yes;
  - no edit to `plugins/factory/`, `land-check` or the landing's tick;
  - no change to `needs_of()`, the board or metrics;
  - core never runs `factory.py`;
  - the yes never answers a blocking line or a look line.

## Contracts touched

- **`sdlc` only reads a run's files (AGENTS.md, *The factory*): policy edit needed.** The map says core "only reads the files a run leaves in a change's folder", and names the hand gate's ledger line as "the one file core writes for the factory to read". The intent's outcome, that the change's commit carries each default ticked, needs core's ship to write `decisions.md`:
  - the script ticks the confirmed lines (R8);
  - the skill writes a changed one's answer (R12).

  The design keeps the edit narrow. It writes only at ship's Step 6, after the person's yes. It writes only the tick of an open line, in the factory's own format: `factory_records.DECIDED` and `CONFIRMED`, the shape the landing writes, pinned by R8's test. The landing skill's `(person, fix)` lines are the precedent for a skill writing the person's words into this file. **AGENTS.md's sentence has to change**, to something like: "…and, at ship's yes alone, ticks a run's open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`)." That is your decision to approve with this spec, not a side effect of the build.
- **Core's copies live in `factory_records.py` alone, pinned (`tests/test_modules.py`).** `OPTION_RE`, `WHY_RE` and `sub_lines` are added as copies under `factory.py`'s names and listed in `RECORD_NAMES` (R9). `CONFIRMED` and `DECIDED` are copies already.
- **Ship's question is worded only by `preflight --question` (`ship_question()`), and its first option is ship's recommendation.** The new clause is the script's, from a ledger it reads itself. `--changed` partitions the open defaults just as `--closing` and `--split` partition `closes:`, and the head and options are untouched.
- **Exactly one WAIT; no write before it beyond the named six.** No new write before the WAIT. The ledger edits are Step 6's, after the yes. Side files hold no WAIT and no commit, and `assumed.md` holds no `sdlc.py ship` call of its own: it names `--confirmed` for Step 6's one call in `SKILL.md`.
- **Narrow `allowed-tools`, one rule per command.** No new command. `--changed` rides on `preflight *` and `--confirmed` on `ship *`.
- **`stamp_shipped` edits frontmatter in place.** It is untouched. The ledger tick is its own line-by-line edit and never goes through YAML.
- **Scripts run on Windows.** The ledger is written with `newline="\n"` and read with `encoding="utf-8"`.
- **Mechanism vs. judgment.** Which defaults are open, the question, the refusal and the confirmed tick are all the script's. Showing the options, and writing a changed answer in the person's words, are the skill's.
- **REVIEW.md, *A finding counted for the wrong reviewer*.** Not touched: a changed default's code finding is ship's own, with no `By:` line.

## Alternatives rejected

- **Name `factory.md` whenever the ledger has open lines.** Its Step 0 and Step 4 are written around `decision.md`: the decision, the approver's settled list, `CONFIRM:` reasons and verdicts. A stopped run has none of these, so the file would need a conditional on every paragraph. A branch file of its own that both cases share says the rule once.
- **Show the stopped run's last verdicts too (intent's open question 3).** With no `decision.md`, `_passes_report()` already gives the change ship's full passes, security, behaviour, UI and docs, so ship reviews it as if built by hand. The run's partial verdicts would only repeat that, and the intent's scope is the decisions.
- **Let the skill tick confirmed defaults by `Edit`, as it does undone notes.** The confirmed text must match `CONFIRMED` exactly for `autonomy_counts()` to read it as `confirmed`. A hand-typed tick that is a word off would read as `changed`. A fixed string belongs in the script.
- **Tick every open default automatically in `sdlc.py ship`.** A skill that never showed them would still get past the refusal. Naming each id with `--confirmed` keeps the refusal a real check.
- **Pass a changed default's answer on the command line.** The person's words never go on a command line: the landing gives the same reason for its fix lines. The skill writes them; the script only checks that none is left open.
- **Treat an open blocking line like a default in ship's question.** A blocking line has no default the build assumed, so there is nothing for a yes to confirm. Answering it inside ship would mean the code may need rebuilding on an answer nobody has seen. It is left as a stop (R3), and your call (below).
- **Extend `reading()` instead of adding a reader.** `reading()` feeds `needs_of()`, the board and `status`. Adding options there widens what every card reads for one ship part.

## Verification

```bash
uv run --group dev pytest -q tests/test_preflight.py tests/test_sdlc.py tests/test_modules.py tests/test_skills.py tests/test_land.py tests/test_train.py
./check.sh
uv run --quiet --script scripts/sdlc.py drift
```

Healthy output:
- The named tests pass, each R's test included.
- `./check.sh` is green: ruff, the format check, the full suite and `claude plugin validate --strict`.
- `drift` reports nothing, since `defaults/` and `guide/` are untouched.

Checks only a person runs:
- **Ship's skill cases.** The diff touches `skills/ship/`, which has cases, so `sdlc.py run-cases` for `ship` is your run, at your prompt, a paid call. A failed case is shown at ship's WAIT.
- **The behaviour check, end to end.** In a scratch host, take a factory change whose builder raised two `default` decisions and whose run stopped before `approve` (no `decision.md`). Run `/sdlc:ship`. Healthy:
  - `preflight`'s `branches` names `assumed.md`;
  - the question carries `with assumed decisions D1 and D2 confirmed as shown`;
  - the preview lists both with their assumed options;
  - after `yes`, the commit's `decisions.md` holds both lines as `- [x] … → decided: the assumed default, confirmed when landing`.

  Answering "edit the message" to change D2 asks again with `D2 changed as shown`, and the commit carries D2 with your words.

