# Build — a restart, an upgraded run, a reask, a stopped step and Fable

Read when the arguments hold `--model fable`, or `start` gives a `restart`, `upgraded`, `reask`,
`stopped` or `fable`. Each section adds to the step of `SKILL.md` it names; its step 2 is the loop's,
in `SKILL.md`'s Step 3.

## Step 0

**Fable, on the person's word alone.** With `--model fable` among the arguments, run `start` with
it, in Step 0 and in a seed's Step S4 in `seed.md` (`start <id> --for build --model fable`):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build --model fable
```

On a refusal, show it and stop. On a `restart`, `start` offers Fable without the flag too, for Step
2's `yes, on Fable`. Never pass the flag unasked, and never under autopilot.

A `restart` is a change whose decision was ESCALATE going back to the builder; `upgraded`, a Tier 1
run the person's answer made a Tier 2 part way; a `reask`, one paid session for each role whose reply
still can't be read; `stopped`, the step whose session the person stopped (its `role`, `task`,
`round` and `at`), which the yes runs again.

## Step 1

With `upgraded`, show first, naming the change: that it was upgraded to Tier 2 before round `round`
on the person's answer to `decision` (`answer`, word for word), and that the draft specifies the
whole change, the build so far included.

With a `restart`, show first, naming the change: the decision's first reason, its `## Reconsider
the approach` section word for word (or that it has none), and the decisions still assumed in its
`decisions.md`, with the defaults the approver settled named apart as its calls, never as
assumed: the person may want to answer one before the rebuild.

## Step 3

**After a yes that named Fable** (a question asked with `--model fable`, or `yes, on Fable` on a
restart), record it first, before `restart`, `write-spec`, `stage` or `hold`; for a seed, right
after `open-seed`, with the change's number:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable <NNN>
```

On a refusal, show it and stop. A plain `yes` runs no `fable`, and the run's builder stays on its
configured model.

On an upgraded run whose `verdicts` said `written` true (a rerun after the spec was copied), run
only the moves still owed: no `write-spec`, `stage design` only while the change is at `stage:
plan`, then `stage build`.

With a `restart`, run `restart` in place of `write-spec` and the `stage` moves. When the yes came
with words, first write them at the end of `decisions.md` (`Write` it with a `# Decisions` heading
first when it doesn't exist) as `- [x] R<n> (person, restart): <their words, as they gave them>`,
`<n>` one past the highest `R` there, and pass `--words R<n>`; without words, leave `--words` out.
The words never go on the command line, only their id.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
```

Then go to step 2.

**On a rerun whose `start` gave `reask`,** the yes approved asking each of its `roles` afresh: after
the yes and before step 2, run one for each role, in the background, all together, then go to step 2
once each has exited:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
```

A refusal or a `problem` is reported, and step 2 reads the run as it stands. Never run a reask
`start` didn't show.

**On a rerun whose `start` gave `stopped`,** the yes approved running the stopped step again: after
the yes and before step 2, spend the person's stop, then go to step 2, which names that step:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rerun <NNN>
```

On a refusal, show it and stop. Never run `rerun` without that yes, nor for a `start` that gave no
`stopped`.
