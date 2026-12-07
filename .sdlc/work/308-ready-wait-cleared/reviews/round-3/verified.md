- KEPT: code: C1: plugins/factory/scripts/landing.py:849: an `auto` landing with passed checks can't be rerun after its commit fails. At `shipped`, `accept_build()` returns HEAD, the PASS no longer matches, the `checks` signal returns, and `auto` is refused (the train ejects the change); fix it and add the failed-commit rerun test
- KEPT: docs: C2: plugins/factory/README.md:177: the list of signals that stop a batch approving itself still says plain "acceptance checks"; it should say those not already passed on the build as it stands

## Notes

- **C1:** I confirmed this by reading the code and did not reproduce it with a test.
  - `accept_build()` (`factory.py:7744`) hashes the uncommitted build only at `build` and `test`.
  - `land_parts()` (`landing.py:553`) therefore marks the checks unpassed once `sdlc.py ship` has stamped `shipped`.
  - `_land_readiness()` (`landing.py:1622`) then refuses `auto`, and the train's reading at `landing.py:2745` ejects on that refusal.
  - The commit-failed branch of `cmd_land()` is never reached.
- **C1 fix:** of the two fixes the reviewer offers, comparing the PASS with the uncommitted build's digest is the safer one. Dropping the signal for every commit-failed change would also skip it if a commit hook had edited files before failing.
- **C2:** line 177 of the README reads as the change says. The land skill's signal list already has the qualifier.
- **Gate:** `build/round-3.gate.md` records `./check.sh` as PASS, exit 0. I ran no tests and did not rerun the gate.
- **D4:** the open default on autopilot's risk weight is not one of this round's changes, so I did not weigh it.
