The end-to-end runs and named tests are done and all behaved as the spec says, so I'm writing up the verdict now.

VERDICT: PASS

The retired skill and the new `rewrite` step behave as the spec describes on the rebased build. I found no CHANGE and no DECISION.

## Notes

- **Retired skill and `start` (R1, R2):** `start --help` prints `--for {build}`.
- **`rewrite` from the command line (R7 to R12):** I ran it against scratch repos built by the loop tests' fixtures.
  - On a change and on a drop, `verdicts` named `rewrite`.
  - The edit turned R2's two lines into one, keeping its number, with `(changed by D1)`, or struck through with `(dropped by D1)`.
  - A second run was refused with `verdicts says 'review', not 'rewrite'`.
  - An answer decided by autopilot was refused, saying the call is the person's.
  - The script printed only the changed hunk of each spec. The whole-file comparisons are in the tests.
- **Tests:** the named selections gave 74 passed, and 261 passed with 27 skipped. The skips fell within the `-k` selection, and I didn't look into each one.
- **Gate:** I didn't run it again. `build/land-2.gate.md` records a PASS for `./check.sh` on this build.
- **`checks.md`, read and not run:**
  - `## start has no spec purpose`: I expect it to pass, since `start --help` shows `--for {build}`.
  - `## AGENTS.md names no factory spec skill`: I expect it to pass. The diff shows the list of skills that write without the factory's `spec`, and "by its build skill before the spec-writer drafts". I saw no remaining mention of the retired skill.
  - `## the docs name the rewrite`: I expect it to pass. The README has the new heading and the `factory.py rewrite` sentence, and the "restart or a new spec by hand" sentence is gone. AGENTS.md names `move`, `amend` and `rewrite`, and says autopilot never changes or drops a requirement.
- I also searched the repo, outside `.sdlc`, for the retired name, using the same pattern as the second check. It appears only where history is read (`scripts/metrics.py`) and in tests. My verdict doesn't rest on that search.
- **Not run:** nothing that my verdict rests on.

## Evidence

```
$ uv run --quiet --script plugins/factory/scripts/factory.py start --help
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>//tmp.Db01HJoPpX/e2e.py "$PWD" <tmp>//tmp.Db01HJoPpX/second
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_loop.py tests/test_factory_sweep.py tests/test_factory_park.py tests/test_autopilot.py tests/test_factory_docs.py -k "rewrite or rewrites or decided_waits or builder_s_next or untestable or amend or a_move or move_takes or direction or readme"
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_board.py tests/test_metrics.py tests/test_skills.py tests/test_feature_map.py tests/test_surface.py tests/test_factory_seed.py tests/test_factory_depth.py tests/test_factory_agent.py -k "spec or retired or tell_and_amend or skills_were_found or own_runs or preview or every_rule or command"
```
