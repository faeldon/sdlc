VERDICT: PASS

## Notes

**The change kept from round 2 was made.** I checked it in a new scratch host with `[cases]` on `main`, a fake `scope` and `run`, and one ready change.
- **Plain inconclusive run:** `run` printed `Skill evals: ran, 1 of 2` and exited 1. `factory.py cases 001` exited 1, as expected, with `inconclusive: true`, and added `run: .sdlc/reports/cases-2026-12-08-1` to the note.
- **Note with its own `run:`:** the note ended `run: own-results/latest; run: .sdlc/reports/cases-2026-12-08-2`.
- **Landing:** `land-check` then showed `inconclusive: true`, with an inconclusive line and signal naming `run-cases`' own folder. It also showed `clear: false`, "approved as shown" in the question, and the host's $2 cap.
- **Unread scope:** with a `scope` that exits 3, `land-check` showed `scope unread: exit 3: boom` as a `cases` signal and stayed `clear: false`. The cap shown was $5, which is R16's fallback when there is no host cap to read.

**Other paths:**
- The named host-cases and landing tests passed (53).
- The text in `docs/REFERENCE.md` about `run:`, inconclusive runs and an unread scope, which I read with the Read tool, matches what the code did.
- In this repo, `cases 313` still reports the `evals/` suite, with the three `ship` cases in scope and `cap_usd: 5`. `config` shows both `cases` keys unset and no warnings.

**checks.md:** the change folder has none, so there is no check to predict.

**Not run:** I ran no paid suite, in this repo or a real host; the spec leaves that to a person. I didn't take a landing past `land-check` to commit or close.

**Whole suite:** the result is the round 3 gate record, which passed.

## Evidence

$ sh /tmp/behaviour313r3e.cf2C73/setup.sh /tmp/behaviour313r3e.cf2C73
$ cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py cases 001
$ cp /tmp/behaviour313r3e.cf2C73/run-own.sh /tmp/behaviour313r3e.cf2C73/run.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py cases 001
$ cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py land-check
$ cp /tmp/behaviour313r3e.cf2C73/scope-bad.sh /tmp/behaviour313r3e.cf2C73/scope.sh && cd /tmp/behaviour313r3e.cf2C73/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py land-check
$ cd <path-to-clone> && uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases or note"
$ cd <path-to-clone> && uv run --quiet --script scripts/sdlc.py cases 313
$ cd <path-to-clone> && uv run --quiet --script scripts/sdlc.py config
$ cd <path-to-clone> && grep -n -i "inconclusive" docs/REFERENCE.md
