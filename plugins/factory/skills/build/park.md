# Build — a park

Read when `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or
`verdicts` names `parked` or a `stop` whose `way` is `parked`. A park is a wait for a resource the
host's check, or the machine's memory, says is held: no failure, and no reply. Its step 2 is the
loop's, in `SKILL.md`'s Step 3.

**On a rerun whose `start` gave a `parked` with `expired` true,** clear that park after the yes and
before the first `verdicts`, so the build is gated again rather than stopped on the old deadline:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --clear
```

A refusal is reported, and the run goes on to step 2, which reads the park as it stands.

**A gate that prints `BUSY`, or an `agent` that prints `parked`:** go back to step 2.

- **`parked`**: say what is held and by whom (`resource`, `holder`). Start no agent and run no gate:
  wait for the retry, with `run_in_background`, then go back to step 2.

  ```bash
  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --wait
  ```

**A stop whose `way` is `parked`** is a park past its deadline: report it, naming the resource and
its holder, and leave it. The person frees the resource and reruns `/sdlc-factory:build NNN`.
