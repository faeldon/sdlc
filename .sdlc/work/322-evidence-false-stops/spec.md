---
id: 322
slug: evidence-false-stops
kind: spec
created: 2026-12-08
updated: 2026-12-08
---

# 322 — The evidence check stops no change for a command that did run · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions, each checked in the code:

- An evidence record is read back by `read_evidence_record()`, and each call carries its `run`: one `## Run <k>` section per `claude` process.
- `_claude()` starts every process with `cwd=root`, the session's own checkout (`factory.py`), so each `## Run` starts at home.
- A run with no exit is written as `Exit: none (<why>)`. `<why>` is the first line of an error result that has no `Exit code <n>` line (`_read_result()`), so a refusal's own words are in the record, cut at `EVIDENCE_WIDTH`.
- A Bash `tool_use` in the stream holds no working directory. Its input carries only `command`, `description` and `run_in_background` (`tests/fixtures/stream-bash-calls.jsonl`).
- After a `cd` out of the checkout, the harness ends the call's result with `Shell cwd was reset to <dir>`. 313's `build/round-3.behaviour.evidence.md` shows it: Run 3, Call 2, written as `Shell cwd was reset to <path-to-clone>/.claude/worktrees/313-host-skill-cases`. Its Calls 9 and 10, which exited 1, show no such line.

R1. A recorded call counts as **refused before it ran** only when both of these hold:

- its exit is none;
- its `why` starts with one of the harness's refusal wordings, kept in `REFUSED_BEFORE_RUN` in `evidence.py`.

That list holds the two wordings a real stream has shown:

- `Permission for this action was denied by the Claude Code auto mode classifier` (`tests/fixtures/stream-bash-calls.jsonl`, line 7);
- `The server-side auto mode classifier gave no verdict` (2026-12-08-19's report).

A new test in `tests/test_evidence_record.py` fails in either of these cases:

- one of these counts as refused: a call with exit none whose `why` is `no result came`, `it ran in the background`, `its echoed exit isn't in its output`, `its result didn't say whether it failed`, or any other error's first line (a timeout's included);
- a call with exit 0 or 1 counts as refused because its output prints those words.

R2. A refused run is no run for judging. A citation is judged by the latest run of it, whole or as a part (`_expected_run()`, `_part_run()`), among the calls that were not refused. Build a record from a stream in 2026-12-08-19's shape (`session_calls()`, then `write_evidence_record()`, then `evidence_problems()`): the cited command ran green, then was refused, then was refused again in a later `## Run`. A test fails unless the builder's reply has no problem. The same record with the green run exiting 1 must give the builder's `its last run exited 1` and the behaviour reviewer no problem.

R3. A citation whose only matching runs were all refused is still a problem. Its wording is a new `CITED_REFUSED`, which:

- names the latest refusal's `why`;
- tells the agent to run the command again in a response of its own, with no other tool call beside it.

A test fails if that problem holds `CITED_NEVER_RAN` or `CITED_NO_EXIT`, or if it isn't raised.

R4. A run that started and has no exit still counts. When it is the latest run of the citation, the problem is `CITED_NO_EXIT`, as before. A test fails if a green run followed by a `no result came` run, or by a timed-out run, of the same command reads with no problem. Every existing test in `tests/test_evidence_record.py` keeps passing.

R5. Judging never rewrites a record. A test fails if `evidence_problems()` on a record holding refused calls changes the record's bytes. It also fails if the `Exit:` line `write_evidence_record()` writes for a refused call differs from `Exit: none (<the refusal's first line>)`.

R6. A citation led by `cd <dir> && `, with `<dir>` the session's own checkout (`_home_cd()`, 305), is judged against **the calls that ran at home** (`_home_calls()`), which replaces `_stayed()`:

- Each `## Run` starts at home, and refused calls are skipped.
- A call ran at home when the session was at home before it and every `cd`, `pushd` or `popd` in the call itself (`CD_MOVES_RE`) names home (`_home()`).
- After a call, the session is back home when either:
  - the call's output ends with the exact line `Shell cwd was reset to <own>`, `<own>` being `_own_checkout()` as the record writes it;
  - the call moved only home.
- Otherwise a call that moved elsewhere leaves the session away until one of those happens.

Tests in `tests/test_evidence_record.py` fail unless:

- (a) **313's round-3 shape, with neutral data.** In a worktree session, `cd /opt/scratch/host && <cmd>` ends with the reset line naming that worktree, then the session runs `PYTEST` bare. Cited as `cd <path-to-clone> && PYTEST`, and spelled out as the worktree, the reply reads with no problem.
- (b) The same calls without the reset line give `CITED_NEVER_RAN`.
- (c) A reset line naming any other directory (the main checkout, for a worktree's session) gives `CITED_NEVER_RAN`. So does that text printed anywhere in the output but its last line.
- (d) A later `## Run` that runs `PYTEST` bare, after an earlier run moved away with no reset line, reads with no problem.
- (e) A green `PYTEST` at home, then a move away with no reset line, then a red `PYTEST` away: for the builder, the home-led citation is judged by the home run and reads with no problem. The bare citation `PYTEST` is still judged by its latest run anywhere, `its last run exited 1`.
- 305's `test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied` and `test_a_cd_elsewhere_still_has_to_have_run` keep passing unchanged.

R7. A refusal stop is counted under its own cause:

- `MEND_CAUSE_NAMES` gains `refused`, placed before `other`, in `factory.py` and in `scripts/factory_records.py`, the two tuples kept identical (`tests/test_modules.py`).
- `MEND_MARKERS` maps `CITED_REFUSED` to `refused`, ahead of `CITED_NEVER_RAN` and `CITED_NO_EXIT`.
- `mend_causes("builder", [<a CITED_REFUSED problem>])` returning anything but `["refused"]` fails a test in `tests/test_factory_agent.py`, and its parametrized test over `MEND_CAUSE_NAMES` covers the new cause.

R8. `plugins/factory/agents/builder.md` and `plugins/factory/agents/reviewer-behaviour.md` each tell the agent two things. First, run each command it will cite in a response of its own, with no other tool call beside it, since auto mode can refuse a call sent alongside others before it runs. Second, a cited command the harness refused is to be run again that way. A test fails if either file lacks the phrase `in a response of its own`. The test is in `tests/test_factory_agent.py`, or wherever the agents' prompts are already read.

## Design

**Refusals (`evidence.py`).**

- `REFUSED_BEFORE_RUN` is a tuple holding the two wordings in R1.
- `_refused(call)` is `call["exit"] is None and (call["why"] or "").startswith(REFUSED_BEFORE_RUN)`.

The record format, `session_calls()` and `_read_result()` don't change. The refusal is already written as `Exit: none (<its first line>)`, so a record written before this change (2026-12-08-19's) is judged by the new rule when it is read, as the intent's constraint asks.

`evidence_problems()` splits the record's calls in two:

- `ran`: every call not refused. All judging uses it: `_expected_run()`, the `last` map behind the never-ran hint (`it ran …`), and the home walk below.
- `refusals`: the refused calls. They are consulted only when nothing in `ran` matches.

When `_expected_run(refusals, key, …)` finds a whole or part match and `ran` holds none, the problem is `f"{where}: \`{shown}\`: {CITED_REFUSED} ({why}): run it again in a response of its own, with no other call beside it"`. `CITED_REFUSED = "the harness refused every run of it before it started"`. The `printed` copied-output rule is unchanged and runs on every call.

Whether a refusal-only citation is a stop that spends the round's mend is unchanged: it is a stop, like any other evidence problem (see the questions below). With R8's prompt change it should be rare.

**Where a call ran (`_home_calls()`).** This replaces `_stayed()`, which refused the `cd` home for good once any call anywhere in the record had moved. It walks `ran` in order:

```
at_home = True, at each new call["run"]
for call in ran:
    moves = [m.group(1) for m in CD_MOVES_RE.finditer(call["command"])]
    if at_home and all(_home(a, {own}) for a in moves): keep call
    last = last non-blank line of call["output"]
    if last == f"Shell cwd was reset to {own}": at_home = True
    elif any(not _home(a, {own}) for a in moves): at_home = False
    elif moves: at_home = True
```

`CWD_RESET = "Shell cwd was reset to "` is the harness's wording, taken from a real record (REVIEW.md: *A transcript's shape assumed, not read*). The comparison is text against text: the record's output and `_own_checkout()` both go through `factory._placeholders()`, so neither side is a raw `Path` (REVIEW.md: *A path compared as text between two sources*).

In `evidence_problems()`, where `_stayed(calls, own)` was checked, the code becomes `found = _expected_run(_home_calls(ran, own), rest, folder.name)`. Nothing else about `_home_cd()`, `_cloned()` or the bare `<path-to-clone>` rule changes. A bare citation (no leading `cd`) is judged against all of `ran`, as before.

What stays conservative: a call that moved and printed no reset line keeps the session away. 313's Calls 9 and 10 exited 1 and printed none, so a bare command run right after a failed trip elsewhere is still a stop. It is the record that says so, and the harness's rule isn't guessed.

**The mend's cause.** `CITED_REFUSED` goes into `MEND_MARKERS` as `refused` (R7), so the retrospective (`retro.py`'s `by_cause`, through `factory_records.MEND_CAUSE_NAMES`) counts harness refusals apart from missing evidence. That serves O6. The existing evidence mend prompt (`evidence_mend()`) already passes each problem's words through, so the agent reads "run it again in a response of its own".

**Prompts (R8).**

- `builder.md`: the paragraph that today says "Run each command you'll cite as its own call" gains the response rule. Its list of what stops a run, "(run in the background, or refused)", is reworded: a refused run isn't counted at all; a citation with only refused runs is a stop that says to rerun it alone.
- `reviewer-behaviour.md`: gets the same rule beside "run a cited command unpiped", and its "one you never ran, or whose last run has no exit" sentence names the refusal the same way.
- `resolver.md` is not touched (see the questions below).

**Docs.**

- `evidence.py`'s docstring:
  - *The judgement*: the latest run *that ran*;
  - *A `cd` home (305)*: rewritten for `_home_calls()`;
  - a new paragraph, *Refused runs*.
- The factory README, *Shown, not said*: its list of the rules adds "a run the harness refused before it started".
- `tests/test_modules.py`'s `EVIDENCE_NAMES`: adds `REFUSED_BEFORE_RUN`, `_refused`, `CWD_RESET`, `_home_calls` and `CITED_REFUSED`, and drops `_stayed`.

## Contracts touched

- **`evidence_problems()` is the one judge, against the record `agent` writes, never the reply's `exit:` lines (AGENTS.md, the factory).** It stays the only judge and still reads only the vouched record. It now leaves out the runs that record shows were refused, and it reads the harness's reset line, which is also in the record.
- **A record is appended, vouched, never rewritten.** Nothing writes a record. The record format is unchanged, so `factory_records.py` and the board need no new parsing (R5).
- **"A citation is judged by its latest run" (`evidence.py`'s docstring).** Refined, not redefined: it becomes its latest run that started. A run that started and returned nothing still counts (R4). The docstring says the new rule once.
- **`factory_records.py`'s copies are pinned (`tests/test_modules.py`).** `MEND_CAUSE_NAMES` is extended, not redefined, in both copies, in the same change (R7). `retro.py` reads the names through `sdlc.factory_records` and needs no edit. A record written before this change has no `refused` line, and every older line still reads as before.
- **Autopilot lands only what `verdicts` passes.** `verdicts` now passes a little more, but only two kinds of reply:
  - a reply whose citation has a run with an exit in the record;
  - a reply whose home-led citation ran at home, as the record shows.

  No `[autopilot] guards` or hold cause changes.
- **Agents that judge have no Write (AGENTS.md).** R8 edits only the prompts' text. No agent's tools change.
- **Nothing about a project or a workspace.** Test data uses `/opt/scratch/host`, `PYTEST` and the existing neutral `NAME`, never a scratch path or host from a real run. The intent's references to 313 are this repo's own changes, cited only in docstrings by number, as 305 and 300 already are.
- **The scripts run on Windows.** No new subprocess or file write. The comparisons are between placeholder strings written in POSIX form.

## Alternatives rejected

- **Count every `Exit: none` but a background run as a transient failure.** A run that started and never returned (a timeout, a lost result) would then pass on an earlier green run. The intent's constraint forbids that.
- **Recognise a refusal from `is_error` with no `Exit code` line alone.** A timeout and other harness errors have the same shape, and they did start. Matching the refusal's own words is narrower, and an unknown wording falls back to today's `CITED_NO_EXIT`, so it can't mislead.
- **Read the `result` event's `permission_denials`.** No recorded stream in this repo holds it. Nothing shows that a classifier's no-verdict is listed there. It isn't in the record either, so records already written couldn't use it.
- **Mark refusals at write time with a new `Exit:` form.** That changes a format whose copies are pinned, and 2026-12-08-19's record, already written, would still read as a stop.
- **Assume a `cd` outside the checkout never carries to the next call (the harness's behaviour).** That depends on Claude Code's working-directory rule and on which directories a session may enter. The constraint asks for a judgement from what the record shows, which is the reset line.
- **Drop the move rule and accept any `cd <path-to-clone> && X` when `X` ran anywhere.** A citation could then borrow a run made in a scratch folder or the main checkout, which 305 and 300 exist to prevent.
- **Tell agents not to write `cd <path-to-clone> &&`.** AGENTS.md asks for the placeholder in place of any home path, and the placeholder was never the fault.
- **Let a citation with only refused runs pass.** Then it would have no run in the record and no evidence behind it.

## Verification

Run by the factory, with no person present:

- `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py`: all pass, including the new R1–R8 tests and 305's two `cd` tests unchanged.
- `./check.sh`: ruff, the format check, the full pytest run and `claude plugin validate --strict`, all green.
- `uv run --group dev pytest -q -m portable`: green. These are the tests CI's Windows job runs.

For the person:

- On the next factory run whose behaviour reviewer works in a scratch folder and cites its own worktree commands as `cd <path-to-clone> && …`, `verdicts` names no evidence problem for those citations. The board shows no `hand` or reask for that reason.
- On the next run in auto mode, check the builder's evidence record: commands it cites appear as single calls in their own response. A refusal there shows up as a `refused` mend cause in `runs/mend-causes`, never as `never-run` or `no-exit`.

