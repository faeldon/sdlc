---
id: 419
slug: a-reviewer-that-could-not-run-is-asked-again
kind: spec
created: 2026-12-17
updated: 2026-12-17
---

# 419 — A reviewer that couldn't run is asked again, never a dead stop · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. In a build round, a reviewer's reply whose `opening()` verdict is `VERDICT: CHANGES` with no `- CHANGE:` line after it stops the run with way `mend`, its role in `mend`, never way `rerun`. Its problem keeps today's words (`reviews/round-<N>/<role>.md says VERDICT: CHANGES but lists no - CHANGE: line`). `test_a_changes_verdict_with_nothing_to_change_stops_the_run` (`tests/test_factory_loop.py`) is rewritten to assert `way == "mend"` and `mend == [role]`, so it fails while the reply reads as a plain problem.
2. R2. The mend of such a reply resumes that reviewer's own session (`verdict_mend()` true). Its prompt is a new `mend.md` part, `## no-change`, which asks for the whole reply again: one verdict line first, and with CHANGES at least one `- CHANGE:` line, else PASS. Its cause is recorded in `runs/mend-causes` as the new `MEND_CAUSE_NAMES` entry `change-lines`. A test runs `agent --task mend` with a stand-in `_claude()`, and fails if the prompt lacks the part's text, if the session isn't resumed, or if the recorded cause isn't `change-lines`.
3. R3. Once that mend is spent and the reply still lists no change, `verdicts` names `reask` for the role, and after the reask it names `hand`. Those are the same steps as for a reply with no verdict. A test walks the three replies through `runs/mended` and fails if any step reads `rerun`.
4. R4. In a landing round, a reviewer's `VERDICT: CHANGES` with no `- CHANGE:` line is a mendable problem in `land_verdict()`: `next` is `mend`, then `reask`, then `stop` with the ship-by-hand line. It is never read as a CHANGES review, which today leads to `arbitrate` and its "asks for no change" refusal. A test in the landing tests fails if `land-verdicts` names `arbitrate` or a bare `stop` for it.
5. R5. One pure function, `unrun_reply(calls, reply)` in `factory.py`, decides whether a reviewer's session couldn't run its commands. It reads the calls `evidence.session_calls()` gives, never the reply's claims alone. A call counts as *refused for room* only when its exit is `COMMAND_BUSY_EXIT` (75) and its output holds the line `cmd_command_run()` prints (`BUSY_RE`, either the machine's slots or memory). The reply is unrun when (a) the session started at least one shell call and every started call was refused for room, or (b) at least one call was refused for room and the reply's first line starts `UNRUN:`. Calls the harness refused before they ran (`evidence._refused()`) are not started calls. A session with no calls, a call exiting 75 without the busy line, or calls `None` (no stream) are never unrun. Each case is a test built from stream entries in Claude Code's real `tool_result` shape (`is_error: true`, first line `Exit code 75`), as `tests/fixtures/stream-bash-calls.jsonl` holds them, so the test fails if any case reads the other way.
6. R6. `cmd_command_run()`'s refusal line and `BUSY_RE` come from one constant. A test runs `command-run` past an expired wait with a stand-in `machine_slots()`, and fails unless `BUSY_RE` matches the stderr it prints, for slots and for memory.
7. R7. After each reviewer session (`--task review`, `land-review`, `mend`, `reask`, `land-mend`, `land-reask` for a role in `REVIEWERS`), `agent` updates `runs/unrun`. The file holds one line per unrun reply, `<reply path from the folder>: <k> of <n> commands refused for room`. The reply's earlier line is dropped and a line is added only when this run's session is unrun. Each version is vouched in the records ledger before it is written, as `evidence._note_unrecorded()` does for `runs/unrecorded`. Tests fail if an unrun session leaves no line, if a mend whose session ran its commands leaves the old line, or if the file is written unvouched.
8. R8. `verdicts` never counts an unrun reply as a verdict. `_rounds_at_depth()` gives `read_rounds()` the vouched unrun set (`unrun_replies(root, folder)`), and each listed reply is left out of the round's `reviews` (so the round isn't `complete`, and its PASS or CHANGES is never counted). Its problem names the reply and says its commands were refused for the machine's room. In the last round that problem is the role's mendable problem, so the stop's way is `mend`, then `reask`, then `hand`. A test with every reviewer's reply `VERDICT: PASS` and every one listed in `runs/unrun` fails if `verdicts` reads the round as reviewed or names any step but a `mend` stop for those roles.
9. R9. A `runs/unrun` the records ledger doesn't vouch for is a stop for every reply, naming the file (`UNRUN_FORGED`: remove it, then rerun). That way a line deleted by hand never lets a reply's verdict count. A test fails if an edited, unvouched file reads as nothing.
10. R10. A reviewer whose reply is not in `runs/unrun` is read exactly as today. That covers a reply whose session ran any command, ran none, or had no stream. Tests: a session with one call refused for room and one that ran, with `VERDICT: PASS` and no `UNRUN:` line, is counted as PASS. And the existing loop and landing suites pass unchanged, except the test R1 rewrites.
11. R11. A mend or reask of an unrun reply runs its session under the whole-session hold (`agent_hold(..., whole=True)`, which skips `command_slots()`). The session waits its turn for an agent's weight before it starts, up to `SLOT_WAIT`, and holds that weight while it runs. Its commands run with no `CLAUDE_CODE_SHELL_PREFIX` wrapper, so none can exit 75 for room. Past the wait it is today's `_agent_wait_problem()`, with no session, no `runs/mended` line and no `runs/mend-causes` line, so the next run of the same step waits again. Its mend prompt is a new `mend.md` part, `## unrun`: its commands were refused for the machine's room, this session holds its room, so run what its verdict rests on and give the whole reply again. Its cause is the new `MEND_CAUSE_NAMES` entry `unrun`. Tests with a stand-in `_claude()` fail if the session's env carries `CLAUDE_CODE_SHELL_PREFIX`, if `AGENT_HOLD["weight"]` is 0 during it, if an expired wait records a mend, or if the cause isn't `unrun`.
12. R12. A landing round reads unrun replies the same way: `land_verdict()` leaves a listed reply out of `reviews` and makes it the role's mendable problem, so `land-verdicts` names `mend`, then `reask`, then the ship-by-hand stop. Its `land-mend` and `land-reask` run under the whole-session hold of R11. A landing test fails if an unrun PASS counts toward `pass`.
13. R13. `holds()` treats a reviewer reply whose first line starts `UNRUN:` as holding the role's answer. That way `agent` files it rather than an earlier reply of the session. A reply with `UNRUN:` that the stream doesn't make unrun has no verdict line, so it is today's `no-verdict` mend (`unanswered()`). Tests fail if `holds()` refuses it, or if such a reply in a session with no refusal reads as anything but the `no-verdict` mend.
14. R14. `scripts/factory_records.py`'s copy of `MEND_CAUSE_NAMES` gains `change-lines` and `unrun` in the same order. `tests/test_modules.py`'s pin is the check: it fails while the two differ.
15. R15. Each of the seven reviewer briefs (`plugins/factory/agents/reviewer-{code,security,test,behaviour,ui,ux,docs}.md`) says, under *What you return*, what an exit 75 that names the machine's slots or memory means. The command never ran. Try it once more. If what the verdict rests on still can't run, reply with a first line `UNRUN: <the commands that couldn't run>` and no VERDICT line, never a guessed verdict. Check: `checks.md` section `## Reviewer briefs say what to do when no command runs`, an `sh` block that greps each brief for `UNRUN:` and exits non-zero if any lacks it.
16. R16. The docs say the new rule where the old one is stated. In `AGENTS.md`, the factory paragraph's list of the files `verdicts` reads names the vouched `runs/unrun`. `run_state.py`'s docstring names it too. The factory README's run-files listing names `runs/unrun`, and its passage on a command that exits 75 says such a reviewer's reply is not a verdict and is mended under a whole-session hold. Check: `checks.md` section `## The docs name runs/unrun`, an `sh` block that greps `AGENTS.md`, `plugins/factory/scripts/run_state.py` and `plugins/factory/README.md` for `runs/unrun`.
17. R17. `./check.sh` passes.

## Design

**The bare CHANGES (R1–R4).** Today `read_rounds()` refuses a CHANGES verdict with no change as a plain problem that no role owns, so `loop_state()` finds `set(problems) <= replies` false and names `rerun`. The fix makes it a reply problem of its role:

- `bare_changes(path)` in `factory.py`: the reply's `opening()` verdict is CHANGES and no `CHANGE_RE` line follows it.
- `verdict_unread(path)` becomes `preamble() or unanswered() or bare_changes()`. Every caller already uses it to mean "a mend may ask this reviewer again": `verdict_mend()` (resume), `_reask_prompt()`, `_land_task()`'s `land-mend`/`land-reask`, run_state's last-round loop and `land_verdict()`. So each gains the case at once.
- `verdict_told(path)` picks `no-change` for a bare reply, `verdict` for a preamble and `no-verdict` otherwise.
- `unread_problem(n, role, kind, path)` gives the problem text: the existing "lists no - CHANGE: line" words for a bare reply, `_no_verdict()` otherwise. `read_rounds()`, run_state's mendable loop and `land_verdict()` all call it, so the mendable entry is the same string as the round's problem. `replied` depends on that equality.
- `land_reviews()` leaves a bare reply out, as it leaves out one `opening()` can't read. That sends it down `land_verdict()`'s `role not in reviews` branch, which now uses `unread_problem()`.
- `MEND_MARKERS` gains `("lists no - CHANGE: line", "change-lines")`.

**The signal (R5–R7, R13).** `cmd_agent()` already holds every session's shell calls in `calls` (`_claude()` returns them for every role). Only `EVIDENCE_ROLES` get an evidence record, and this design doesn't change that. For a reviewer task, after the reply is filed, `agent` calls `unrun_reply(calls, reply)` and `_note_unrun(root, folder, target, why|None)`. `_note_unrun()` is written on the pattern of `evidence._note_unrecorded()`: line per reply, vouched before write, a note it can't vouch for left unvouched, so it reads as forged. `BUSY_RE` is built from the same format string `cmd_command_run()` prints (`BUSY_LINE`, with `{what}` either `the machine's slots` or `memory`), so the writer and the reader can't drift.

Rule (b), `UNRUN:` together with at least one refusal, lets a reviewer that got `git diff` through but had its tests refused say it can't vouch. The script still needs the stream to show a refusal before it believes that. Rule (a) catches the reviewer that ignores its brief and writes PASS anyway (411's case). `holds()` accepts `UNRUN:` so a starved reply is the one filed.

**The reading (R8–R10, R12).** `unrun_replies(root, folder)` returns `{reply rel: why}` from `runs/unrun`, or a forged marker when it isn't vouched. `read_rounds()` gets an optional `unrun` mapping (default empty, so `card_reading()`'s callers and every other reader keep today's behaviour) and skips each listed reply as it skips an unread one, with problem `reviews/<kind>-<n>/<role>.md: <why>, so its session ran nothing its verdict could rest on`. `_rounds_at_depth()` passes it. In `loop_state()`, the last-round loop adds that problem to `mendable[role]` for each listed last-round reply. `land_verdict()` reads the same mapping for `reviews/land-<n>/`. A forged note becomes `UNRUN_FORGED` in `problems`, never mendable, so its way is `rerun` with words saying what to remove.

**The way on (R11).** `agent_hold()` gains `whole: bool = False`. When it is true, `plan` is `None` and the fallback path runs as written today (weight held for the session's life, `MACHINE_HELD` set, no wrapper). `cmd_agent()` passes `whole=True` when the task is a mend or reask (build or landing) and the target reply is in `unrun_replies()`. The new `## unrun` prompt part is chosen ahead of `verdict_told()`, since an unrun reply may also be unread. `verdict_mend()` resumes for an unrun reply, so the reviewer keeps what it already read. The reask stays a fresh session behind the person's yes, as today. Because `_record_mend()` runs only after the hold is taken, an expired wait leaves the mend unspent and the stop where it was.

**Edge cases.**

- A reply both unrun and bare gets one problem, the unrun one, because the reply is skipped before its verdict is read.
- An earlier round's unrun reply that the run moved past can't happen: the stop holds the round until the reply is mended or the change is shipped by hand.
- A behaviour reviewer, which owes evidence, that is unrun is mended for unrun alone. Its evidence problems are read only for replies in `reviews`, which it isn't.
- Under the whole-session fallback (Windows, a host's deny rules, an older `claude`), no call can exit 75 for room, so no reply is ever unrun, as today.

### Boundaries

- Always: read starvation from the session's own stream, record it vouched, and mend it under a hold that guarantees room.
- Ask first: nothing new. The reask stays behind the person's yes, and autopilot never asks one.
- Never: write, move or infer a verdict for a reviewer. Never count an unrun reply as a review. Never change how a reviewer that ran its commands is read. Never add a session beyond the one mend per role per round that already runs unasked.
- Out of scope: the board's and `status`'s round counts (`factory_records.card_reading()`, `reviewed()`), which read files and would still show an unrun PASS as PASS until it is mended. The stop record they show already says why the run stopped.

## Contracts touched

- **A verdict is read only from a reply the script parses, never patched in.** It holds: an unrun reply is *left out*, never rewritten. A bare CHANGES is asked again, never turned into PASS. The only new input is a fact the script wrote from the session's stream.
- **Mend once a round for each role, reask once more behind the person's yes, then `hand`.** It holds: both new problems go through `owed`/`left`/`spent` unchanged, keyed by `mend_round()` (and by `land_mended()` for landings). The whole-session hold changes how the mend session holds the machine, not how many sessions run. That is how the intent's constraint (no paid run beyond what the mend path allows) is met.
- **`verdicts` reads no state file but the ones `AGENTS.md` lists.** This design adds the vouched `runs/unrun` to that list. That is an edit to the factory paragraph of `AGENTS.md` and to `run_state.py`'s docstring (R16), made in this change. It is a new input `verdicts` reads, of the same kind as `runs/unrecorded`: written by `agent` from the stream, vouched, and a stop when unvouched. No invariant moves, but the person should see that the list grows.
- **Records are written from the session's own stream and vouched.** `runs/unrun` follows `_note_unrecorded()`: vouched before write, a stop when the ledger doesn't vouch for it.
- **`factory_records.py`'s copies stay in step.** `MEND_CAUSE_NAMES` changes in both (R14). No other copied parser changes: `read_rounds()`'s new argument defaults to today's reading, and the board's readers aren't touched.
- **The agent with no Write.** Reviewers stay read-only. Only `agent` writes `runs/unrun`, and no reviewer brief asks for a file.
- **Machine slots.** The whole-session hold is the existing fallback, `machine_slots()` unchanged. It holds a slot under the same queue order, so a mend never jumps a landing.
- **Windows.** The new `write_text` passes `newline="\n"`. The rule can never fire on Windows, where the fallback already holds sessions whole.
- **Autopilot.** It mends but never reasks, and that is unchanged. An unrun reply under autopilot is mended once under the whole hold, then stops for the person.

## Alternatives rejected

- **Wait inside the round and re-ask automatically until slots free.** That is an unbounded number of paid sessions with no person present. The mend already gives one automatic try, and the whole-session hold makes that one try certain to have room. After it, the reask is the person's call.
- **Go straight to `reask` for an unrun reply.** That stops for the person on every busy afternoon, when one held mend would usually clear it. The intent's O3 is a run that slows down rather than stops.
- **A share of calls refused (say, half) as the signal.** Any threshold is arbitrary. A reviewer whose `git diff` ran can still judge the diff, and one that can't vouch for its verdict says `UNRUN:`, which the script believes only beside a recorded refusal.
- **Trust an `UNRUN:` line, or the reply's own words, alone.** The intent rules it out: a reply's claim about its commands is never evidence. The stream is.
- **Write a full evidence record for every reviewer and read the 75s from it.** That is seven committed records a round, with output tails, to answer a yes/no question. The one-line note costs nothing when no reply is unrun.
- **Run every review session under the whole-session hold when the machine is loaded.** That undoes 363's per-command holds for the common case. Only the re-ask of a starved reply needs the guarantee.
- **Read a bare CHANGES as PASS, or drop its verdict.** That writes a verdict on the reviewer's behalf, which the constraints forbid.
- **Raise `COMMAND_WAIT`.** It moves the cliff without removing it, and lengthens every stuck call for every role.

## Verification

- `./check.sh`: ruff check and format clean, pytest all passed with none collected-zero, `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q tests/test_factory_loop.py -k "changes_verdict or unrun"` and the landing tests named in the plan: all pass.
- `uv run --group dev pytest -q tests/test_modules.py`: the `factory_records.py` pins pass.
- `factory.py accept` on the change runs the two `checks.md` sections, each exiting 0.
- The person's, not a requirement's: on a loaded machine (or with `[machine] slots` set to 1 and a long gate holding it), run a review round with `/sdlc-factory:build` and watch `verdicts`. A reviewer whose calls all exited 75 shows as a `mend` stop. The mend waits for its slot, then returns a verdict that rests on commands that ran, and the round goes on without `/sdlc:ship`.

