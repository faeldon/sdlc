VERDICT: PASS

The landing gate record is green, and the closest end-to-end path I could find, the change's own tests, passes. The intent describes behaviour (stop on an agent's edit of `decisions.md` or `spec.md`) but names no command to run. In `cmd_agent`, a builder or resolver session that changed `decisions.md` or `spec.md`, or the `runs/edited.md` record itself, now returns a problem naming the file. It files the reply and writes the vouched `runs/edited.md`. `loop_state` and `land_verdict` both read it through `edit_problems()` and stop on it. They never mend it. The script's own writes happen only between sessions, so they never trip it.

## Notes
- `checks.md` doesn't exist in this change's folder, so there are no acceptance checks to read.
- The intent's open question about the supervisor's `Edit` of `decisions.md` is answered by the design. Only builder and resolver sessions are watched, and the script's writes land between sessions.
- I did not read the 7 tests individually. The gate record shows the whole suite green.

## Evidence
$ cat .sdlc/work/276-stop-on-agent-ledger-edit/build/land-1.gate.md
$ uv run --group dev pytest tests/test_factory_edits.py -q
