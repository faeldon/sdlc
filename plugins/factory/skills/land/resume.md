# Land — where the loop stops, and resuming the train

Read when Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context
summary has happened. Its sections add to `SKILL.md`'s Step 3.

## Where the loop stops

**The loop stops at the first of these**, exits, and changes nothing more: an ejection whose
`cause` the loop doesn't take itself, as it takes `gate` in autopilot's train and `marshal` (`review`: a reply still unreadable after its one mend, acceptance checks failing or
running out of time as stacked, or, in autopilot's train, a landing review that kept a change;
`refusal`: a landing command's own; `patch`: a change the train patched in place that would open a
fourth round, loops, or changed the terms the landing showed), a train `stop`
(the base branch moved past `land.moves`, the first change at fault twice in a row, a worktree
gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
the yes, and the read-only list or the approver didn't clear it: the reason says which), a
`commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
deploy that stopped (the change has landed, and `sdlc.py close` ran its deploy once and never
runs it again: report the stop's `reason` and `way_on` as they are; the reason says how it ended
and its own last line, and `sdlc.py status` shows its kept lines, stdout's then stderr's, as
printed. The person does what they say, then runs `sdlc.py deployed <NNN>`, then
`/sdlc-factory:land` again; the JSON's `deploys` lists each close's deploy, `deploying` or
`stopped` or done), a
command that refuses or an agent session that fails, a cancel, or the same step named twice with
nothing changed.

**A landed change's `finish`.** A change whose `Close` reached the base branch while its close
stopped (a `gh` call GitHub refused, a worktree that wouldn't go) is recorded landed with its
worktree standing, and the train's next step is `finish`, before any other: `land <NNN> --close`
runs `sdlc.py close <NNN>` again on the landing's yes, pushing nothing twice. One that stops again
stops the loop: report its `reason` as it is, which names the change, that it has landed, the
steps left and close's own refusal, and its `way_on`, `/sdlc-factory:land` again or `/sdlc:close
<NNN>`. A deploy or cleanup the yes didn't name stops it for `/sdlc:close <NNN>`, which asks.
One whose `Close` the base branch no longer holds, moved back by hand, is never finished: the
reading stops the train, and `land <NNN> --close` refuses, naming the change and the lost commit,
with nothing merged or closed again; report its way on, the `Close` put back on the base first.
`train --stop` leaves such a change as it is, in its `left_unfinished`.

**A record the script didn't write stops the train.** Each `gate`, `build` and `accept` record,
`build/land-accept.md` too, is vouched for by the script in its records ledger (in the git common
dir) as it is written; one it didn't write is never a verdict: `land` refuses the change and the
train stops, naming the file. Remove it and run its gate or checks again. It guards against an
agent's Edit and Write tools, not a shell command reaching the git common dir.

**A `wait` stop is no failure.** Where the base branch lands through pull requests, a proposed
change makes the train's next step `wait`. The loop reads its pull request once a minute, through
`close --check`, for up to an hour. Then it exits 0 with `stopped.next` `wait`, naming the pull
request (`pr`, its `number` and `url`) in its `reason`. The JSON's `proposed` lists each change
waiting so. Report it as waiting on GitHub, never as a stop to fix: the person (or a teammate)
merges it, or GitHub's auto-merge does, then `/sdlc-factory:land` again finishes it. A stale one
(the base moved since it was proposed) is never pushed again by the train: say the `way_on`, which
names `/sdlc:close <NNN>` for bringing it up to date behind its own question. A pull request closed
unmerged is a stop like any other, with close's two ways on, and nothing is put back.

**The marshal.** With two or more changes live, the train calls the marshal (step `marshal`,
`agent <NNN> --task marshal`, a fresh session on opus) to plan the order before anything stacks,
and again before a change's second patch round, on a failure two changes keep trading, before a
second resolution of a change's conflict, and before a red tip is bisected. The next reading
checks its ruling, records it in `runs/marshal-<k>.checked.md` beside the reply, and acts on it:
a new order re-stacks the live changes and gates them again; a put-back is an `eject` with
`cause` `marshal`, which the loop makes itself, the change's reason naming `/sdlc-factory:build
<NNN>`, then `/sdlc-factory:land <NNN>`; a `STOP` is a train `stop`, its reason the marshal's
`WHY`. A ruling the script refuses, or no reply (a session that failed never stops the loop),
takes the rule's own step. A reply the records ledger doesn't vouch for stops the train, naming
the file, as a forged gate record does. Report each call from the exit JSON's `marshal`: its why,
change, ruling and outcome. Beside its ruling the marshal may add a change that became ready
while the train ran (604); the script adds only one with no signal, which lands `by=auto
joined=mid-train`. Report each addition from the exit JSON's `joined` (the changes that joined,
in order) and `next` (each change proposed for the next landing, with why), each by name.

## Resuming

A rerun of this skill finds the train under way (Step 0). With `running: true`, a loop is still
landing it: say so and stop. Otherwise its reading's `next` says what the person's rerun asked
for, and this skill runs that one command, then the loop again in the background:

- `eject`, any `cause` but `gate` or `marshal`: the person chose to leave the change out and go on:

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
  ```

  Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
  ejection, carrying the code of each patch round the train ran on it; where that code won't
  apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
  it was, the refusal naming the `git -C <worktree> reset --keep <sha>` that puts it back by hand
  before this step runs again. A running or stopped round's edits, and anything else uncommitted
  outside the change's folder, come back uncommitted on the pre-train commit, never committed (the
  output's `edits` names their tree and paths); where they won't apply there, `--eject` refuses
  naming each path, nothing moved, for the person to change or discard them in the worktree before
  this step runs again. `--stop` reports either as a problem for that change whose way on is that
  reset by hand, never an eject. Every put-back keeps the landing's records and the train's patch rounds, and a patch
  round built since the change's own commit is amended into it at its next `commit`. A `cause` `patch` has these two ways on and no other: leave it out and go on, then
  `/sdlc-factory:build <NNN>` opens the person's own patch round on it; or `train --stop`. The
  train never opens another round on it. A `cause` `refusal` reads `eject` only while nothing
  in the change's worktree changed since it refused, its reason saying so: once the person fixed
  the cause there, the rerun's reading goes on at the step that refused, with no ejection and no
  new question, and the loop takes it. A change ejected for
  changes its landing review kept goes back to `/sdlc-factory:build <NNN>`, whose patch round
  builds them, then lands; otherwise the person lands it later with
  `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
  says `ship it by hand`.
  One whose acceptance checks only ran out of time (`timed_out`, each with its limit) had a rerun
  of them first in the stop's way on, since nothing was found wrong with it. When the person asks
  for that, run `factory.py accept <NNN>` instead of the `--eject`, as `SKILL.md`'s Step 3 says,
  behind the harness's prompt, and never unasked: a check can be a paid build. Once it passes, the
  loop goes on with the change and lands it with no ejection. Timed out again, say so, and that the
  limit can be raised: `[checks] timeout` on the base branch, or a `Timeout: <seconds>` line in the
  check's section, which makes it a changed check.
- `stop`: every change not landed goes back to its pre-train commit, and the train ends; then
  Step 4, without the loop:

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --stop
  ```

- `reask`: a landing reply from each role in the reading's `verdict`'s `reask` still won't read
  after its one mend. Show the stop's reason, then ask the person with `AskUserQuestion`, `header`
  the skill's name, three answers in this order: `ask it afresh` (one fresh session of each role,
  a paid run), `leave <NNN> out` and `stop the train`. Nothing is written before the answer, and
  dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
  role, in the background, all together, behind the harness's prompt (a paid run, so no rule
  grants it):
  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
  then Step 4 without the loop. A reply that still won't read after its reask stops the landing
  round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
- `accept` (checks not cleared: show the person the stop's reason, which names each command), or
  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
  <NNN>`) as `SKILL.md`'s Step 3 and `cases.md` say, behind the harness's prompt; the cases never run again once run, since each
  run is paid.
- `wait`: the loop reads the pull request again, once, and finishes the change when GitHub has
  merged it, then goes on to the next. A rerun with nothing merged reads it once and waits again.
  `train --stop` leaves a proposed change as it is, out of the train, naming `/sdlc:close <NNN>`
  (its `left_proposed`), and `train --eject` refuses one; it leaves a change handed to a direct
  close the same way (its `left_direct`, `pr.md`).
- `finish`: the loop runs it on the yes, as *A landed change's `finish`* above says.
- anything else: the loop takes it.

Then `train --run` with `run_in_background`, as `SKILL.md`'s Step 3 says.

## After a context summary

**After a context summary, and before answering "what's next",** read the train again (Step 0's
`train`) and the sweep: the loop's exit may have been summarised away. A train under way whose
loop isn't running (`running` false) is resumed as above.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
```

It lists each change still at `stage: build`, never a landing's, and writes nothing. For each
change it lists `stalled: true`, its build's supervisor owes the step it names: say so, and that
`/sdlc-factory:build <NNN>` reads `verdicts` for it and takes the step `verdicts` names. This
skill takes no build step.
