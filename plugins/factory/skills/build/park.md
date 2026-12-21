# Build — a park

Read when `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or
`verdicts` names `parked` or a `stop` whose `way` is `parked`. Each section adds to the step of
`SKILL.md` it names; its step 2 is the loop's, in `SKILL.md`'s Step 3.

## Step 0

`start` also gives `parked`: the park a host's busy answer left (`runs/parked.md`: its `resource`,
`holder`, `retry` and `deadline`, the deadline cut to the base branch's `[park] deadline`), with
`expired`, whether the deadline has passed; null with none.

## Step 3

**On a rerun whose `start` gave a `parked` with `expired` true,** clear that park after the yes and
before the first `verdicts`, so the build is gated again rather than stopped again on the old
deadline:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --clear
```

It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
which reads the park as it stands.

### A busy gate, or an agent that parked

A gate the host answered busy (the base branch's `[park] exit`), or that waited longer than its
bound for a slot, prints `verdict` `BUSY` and records no attempt: it parks the change instead, and
the next `verdicts` names `parked`. An `agent` that prints `parked` (exit 0) started no session:
memory pressure from outside the factory held it, and it parked the change the same way. It is no
failure and no reply: go back to step 2.

### The `parked` step

- **`parked`**: the host's check said a resource it needs is held, or an agent step met
  memory held outside the factory (`parked`: the `resource`, its `holder`, the next `retry`
  and the `deadline`, which the host's answer never moves). Start no agent and run no gate:
  wait for the retry, with `run_in_background`, then go back to step 2.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --wait
  ```

  It returns at the retry, at the deadline, or as soon as the park is gone, writing nothing.
  Past the deadline, `verdicts` names a `stop` whose `way` is `parked`.

### A stop whose `way` is `parked`

**A stop whose `way` is `parked`** is a park past its deadline: report it, naming the resource and
its holder, and leave it. The person frees the resource and reruns `/sdlc-factory:build NNN`, which
clears the expired park after its yes.
