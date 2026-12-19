VERDICT: PASS

The change does what the intent's Outcome says. I found no failure, and `checks.md` doesn't exist (this is a Tier 1 change).

## Notes
- **Spec:** the intent has no separate spec, so I checked its Outcome and Approach.
- **Gate:** the gate record `build/round-1.gate.md` is PASS on the `check.sh --round` attempt. I didn't re-run the gate.
- **Set to a folder:** with `SDLC_SCRATCH` set to a writable folder, the stand-in `uv` logged `tempfile.gettempdir()` as that folder for the pytest step. The test passes.
- **Unset or empty:** the pytest step ran under the caller's own temp folder, so nothing changes. The test passes.
- **Bad path:** a missing path and a plain file both exit 2 before any step runs. `stderr` names `SDLC_SCRATCH` and the path. A real `./check.sh` run with a missing path gave the same refusal, before ruff.
- **Docs:** the CONTRIBUTING.md section is in the diff. I didn't review its text, since the docs reviewer covers it.
- **Open questions:** both are answered by the diff. The refusal exits 2, as the argument refusal does, and the test uses stand-in `uv` and `claude` on `PATH`.
- **Not run:** I ran no whole-suite command.

## Evidence
```
$ uv run --group dev pytest tests/test_round_gate.py -q -k "scratch" -p no:cacheprovider
$ SDLC_SCRATCH=/nonexistent/path ./check.sh
```
