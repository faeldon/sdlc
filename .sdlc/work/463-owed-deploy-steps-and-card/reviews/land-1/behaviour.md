VERDICT: PASS

The change does what the spec says on the paths I ran. Several `SDLC-OWED:` lines read as steps in order. A single line reads as it did before, and an old record with one `command` still reads. The deploy's exit and a bounded tail of its output are kept.

I did not open the board card in a browser. The drawer and the way-on text rest on the `tests/test_deploy.py` run below, on the gate record and on the board and status tests the diff adds. I did not run those tests myself.

## Notes
- **`checks.md`, "The skills show every owed step":** I expect it to pass. `skills/close/SKILL.md` contains `deploy.steps` and `deploy.tail`, and `plugins/factory/skills/land/SKILL.md` contains `deploy.steps`. The greps exited 0.
- **`checks.md`, "The docs state the several-steps form":** I expect it to pass. Each of its six greps matched when I ran them separately: `each line one step`, `One such line is one step`, `deploy_command`, `the last 20 non-empty lines`, the factory README's `its last lines` phrase and the AGENTS.md `TRAIN_STATE` phrase. These were my own grep runs, not the check's runner, which I did not use. I ran them as separate commands, so the Evidence block does not cite them.
- **Gate:** I read `build/round-1.gate.md`: `GATE: PASS`, scope `round`. I did not rerun the gate.
- **Working tree:** it shows modified run-record files under the change folder (`runs/`, `build/land-accept.md`). These are factory records, not code.

## Evidence
```
$ uv run --group dev pytest tests/test_deploy.py -q -n 2
$ uv run --group dev python /tmp/e2e463.py
```
