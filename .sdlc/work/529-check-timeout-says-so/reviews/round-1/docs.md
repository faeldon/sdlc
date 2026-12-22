VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1247: "stops at … checks to run again as stacked (… or they changed since the yes)" leaves out that changed checks stop the train only when the read-only list and the approver haven't both cleared them. Add "and weren't cleared", as `plugins/factory/README.md` does. {docs S low}
- NIT: plugins/factory/README.md:1544: "failed, or ran out of time, which it never runs again" can read as covering failed checks too. `land_batch()` in `autopilot.py` skips the rerun only for a recorded timeout, and runs `accept` again on a recorded failure. Splitting it into "failed, or ran out of time (which it never runs again)" would fix that. {docs S low}

**Done well**
- `docs/REFERENCE.md` gives the key, its range, the base-branch reading, the `Timeout:` line and the record line in one place, and adds `[checks]` to the config example.
- The same change reaches `templates/checks.md`, its copy in `builder.md`, ship, the land skill's `resume.md`, the build skill and the factory README.
- The `accept_stops` metric description now counts a person's rerun after a stacked timeout.

**Read**
- `intent.md`, `spec.md`, `checks.md` and the build report `build/round-1.md`. I didn't read `plan.md`, and the change folder has no `decisions.md`.
- The diff of the docs, skills, template and scripts.
- `AGENTS.md`: nothing in it is made false.
- `docs/REFERENCE.md`: the changed and nearby sections, plus searches for time limits and acceptance checks.
- `README.md` and `docs/CONTRIBUTING.md`: searches only, not full reads. They showed nothing about check limits that the diff makes false.
- Commands: `git status`, `git diff`, `rg` and `sed`. I ran no gate or tests.
