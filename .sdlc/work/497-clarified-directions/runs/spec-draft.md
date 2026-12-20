---
id: 497
slug: clarified-directions
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 497 — The supervisor may word a direction more clearly, for the person to approve · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

What this spec takes as given, each checked in this checkout:

- `factory.py tell` (`cmd_tell()`) is the only code that writes a direction or a finding's answer
  into `decisions.md` mid-run. It reads the text from `runs/tell.md`, records a person's-write row
  (`_write_row()`) before it writes, and refuses inside an agent's session.
- `DIRECTION_RE` and `read_directions()` read only `- [x] R<n> (person, direction): …` lines.
  `LEDGER_RE` reads only `- [ ] D<n> …` and `- [x] D<n> …` lines. `factory_records.py` copies
  neither `read_directions()` nor `read_ledger()`. It copies `LEDGER_RE`, `sub_lines()`,
  `open_ledger()` and the reading's ledger scan, and those treat a line as garbled only when it
  starts with `- [ ]`.
- `ledger_risk()` and `sub_lines()` read the indented lines straight after a ledger line, and
  neither matches an indented line it doesn't know. `decisions`' `fill()` inserts lines only under
  an open line.
- `cmd_instruct()` reads `.sdlc/reports/instruction.md` and `instruction-check.md` in the main
  checkout. A row's required keys are `INSTRUCTION_LINE_KEYS`. `rank` and `check` are optional and
  null when absent. `factory_records.py`'s `read_instructions()` and `instruction_state()` are
  copies, pinned by `test_the_instruction_readers_are_the_factorys`.
- The build skill already has `AskUserQuestion`, `Write`, `Edit`, `factory.py tell *` and
  `factory.py instruct *` in its `allowed-tools`.

1. R1. With `--clarified`, `tell <NNN> --to direction` reads the approved text from
   `runs/tell.md` and the person's own words, one line, from `runs/tell-from.md`. In one write it
   appends `- [x] R<n> (person, direction): <approved text>` to `decisions.md`, with
   `  - CLARIFIED FROM: <their words>` on the line straight under it. That write sits behind one
   person's-write row in the records ledger. It then removes both files and reports `words` and
   `clarified_from` in its JSON. Without `--clarified`, the output carries `clarified_from: null`
   and the line is written exactly as today. Test:
   `test_tell_records_a_clarified_direction_with_the_persons_words` fails if the sub-line is
   missing, misplaced or holds the wrong text, if either file is left behind, or if the output
   lacks either text.
2. R2. With `--clarified`, `tell <NNN> --to D<n>` ticks the open finding with
   ` → decided: <approved text>`. It puts `  - CLARIFIED FROM: <their words>` last in that line's
   run of indented lines, after any `OPTION`, `WHY`, `REASON` or `RISK` line already there.
   `read_ledger()` then gives that finding the `options`, `why` and `risk` it had before, the
   approved text as `answer`, and `decided_by: person`. Test:
   `test_tell_answers_a_finding_with_a_clarified_text` fails if any of those fields differs from
   the same ledger answered without the sub-line.
3. R3. `tell` refuses, writing nothing and leaving every file where it was, in four cases:
   - `--clarified` with no `runs/tell-from.md`, an empty one, or one running over more than one
     line;
   - `--clarified` where `tell-from.md` holds the same words as `tell.md`;
   - no `--clarified` while `tell-from.md` holds any words, so a file left by an earlier attempt
     is never dropped silently or attached to the wrong line (an empty `tell-from.md` is removed
     along with `tell.md` after a plain write);
   - any case already refused today, an agent's session included.

   Test: `test_tell_refuses_a_clarified_write_it_cannot_record`, parametrized over each case.
   Each case fails if `decisions.md`, the records ledger or either file changes.
4. R4. A builder session that is running while `tell --clarified` writes is not stopped for that
   write. `session_edits()` reads the change as the person's, as it does for a plain `tell`. Test:
   `test_a_clarified_tell_mid_session_is_the_persons_write` fails if `runs/edited.md` is written.
5. R5. A ledger holding a clarified direction, a clarified finding answer, and a blocking and a
   default line each answered by `Edit` with a `CLARIFIED FROM:` sub-line reads the same as that
   ledger without the sub-lines in every reader:
   - `read_directions()` gives the same ids and the approved text as `words`;
   - `read_ledger()` gives every field the same, `answer` the approved text;
   - `factory_records.open_ledger()` and the reading's ledger scan report no garbled line and no
     open line;
   - `factory.py decisions` rerun leaves `decisions.md` byte for byte the same.

   Test: `test_a_clarified_sub_line_is_read_by_no_ledger_reader`, in `tests/test_modules.py`, run
   through both `factory.py` and `factory_records.py`. It fails if any reader differs.
6. R6. With `--clarified`, `instruct` reads the approved text from
   `.sdlc/reports/instruction.md` and the person's own words, of any length and stripped at both
   ends, from `.sdlc/reports/instruction-from.md`. It writes `words` as the approved text and
   `clarified_from` as their words on the `line` row. It then removes all three files and reports
   `clarified_from`. Without `--clarified`, the row holds `clarified_from: null`. Refusals write
   nothing and leave every file:
   - `--clarified` with no `instruction-from.md`, an empty one, or one holding the same words;
   - no `--clarified` while `instruction-from.md` holds words;
   - every refusal there is today.

   Tests: `test_instruct_records_a_clarified_line_with_the_persons_words` and new cases in
   `test_instruct_refuses_and_writes_nothing`, in `tests/test_supervisor.py`.
7. R7. `read_instructions()` accepts a `line` row whose `clarified_from` is text, null or absent
   (every row from before this change), and names a problem for any other value.
   `instruction_state()` carries `clarified_from`, null when absent. `factory.py`'s copies and
   `factory_records.py`'s give the same results, pinned by
   `test_the_instruction_readers_are_the_factorys` with a new `INSTRUCTION_TEXTS` case holding all
   three forms. `instruct --list` and `sdlc.instructions()`, which `status --json` and the board's
   `/state.json` read, each give the key. Tests: that pin, plus an assertion in
   `test_status_lists_the_open_instructions` and in
   `test_the_state_lists_the_persons_open_instructions`.
8. R8. `status`'s text output (`instruction_line()`) prints a clarified line's person's words as
   `        clarified from: <first line>` under its words and above any how-to-check line, with
   further lines of their words indented beneath. A line without `clarified_from` prints as today.
   Test: `test_status_shows_a_clarified_instructions_own_words` in `tests/test_status.py`.
9. R9. The words the agents are told about the person's directions no longer say "in their own
   words".
   - The builder's direction part (`common.direction`) says each direction is the person's word,
     given by them or worded by the supervisor and approved as shown. It also says that a line
     with a `- CLARIFIED FROM:` line under it in `decisions.md` is the approved wording to build
     to, and that the words under it are what the person said.
   - The reviewer's, arbiter's and approver's directed parts say "in words they gave or approved
     as shown".

   Checks: the golden prompts `tests/prompts/direct.txt`, `review-directed.txt`,
   `arbitrate-directed.txt` and `approve-directed.txt`, regenerated, fail on a revert. A new
   `test_the_direction_part_names_a_clarified_line` asserts that `direction_text()` names
   `CLARIFIED FROM` and that no directed part holds "in their own words".
10. R10. The build skill's *Words for a running change*, its **Findings** answers and its `decide`
    answers say all of the following:
    - When the supervisor offers a clarified text: when the person's words lean on what the
      builder can't see (a rendering shown in chat, an earlier `R<n>` they change without naming
      it, a "this" or "the tighter version" nothing in `decisions.md` points to). Otherwise it
      records their words as given.
    - What a clarified text holds: it stands alone, names the `R<n>` or requirement it replaces or
      builds on, and says what a rendering it refers to looks like.
    - How it is asked: in an `AskUserQuestion` dialog whose options record the clarified text or
      the person's own words, each with the exact lines it records as its `preview`. A typed
      correction is shown again before anything is recorded. A dismissed or empty answer records
      nothing.
    - How it is recorded: both files and `tell --clarified`, or for a `decide` answer, `Edit`
      with the sub-line last in the line's indented run.
    - That it never clarifies an answer the script matches by its words (`done`, `not needed`,
      `upgrade to Tier 2`, `move R<n> to Verification`, an option chosen), and keeps the exact
      leading words of `add a requirement:`.

    The pinned phrases `- [x] R<n> (person, direction): <their words>` and "Never `Edit`
    `decisions.md` for a direction" stay. Check: `checks.md`, *The build skill offers a clarified
    text, asked and recorded*.
11. R11. The build skill's *Words about the queue* and `prompts/orienting.md`'s *Recording
    instructions* say three things: an instruction is recorded on the person's words or on a
    text they approved as shown, never on a reading of the supervisor's they didn't approve; a
    clarified one also writes their words to `.sdlc/reports/instruction-from.md` and runs
    `instruct --clarified`; and the clarified text, their words and the how-to-check words are
    shown in one dialog. Check: `checks.md`, *The queue's instructions take an approved wording*.
12. R12. Four docs describe the clarified form and its refusals:
    - the factory README's *Your direction for a running build* and *Your instructions about the
      queue*;
    - `docs/REFERENCE.md`'s *A factory run's words mid-run*, with the sub-line and the
      `clarified_from` key in the row's shape;
    - the builder's *The person's direction* in `agents/builder.md`;
    - `docs/FEATURES.md`'s `tell` and `instruct` entries.

    Each names `CLARIFIED FROM` or `clarified_from`, and none still says `tell` refuses only
    "with no words or words over more than one line". Check: `checks.md`, *The docs name the
    clarified form*.

## Design

**When it's used.** The judgment stays in the skill and the mechanism in the script. The
supervisor decides whether the person's words need clarifying, drafts the text and asks. The
script only records what it is handed, refuses what it can't record faithfully, and never judges
the wording.

**The flow for a direction.** The person gives words for a change at `stage: build`. If they stand
alone, nothing changes: `Write` them to `runs/tell.md`, run `tell --to direction`. If they lean on
something the builder can't see, the supervisor drafts a clarified text on the model of a good
clarification: it says what the result looks like, why, and which earlier line it replaces. The
supervisor then asks in an `AskUserQuestion` dialog:

- **record the clarified text**, its `preview` the two lines exactly as `tell --clarified` will
  write them;
- **record my own words**, its `preview` the plain line.

The dialog's typed answer is a correction. The supervisor shows the corrected text in a new dialog,
and nothing is recorded until a record option is chosen. On "record the clarified text" the
supervisor `Write`s the approved text to `runs/tell.md` and the person's words, as they gave
them, to `runs/tell-from.md`, then runs `tell <NNN> --to direction --clarified`. It says back both
texts `tell` reports, exactly. A dismissed or empty dialog records nothing, and the supervisor says
so.

**What `decisions.md` holds.**

```
- [x] R5 (person, direction): In the summary, each status group is a top-level bullet with a bold label, its items nested under it. This replaces R2's "remove the dashes".
  - CLARIFIED FROM: I'm okay with the tighter version. Show me the entire thing.
```

The top line is the one every reader already reads: `DIRECTION_RE`, `read_directions()`,
`direction_text()`, `followed()`, `run_state`'s `directions`. The builder is told the approved
text. The sub-line is indented, so no ledger regex matches it, `R_LINE_RE` doesn't count it, and
no garbled check sees an open box. Only `tell` writes this sub-line, and `tell` is refused in
every agent's session, so `CLARIFIED FROM:` always means "the supervisor's wording, approved by
the person". The README and REFERENCE say so. The test data uses neutral examples, never the text
above.

**`cmd_tell()`** gains `clarified: bool = False`, which `cli_tell` passes from `--clarified`. A new
constant `TELL_FROM_FILE = runs/tell-from.md` sits beside `TELL_FILE`. The from-file is read and
checked before any write, with the refusals of R3. For a direction, the text appended is the line
plus the sub-line. For a finding, the sub-line goes after the ticked line's run of indented lines,
found the same way `ledger_risk()` walks them (`line[:1].isspace()`). One `_write_row()` covers
the whole new text, so `person_chain()` and `session_edits()` read it as one person's write
(R4). Both files are removed after the write, each under `suppress(OSError)` as today. The output
gains `clarified_from`.

**Findings and decisions.** A finding's answer goes through `tell --to D<n> --clarified`, as
above. A blocking or default answer typed in the `decide` dialog that needs clarifying gets a
second dialog of the same shape. On approval, the supervisor `Edit`s the line as today, with
` → decided: <approved text>`, and adds `  - CLARIFIED FROM: <their words>` last in its indented
run. `read_ledger()` reads `answer` from the line alone, so `move_spec()`, `amend_spec()`, the
`decided` prompt and the landing all read the approved text. The words the script matches are
never clarified: `BEFORE_BUILD_ANSWERS`, `KEPT_ANSWER`, `upgrade to Tier 2`,
`move R<n> to Verification`, a chosen option. For `add a requirement:` only the requirement after
the prefix may be clarified, so the spec gains the approved wording.

**`instruct`.** A new constant, `INSTRUCTION_FROM_FILE = .sdlc/reports/instruction-from.md`, is
read through `_instruction_text()`, which strips the text at both ends and keeps it byte for byte
otherwise. With `--clarified`, the row's `words` is the approved text, so every reader that shows
an instruction shows what was approved without being changed: `--list`, the hook, `start`'s
lines, `status`, the board. `clarified_from` holds the person's words. `read_instructions()` (both
copies) checks the key the way it checks `check`. `instruction_state()` (both copies) adds
`"clarified_from": row.get("clarified_from")` beside `rank` and `check`. `open_instructions()`'s
and `sdlc.instructions()`'s key tuples gain it. `instruction_line()` prints it as R8 says. The
supervisor shows the clarified text, the person's words and any how-to-check words in one
`AskUserQuestion` dialog, and writes all three files only after the chosen option. `--set`
changes no words and takes no `--clarified`.

**Prompts.** `common.direction` and the directed parts of `review.md`, `arbitrate.md` and
`approve.md` are reworded as R9 says. `builder.md`'s *The person's direction* matches. The golden
files are regenerated.

**Edge cases.**

- An earlier refused attempt leaves `tell-from.md` behind. The next plain `tell` refuses and names
  it, and the supervisor writes it empty or reruns with `--clarified` and fresh files.
- The clarified text equals the person's words. Refused: it is no clarification, so the supervisor
  records it plain.
- The person's words run over several lines. `tell` refuses, as it already does for `tell.md`.
  `instruct` takes any length, as it already does for `words`.
- A line drafted wholly by the supervisor with no words of the person's to clarify. There is
  always the request that prompted it, and that request is what goes in `tell-from.md`.

## Contracts touched

- **Nothing public names the agent.** `decisions.md` is committed with the change's folder and
  reaches GitHub. The sub-line names a role the ledger already names (the builder, the approver),
  never a product, and adds no trailer or footer. The design stays inside the rule.
- **The person's write: `tell` and `instruct` refused inside an agent's session**
  (`AGENT_SESSION_ENV`). This is unchanged. Every new path goes through the same first check, and
  the intent's constraint that no agent clarifies or records a direction holds because only those
  two commands write the clarified form.
- **The person's-write row** (`_write_row()`, `person_chain()`, `session_edits()`). It is
  unchanged: one row for one write, covering the line and its sub-line (R4).
- **`factory.py` never imports `sdlc.py`, and core's copies of the factory's parsing live in
  `factory_records.py` alone, pinned.** The instruction readers change in both copies together,
  pinned by `test_the_instruction_readers_are_the_factorys` (R7). No copy of `DIRECTION_RE` is
  needed: core reads no direction lines. The ledger copies stay as they are, and R5 pins that they
  ignore the sub-line.
- **Skills: one `WAIT` heading, `allowed-tools` narrow, bash blocks plain.** The new dialog is not
  a WAIT, as `decide`'s dialog isn't, and no heading gains `WAIT`. `--clarified` is covered by the
  existing `tell *` and `instruct *` rules. No new command, rule or branching goes into a bash
  block.
- **Writes before a WAIT.** No new one. `tell` and `instruct` run mid-run, after the build's yes,
  on the person's chosen option, as today. `instruct` stays a record that decides nothing.
- **The person's words never on a command line.** Every text reaches the script through a file
  (intent constraint).
- **Windows.** Every new `write_text` passes `newline="\n"`, as `cmd_tell()` does. The new tests
  are marked `portable` where the tests beside them are.
- **Existing `(person, direction)` lines and old supervisor-ledger rows** read exactly as before
  (R5, R7). The process doc calls a file the plugin writes changing what it holds a Tier 2 matter.
  This change is additive: a sub-line no reader matches, and an optional key.

No policy invariant needs to change.

## Alternatives rejected

- **A new tag, `(person, direction, clarified)`.** It would change `DIRECTION_RE`, every test and
  doc that names `(person, direction)`, and the `R_LINE_RE` count. A reader not yet updated would
  miss the direction entirely and build without it, so the change would break the readers it was
  meant to serve.
- **The person's words in a file under `runs/`.** That puts the record away from the line it
  belongs to, so a reader of `decisions.md` can't tell which line was clarified, and two files must
  be kept in step.
- **A marker on the line's own text** (`… (clarified)`). The words go verbatim to the builder,
  the reviewers and the approver, so the marker and any of the person's words in it would reach
  them as part of the direction.
- **Inferring "clarified" from `tell-from.md` being there, with no flag.** A file left by a refused
  attempt would attach earlier words to a new line. A forgotten file would record a supervisor's
  wording as the person's own, which is the misattribution the rule exists to stop. The flag makes
  the claim explicit, and R3 refuses either mismatch.
- **Dropping the exact-words rule outright** (the subtraction). The script never enforced exact
  words, so removing the skill's sentence would cost nothing in code. But the supervisor's reading
  would then be recorded as the person's, with nothing to tell them apart.
- **Keeping the rule and asking the person to reword.** This is what cost a turn and a builder's
  round in the discussion that led here.
- **Recording only the clarified text.** It loses the person's words, which a retrospective or a
  later dispute about what was meant would want.
- **Offering a clarification for every direction.** That adds a dialog to words that already
  stand alone. The rule is to offer one when the words lean on what the builder can't see.
- **For `instruct`, keeping the person's words as `words` and the clarified text apart.** Every
  reader (`--list`, the hook, `start`, `status`, the board) would show the loose words, or each
  would need changing to prefer the other key. Making `words` the approved text matches what the
  builder gets for a direction.
- **Showing `clarified_from` on the board's page.** `/state.json` carries it (R7) and `status`
  prints it (R8). The board's band is a one-line summary, and adding a second text to each line
  there is left to a later change if wanted.

## Verification

- `./check.sh`: ruff, the formatter check, the full pytest run and `claude plugin validate
  --strict`, all green, with the new tests collected (none skipped).
- The focused run while building:
  `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_supervisor.py tests/test_modules.py tests/test_status.py tests/test_board.py tests/test_prompts.py tests/test_factory_docs.py`.
  Healthy output: every test passes and the golden prompt files match.
- `uv run --group dev pytest -q -m portable`: green, as CI's Windows job runs it.
- The change's `checks.md` sections (*The build skill offers a clarified text, asked and
  recorded*, *The queue's instructions take an approved wording*, *The docs name the clarified
  form*) each exit 0. The build's `precheck` and the landing's `accept` run them.
- The person's (ship's behaviour check, run only at their prompt): in a live supervisor session
  with a change building, give a loose direction that points at something shown only in chat.
  Healthy behaviour:
  - the supervisor offers a clarified text in a dialog whose preview is the exact two lines;
  - on the record option, `decisions.md` gains the `R<n>` line with its `CLARIFIED FROM:` line
    under it, and the builder's next step is told the approved text;
  - dismissing the dialog records nothing.
- The person's: `sdlc.py run-cases`, if a case covers the build skill's direction path. It is a
  paid run, never a requirement's check.

Boundaries:

- **Always:** the person's chosen option before anything is recorded; their words kept beside a
  clarified text; both texts through files.
- **Asks first:** any clarification, every time, in a dialog showing the exact text.
- **Never:**
  - clarifies an answer the script matches by its words;
  - lets an agent write the clarified form;
  - changes a `(person, direction)` line already written;
  - touches `/sdlc-factory:decide`, the revise, restart and patch words, or the board's page, which
    are outside this intent;
  - uses another change's words as test data.

