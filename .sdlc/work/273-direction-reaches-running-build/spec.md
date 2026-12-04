---
id: 273
slug: direction-reaches-running-build
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 273 — A person's direction reaches a running build, and an answered decision is never raised again · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

1. **R1. A direction is a ticked `R` line in the ledger file, never a ledger entry.** The person's
   words for a running build are kept in the change's `decisions.md` as
   `- [x] R<n> (person, direction): <their words>`. `<n>` is one past the highest `R` in the file,
   the same id space `(person, revise)`, `(person, restart)` and `(person, fix)` use. A new
   `read_directions(folder)` returns these lines in order, each as `{"id", "words"}`.
   `read_ledger()` never returns them, and `decisions` files nothing from them.
   `test_a_direction_line_is_read_and_never_a_ledger_entry` (`tests/test_factory_decisions.py`)
   fails if `read_ledger()` lists one, if `decisions` writes a `D` line for one, or if
   `read_directions()` misses one.
2. **R2. Every builder step carries the directions its session hasn't seen.** Every prompt
   `agent` writes for the builder carries, verbatim, each direction not yet delivered to the
   current builder session (R3), as a new `common.md` part `direction`. That covers the `build`,
   `rework`, `fix`, `decided`, `direct` (R4) and builder `mend` tasks. A fresh builder session (the
   round-1 `build`, or a restart's round) is given every direction in the file.
   `test_a_direction_written_mid_run_is_in_the_next_builder_prompt` (`tests/test_factory_agent.py`)
   writes a direction after round 1's report and fails if the `rework` prompt lacks its words,
   or if the prompt after that one repeats them.
   `test_a_restarts_fresh_builder_is_told_every_direction` fails if a restart's build prompt lacks
   one delivered before the restart.
3. **R3. The round that read a direction says so, in a record the script writes and vouches
   for.** Once `agent` has filed a builder reply whose prompt carried directions or re-answered
   decisions (R6), it writes `build/round-<N>.directed.md`, `N` being the round of the report the
   reply went to. The record holds one `DIRECTED: <id>` line for each, `R<k>` or `D<k>`, and is
   vouched in the records ledger before it is written, as `round-<N>.answered.md` is
   (`RECORD_GLOBS` gains it). A later delivery in the same round adds to the record and vouches
   it again. A direction is delivered to the current session when a vouched record in a round at
   or after the session's first round names it. An upgrade resumes the session, so it starts no
   new count. A missing or unvouched record counts as no delivery, so the words are sent again.
   `test_a_delivered_direction_is_recorded_and_vouched` fails if the record is missing, unvouched,
   or names an id the prompt didn't carry. `test_an_unvouched_directed_record_delivers_nothing`
   fails if a hand-written record stops the words being sent.
4. **R4. A direction with no builder step ahead gets one: `direct`.** When a direction is
   undelivered (R3) and `verdicts` would otherwise name `gate` or `parked` (a build no review has
   started on) or `approve`, it names `direct` instead. `review` and `arbitrate` wait, so a round
   in flight finishes, and the next `rework` carries the words. `agent --task direct` resumes the
   builder. Its report goes where a `decided` reply's goes: added to an unreviewed round's report,
   else `build/round-<R+1>.md`. That round is gated again before any reviewer reads it, and is
   reviewed by the run's whole list, never an answer's narrowed one. `direct` is in `STEPS`, and
   the README's *The loop's states* has its row. `test_verdicts_names_direct_for_an_undelivered_direction`
   (`tests/test_factory_loop.py`) fails if `approve` or `gate` is named over an undelivered
   direction, if `review` or `arbitrate` is interrupted for one, or if a direct round skips its
   gate. `test_every_step_has_a_row` (`tests/test_factory_park.py`, as it stands) fails on a
   missing row.
5. **R5. A builder's re-raise of a decided line is never filed as open.** `decisions` already
   matches a raise to a ledger line by exact text or by first line. It also takes as the same
   decision a raise from the same raiser role (the source's round ignored) of the same kind,
   whose two or more options and `WHY` are the same as those of a line the person or autopilot
   decided. Such a raise is filed as nothing. `decisions` names it in a new `reraised` list as
   `{"id", "source"}`, and it is never in `pending` or `assumed`.
   `test_an_answered_decision_raised_again_is_not_filed` (`tests/test_factory_decisions.py`)
   gives a decided round-1 builder line and a round-2 builder raise with reworded text and the
   same options. It fails if a new `D` line appears, if `pending` names one, or if `reraised`
   doesn't name the decided id. `test_a_reraise_matches_only_its_own_raiser` fails if a
   reviewer's raise matches a builder's decided line.
6. **R6. The builder that re-raised an answered decision is told the answer, and the person is
   asked nothing.** Suppose the builder's newest report, in a round not yet reviewed, holds a
   raise R5 matches to decided line `D<k>`, and no directed record (R3) of that round names
   `D<k>`. Then `verdicts` names `direct` before `gate`, and the `direct` prompt says
   `D<k> is decided in decisions.md: <answer>. Build on it; never raise it again.` (a new
   `decided.md` part, `again`). It is one delivery a round for each id, so a third raise moves
   the run on. `test_a_blocking_reraise_resumes_the_builder_with_the_answer` fails if `decide`
   is named, if the prompt lacks the answer, or if a second `direct` is named for the same id in
   the same round.
7. **R7. A resumed builder is told the ledger's answers stand.** The `decided` prompt's `main`
   part adds `Every other ticked line in decisions.md is settled: build on it, never raise it
   again.`, as `build.md`'s `upgraded` part already says.
   `test_the_decided_prompt_says_every_answer_stands` fails without it.
8. **R8. Reviewers, the arbiter and the approver are told the directions the build followed.** A
   `review` or `arbitrate` prompt for round `N` carries each direction a vouched record of a
   round up to `N` (in this run) names. An `approve` prompt carries each one the run delivered.
   Each comes as a new part (`review.md` `directed`, `arbitrate.md` `directed`, `approve.md`
   `directed`) that names its id and words, and says it is the person's word and not a finding
   to undo. `test_reviewers_arbiter_and_approver_are_told_the_directions` fails if any of the
   three prompts lacks a delivered direction's words, or carries an undelivered one.
9. **R9. A direction that departs from the approved spec becomes a decision, never a spec edit.**
   The `direction` part (R2) tells the builder three things. A direction inside the spec (or a
   Tier 1's Approach) is built to. One that contradicts a numbered requirement is raised as a
   `[blocking]` decision naming both ids, its first option `follow R<k> over R<n>`. It never edits
   `spec.md`. `agents/builder.md` says the same under *Decisions that aren't yours*.
   `test_the_direction_part_says_a_departure_is_a_blocking_decision` fails if the part or the
   agent file drops the rule. `test_move_is_named_only_on_a_move_answer` (as it stands) still
   passes, so no direction moves a requirement.
10. **R10. The supervisor writes a direction only as the person gave it, only for a change still
    building.** The build skill says how to handle words the person gives for a change at
    `stage: build` that answer no pending question. The supervisor writes them as R1's line at
    the end of that change's `decisions.md` with `Edit`/`Write`. It says back which change they
    are for and that they reach its builder at the next builder step. It asks which change when
    the words don't name one. It never puts the words on a command line, and never writes words
    the person didn't give. At `stage: test` it writes none: it points to `/sdlc-factory:decide`,
    or to a restart's `yes, <words>`. The skill runs `direct` as it runs `decided`, through
    `factory.py agent <NNN> --task direct`, with its `Bash(...)` rule.
    `tests/test_skills.py` as it stands fails on a missing or unused rule, or a second WAIT.
    `test_the_build_skill_writes_directions_as_the_persons_line` (`tests/test_factory_docs.py`)
    fails if `SKILL.md` stops naming `(person, direction)` and `--task direct`.
11. **R11. Autopilot holds a change at `direct` and starts no agent for it.** `autopilot.py` is
    unchanged. A `direct` reading falls to its existing `the loop can't take the step` hold.
    `test_autopilot_holds_a_change_at_direct` (`tests/test_autopilot.py`) fails if the loop runs
    any command for it.
12. **R12. The board places `direct` at the rework position.** `board.py`'s `AT` maps `direct`
    to 4, labelled `directed`, so a card mid-direction keeps its track.
    `test_a_direct_step_sits_at_rework` (`tests/test_board.py`) fails without it.
13. **R13. The docs say what the code now does.** These are checked by a `checks.md` section,
    `The docs name the direction step`, whose `grep -q` lines pass only while:
    - the factory README names `(person, direction)`, the `direct` step and
      `build/round-<N>.directed.md`;
    - AGENTS.md's factory paragraph names the vouched directed records among what `verdicts`
      reads;
    - `run_state.py`'s docstring names the directed records too.

## Design

**Where the words live.** A direction is one more ticked `R` line in `decisions.md`, beside the
`revise`, `restart` and `fix` lines the factory already reads by their own regexes
(`REVISION_RE`, `RESTART_WORDS_RE`, `landing.FIX_WORDS_RE`). `LEDGER_RE` needs `D\d+` and a
`blocking|default|look` kind, so the ledger already reads past an `R` line and no reader of `D`
lines changes. The new code is `DIRECTION_RE = ^- \[x\] (R\d+) \(person, direction\): (.+?)\s*$`
and `read_directions()`. The words reach an agent only through its prompt, filled from the file,
never through argv: `agent --task direct` takes no id at all.

**Who has seen what.** The builder is one resumed session from its first round until a restart,
which starts a fresh one (`restart_state()`; an upgrade resumes the same session). Delivery is
the vouched `build/round-<N>.directed.md` (R3). A helper `delivered(folder, first)` returns the
ids named by records of rounds `>= first`, where `first` is the restart's round, else 1. The
undelivered directions are `read_directions()` minus those ids. The record is written after the
reply is filed, from the list computed before the session starts, so words written mid-session
are left for the next step. Like `record_answer()`, it is appended to the records ledger
(`_vouch()`) before it is written. It follows `answered.md`'s shape: one `DIRECTED: <id>` a line,
no report hash, since what it proves is only that the prompt was sent.

**The prompt.** `_task()` already appends `check_line()` to every builder prompt; the `direction`
part goes in the same place, so `build`, `rework`, `fix`, `decided`, `mend` and `direct` all
carry it from one place. `PROMPT_PARTS` gains `common.direction` (`ids words`, filled as one
`R<k>: <words>` line each), `decided.again` (`decided answer`), and `directed` parts for
`review`, `arbitrate` and `approve`. `direct` is a task of its own in `TASK_PROMPTS`, reading
`common` and `decided`; its body is the `direction` part plus any `again` parts. `TASK_STEP`
maps `direct` to `direct`, and `RESUMES` gains it. Its cost purpose follows `ROUND_PURPOSE`, as
`decided`'s does.

**The loop.** `run_state.loop_state()` gains one reading, `out["directing"]`, which holds the
undelivered direction ids, plus the `D` ids R6 re-answers for the newest unreviewed builder
report. It names `direct` in three places:

- in the `waiting` branch, before `parked` and `gate`, when `directing` is non-empty;
- in the final `else`, before `approve`, when `directing` is non-empty;
- for R6, also before `gate`.

`review` and `arbitrate` are untouched. After a `direct` reply is added to an unreviewed round's
report, `snapshot` runs as after any builder report, and the round's gate is no longer current,
so `gate` comes next (the path `fix` already takes). A reply to a new `round-<R+1>.md` is an
unreviewed round with no answered record, so `run["answered"]` gives the whole list. The
reading reads only what `verdicts` already reads plus the vouched directed records. Both are
round records under `build/`, like the answered records it already reads.

**Re-raises.** `cmd_decisions()` keys `by_alts` on `(source, kind, options, why)`, where `source`
is `builder round N`. A builder resumed in a later round, re-raising with the same options and
new words, misses that key and gets a new `D` line, which is how a decided question reaches the
person twice. The fix is a second key, `(role, kind, options, why)`, with `role` the source
before ` round`. It is tried only against lines that are `decided` (by the person or autopilot)
and only for two or more options, the same floor nit 2026-11-20-8 set. A match is filed as
nothing and listed in `reraised`. A shared helper, `reraise_of(ledger, raise)`, lives in
`factory.py` (`run_state.py` calls it, so it stays there by `tests/test_modules.py`'s rule).
`loop_state` uses it to find R6's re-answers in the newest builder report. A raise reworded
*with* new options is not caught: the script never judges whether two questions mean the same.
R7's prompt line and `builder.md`'s existing rule are what stand against that.

**Departures.** A direction is the person's word, but it is not a revised spec: nothing in a run
edits an approved `spec.md` but `move`, on a blocking answer. R9 turns a departing direction into
a blocking decision whose answer is the record. Its `decided` resume (or `move`, when the answer
is a move) follows as it does today.

**The supervisor.** `skills/build/SKILL.md` gains a short section after `decide`: *Words for a
running change*, R10's rule. It gains one `Bash(...)` rule for `--task direct` and a `direct`
bullet in step 2's list, as `decided`'s is. It needs no new WAIT: the run's yes covers it, as
the person's answers to `decide` are written after that yes today. The skill writes only the
person's own words, as it already does for `→ decided:`.

**Edge cases.** A direction given at `stage: test` is refused by the skill (R10). Words written
there by hand are picked up by a restart's fresh session, which gets every direction (R2). A
direction given while the run is stopped waits for the rerun's first builder step, or `direct`.
Two directions before one step go in one prompt, in id order. A direction that contradicts an
earlier one is the builder's to follow as the later word; the reviewers see both (R8).

## Contracts touched

- **Words never go on a command line** (the factory's rule; `REVISION_RE`'s comment). `agent
  --task direct` takes no argument but the change; every word comes from `decisions.md` into the
  prompt.
- **No agent writes the person's answers or directions.** Only the supervisor writes the
  `R` line, from what the person said (R10). The `directed.md` record is the script's, vouched.
  No agent that judges gains Write.
- **`verdicts` decides from the rounds alone, and reads no state file but `runs/mended` and the
  vouched `runs/parked.md`** (AGENTS.md). It already reads `decisions.md` and the vouched
  `answered.md` round records, which AGENTS.md's sentence omits. This design adds the vouched
  `directed.md` round records, of the same kind, and corrects that sentence to name both (R13).
  It reads no clock and no new state file.
- **Records the script vouches for.** `directed.md` is in `RECORD_GLOBS`, appended to the records
  ledger before it is written, and read only while vouched. If `sdlc`'s `factory_records.py`
  holds a copy of `RECORD_GLOBS`, the pinned copy moves with it.
- **No agent edits an approved spec.** R9 routes a departure to a blocking decision; `move` stays
  the one edit, on the person's answer.
- **`STEPS` and the README's table bound every step** (`tests/test_factory_park.py`). `direct`
  gets a row, bounded by `AGENT_TIMEOUT`.
- **Prompts are the plugin's text, matched to `PROMPT_PARTS`.** Every new part is declared there,
  or `_prompt_file()` refuses the task.
- **Skills** (`tests/test_skills.py`). The build skill keeps exactly one WAIT and gets one new
  `Bash(...)` rule for its one new command, written as it runs. Writing an `R` line after the yes
  is a write the run's approval covers, like `→ decided:`; it is not a new write before a WAIT.
- **Autopilot** (`[review] sensitive`). `autopilot.py` and `landing.py` are not edited.
  Autopilot holds on `direct` through its existing unknown-step hold (R11), so it never acts on a
  person's words it can't ask about.
- **`run_state.py`'s module rule.** `reraise_of()` and the delivery helper are called from both
  `factory.py` (`decisions`, `agent`) and `run_state.py`, so they live in `factory.py`.
- **Windows.** Every new `write_text` passes `newline="\n"`.

## Alternatives rejected

- **A separate direction file read every step** (open question 1). It would be a second place
  the person's words live, beside the `R` lines `revise`, `restart` and `fix` already keep in
  `decisions.md`. It would also need its own delivery marker, and the file is committed with the
  change either way. One file, one id space.
- **Stretching `restart --words` to a running build.** A restart throws the build away and starts
  a fresh session: the cost the intent names.
- **Breaking into a review or arbitration in flight to deliver a direction.** The round's partial
  replies would be read against a build that changed under them. Waiting for the round costs at
  most one round, and the next `rework` carries the words.
- **Letting a direction revise `spec.md` mid-run.** `revise` is the spec-writer's before the yes;
  after it, nothing but `move` edits the approved spec. A departure as a blocking decision keeps
  the person's yes the one record of a changed requirement.
- **Matching a re-raised decision by meaning**, through an agent, or the arbiter, weighing whether
  two questions are the same. That is judgment in the script's place, and a wrong match silently
  drops a question the person should see. The script matches only what it can tell exactly; a
  reworded question with new options still reaches the person.
- **The builder citing `(answered D<n>)` on a re-raise.** A builder that knew the line was
  answered wouldn't raise it. The failure is the builder not knowing, so the citation would rarely
  appear when it is needed.
- **Narrowing a direct round's review as an answer's round is.** A direction may change anything;
  only the whole list reads it safely.
- **Teaching autopilot to follow a direction.** Autopilot runs with the person away. A line
  written by hand under it is held for the person, never acted on unseen.

## Verification

```bash
./check.sh
uv run --group dev pytest -q -n auto tests/test_factory_decisions.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_factory_docs.py tests/test_autopilot.py tests/test_board.py tests/test_skills.py
uv run --quiet --script plugins/factory/scripts/factory.py verdicts <NNN> --head <head>
```

Healthy: `check.sh` exits 0 (ruff, format, the suite, `claude plugin validate --strict`); the
named files pass; `verdicts` on a change with an undelivered direction at a would-be `approve`
prints `"next": "direct"`; `checks.md`'s *The docs name the direction step* exits 0 and leaves the
tree unchanged.

The person's: a real factory run in a host, a paid run. Give a direction mid-review (for
example, "keep the screen in this change"), and check that:

- the next `rework` prompt in `runs/` and the builder's report show it was followed;
- `build/round-<N>.directed.md` names it;
- the `decide` dialog never asks a question the ledger already answers.
