
**Resolved from the code**
- *Do changes built by hand hold enough records for tables of their own?* No, and they don't need
  any. They hold their `Close` trailers and, where `sdlc.py gate` ran, `build/gate.md`
  (`run_records.HAND_GATE`, read by `read_gate_attempts()` in `closing.py`). They have no
  `costs.jsonl`. They share the tables, with `way = manual` and `kind = hand`.
- *When did a test last fail?* A gate attempt holds no time, so the answer is the close date of its
  change. The model and Claude Code version come from that change's `Sdlc-Runtime`, or its
  `Sdlc-Role` lines for an older change.

**Proposed, for the person to confirm or change**
- *The command's name:* `sdlc.py records`, with `--schema`. I gave no question a name of its own.
  `last-failed` would be a fixed query beside the free one; `failures()` already holds that query if
  you want it.
- *How a repo names its guards:* a config key, `retro.guards`, matched as an id or an id's prefix.
  The marker is rejected above.
- *What makes a test quiet:* nothing. The report shows the count, the last change, its date, model
  and version, and never uses the word. Choosing days, gates or a model change instead would add a
  rule and a word.
- *How a failed test is recognised:* the names from `retro.test_times`, kept in `TEST_CASES`, are
  matched on the failed attempts' lines. A failure-line regex key is the other choice. It finds
  renamed tests and has no traceback hits, but every host must write one before seeing a figure.
- *May a skill run `records` unasked?* Not in this design: it stays out of `READ_ONLY`, and no skill
  runs it. Adding it would let a model's own query text run with no prompt. The query is read-only
  by R4, but the rebuild writes state. That is your call, and a later one-line change either way.

**Disagreements and tensions**
- The intent's Constraint says "Git stays the only source", and Outcome says "the file holds nothing
  git doesn't". Matching by JUnit names brings in names from the local suite record, not from git.
  The rows only point at lines git holds, but the case ids come from the report. The regex key
  would avoid this. If you read the constraint strictly, choose the key.
- The notes say you want the feature "optional". Here the `records` command is optional by being a
  command nothing runs unasked. The failure figures in `/sdlc:retro` and `/sdlc:survey` are not
  behind a switch, because the intent's Outcome puts them there. The intent wins; say so if you
  want a switch.

**Design notes accounted for**
- Taken:
  - rebuild on every use (R1);
  - the git common dir, read-only, no attach (R1, R4);
  - reuse the readers (R3);
  - host label and fixed words (R8);
  - join to the slowest tests and guards, with no list of quiet tests (R10, R11);
  - model and version at the last failure (R10, R15);
  - JUnit names before a key (R6, still open above);
  - keep the parametrised case (R6);
  - say it undercounts (R10, R12, R13);
  - leave out tests broken on purpose (Design: gate records alone);
  - build both seeds together.
- Not taken now: tables for review findings and landing steps; moving the rest of retro's reading
  onto the file (both under Alternatives rejected).
- Later, each on its own: Claude Code telemetry and a cloud bucket.

**Nits**
- None were offered in the prompt and the intent names none, so none are taken.

**Unread**
- None. The notes name no image or file outside what I read.
