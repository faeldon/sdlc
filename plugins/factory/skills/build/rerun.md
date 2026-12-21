# Build — a restart, an upgraded run, a reask and Fable

Read when the arguments hold `--model fable`, or `start` gives a `restart`, `upgraded`, `reask` or
`fable`. Each section adds to the step of `SKILL.md` it names; its step 2 is the loop's, in
`SKILL.md`'s Step 3.

## Step 0

**Fable, on the person's word alone.** With `--model fable` among the arguments, run `start` with
it, in Step 0 and in a seed's Step S4 in `seed.md` (`start <id> --for build --model fable`):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <NNN> --for build --model fable
```

`start` then shows the run with its builder on Fable at both depths, at the `[effort] fable` effort,
and gives `fable`: `chosen` true, the `round` its record names, its `roles` and the `preview` its
yes carries. It writes nothing for it: `fable` records it after the yes (Step 3, below). It refuses,
writing nothing, under autopilot, for a spec, and when the run's next builder session would be
resumed rather than new (a change at `stage: build`, an upgraded run, a reask), since Fable starts
only with a new session: show the refusal and stop. On a `restart`, `start` gives `fable` without
the flag too, with `offered` (false only while the base branch's `[models]` already puts the builder
on Fable), `recommended` and its reasons, `why`, for Step 2's `yes, on Fable`. Never pass the flag
unasked, and never under autopilot.

**An escalated change can go back to the factory.** At `stage: test` with a `decision.md` that opens
`DECISION: ESCALATE`, `start` gives a `restart` object instead of a refusal: `archive`, the name the
old decision will be kept under (`decision-<n>.md`, never written over), `round`, the round the new
build will be (the new run's first, so its round limit and the gate's fixes count from there),
`reconsider`, whether the decision has a `## Reconsider the approach` section, and `reasons`, its
text. Nothing is written yet. A test change with no decision, or one that won't read, is refused.

**A run upgraded to Tier 2 part way** (see `upgrade` in `answers.md`) is named by `start`'s
`upgraded`, its `round` (P, the upgraded run's first), the `decision` that upgraded it and the
person's `answer`; null otherwise.

On a run stopped at `stage: build` whose reading names a stop with `way` `reask`, `start` also gives
`reask`: its `round` and the `roles` to ask afresh, each one fresh session, a paid run, which its
`question` and `preview` name; no `reask` field otherwise.

## Step 1

With `upgraded`, show first, naming the change: that it was upgraded from Tier 1 to Tier 2 before
round `round` on the person's answer to `decision` (`answer`, word for word), that the draft
specifies the whole change, the build so far included, and that the builder that built it is
resumed for round `round`, rewriting `plan.md` against the spec before it builds.

With a `restart`, show first, naming the change: the decision's first reason, its `## Reconsider
the approach` section word for word (or that it has none), and the decisions still assumed in its
`decisions.md`, with the defaults the approver settled named apart as its calls, never as
assumed (an escalated default is a common reason to escalate, and the person may want to
answer it before the rebuild); then that `decision.md` will be kept as `archive`, and that the
builder starts afresh at round `round`, told the approver's reasons.

## Step 3

**After a yes that named Fable** (a question asked with `--model fable`, or `yes, on Fable` on a
restart), record it first, before `restart`, `write-spec`, `stage` or `hold`; for a seed, right
after `open-seed`, with the change's number:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable <NNN>
```

It appends `FABLE: <round>` to the change's `runs/fable.md`, vouched, the round `start` showed, and
writes nothing else; from then on, each new builder session of that run starts on Fable, and a
resumed one keeps the model it started with. It refuses, writing nothing, in an agent's session,
under autopilot, and wherever `start --model fable` refuses: show the refusal and stop. A plain
`yes` runs no `fable`, and the run's builder stays on its configured model.

On an upgraded run whose `verdicts` said `written` true (a rerun after the spec was copied), run
only the moves still owed: no `write-spec`, `stage design` only while the change is at `stage:
plan`, then `stage build`.

With a `restart`, run `restart` in place of `write-spec` and the `stage` moves: it writes
`build/round-<R>.restart.md`, renames `decision.md` to `decision-<n>.md` and sets `stage: build`,
in that order, and a rerun finishes one cut short. When the yes came with words, first write them
at the end of `decisions.md` (`Write` it with a `# Decisions` heading first when it doesn't exist)
as `- [x] R<n> (person, restart): <their words, as they gave them>`, `<n>` one past the highest
`R` there, and pass `--words R<n>`; without words, leave `--words` out. The words never go on the
command line, only their id.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py restart <NNN> --words <R1>
```

Then go to step 2: `verdicts` names `build` at round `<R>`.

**On a rerun whose `start` gave `reask`,** the yes approved asking each of its `roles` afresh: after
the yes and before step 2, run one for each role, in the background, all together, then go to step 2
once each has exited:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
```

Each is a fresh session of that role, told its own task for the round and what the script found
in its last reply, and its reply is written over the old one. It refuses, running nothing, a role
`verdicts` no longer names; a refusal or a `problem` is reported, and step 2 reads the run as it
stands. Never run a reask `start` didn't show.
