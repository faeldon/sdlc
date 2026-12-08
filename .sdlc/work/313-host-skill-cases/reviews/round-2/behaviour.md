VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/landing.py:214: an inconclusive host run still looks like a pass at the landing when the host's note has its own `run:` part, which R12 and REFERENCE.md allow. With `run` printing `Skill evals: ran, 1 of 2; run: own-results/latest` and exiting 1, `run-cases` records `inconclusive: true` for its own folder `.sdlc/reports/cases-2026-12-08-2` but keeps the host's `run:` in the note (scripts/sdlc.py:4703). `_case_record()` then looks for `own-results/latest/scope.json`, so `land-check` gives `inconclusive: false`, no inconclusive signal or line, and no "approved as shown" clause. REFERENCE.md says ship and the landing show it as its own finding and signal. The landing needs to find `run-cases`' own folder in this case too, for example by having `run-cases` put its own `run:` last on an inconclusive note. Add a test for a note with its own `run:`.

## Notes

**End to end, in a scratch host** (`[cases]` on `main`, fake `scope` and `run`, one ready change):
- Before any run, `land-check` showed the two cases, the $2 cap and a `cases` signal.
- With `run` exiting 1, no case failed and no `run:` of its own, `factory.py cases 001` exited 1 with `inconclusive: true`. `land-check` then showed the inconclusive line with the run folder, added the signal, and put "approved as shown" in the question.
- With the host's own `run:` in the note, the same kind of run lost all three, which is the CHANGE above.
- With `scope` exiting 3, `land-check` showed `scope unread: exit 3: boom` as a line and a signal, with the plugin's $5 fallback cap.

**The six changes kept from round 1 were all made.** I checked them against the diff and the files.
- C1, the inconclusive run: fixed for the case it described. The gap above is a case the fix doesn't cover.
- C2 and C6: the land skill now covers `unread` in all three places.
- C3: the half-set test now builds a table that parses, for either half.
- C4 and C5: the `{out}` wording in REFERENCE.md and the `cases` bullet in the ship skill are corrected.

**This repo:** `cases 313` still reports the `evals/` suite with `cap_usd: 5`, and `config` shows no warnings.

**checks.md:** the change folder has none, so there is no check to predict.

**Not run:** no paid suite, in this repo or a real host; the spec leaves that to a person. I did not take a landing past `land-check` to commit or close.

**Whole suite:** the result is the round 2 gate record, which passed.

## Evidence

$ sh /tmp/behaviour313r2b.7jHVL2/setup.sh /tmp/behaviour313r2b.7jHVL2
$ cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py land-check
$ cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py cases 001
$ cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py land-check && echo checked
$ cp /tmp/behaviour313r2b.7jHVL2/run-own.sh /tmp/behaviour313r2b.7jHVL2/run.sh && cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py cases 001
$ cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py land-check && echo own-run-checked
$ cp /tmp/behaviour313r2b.7jHVL2/scope-bad.sh /tmp/behaviour313r2b.7jHVL2/scope.sh && cd /tmp/behaviour313r2b.7jHVL2/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py land-check && echo unread-checked
$ uv run --group dev pytest -q -n 4 tests/test_host_cases.py tests/test_land.py -k "half_set or inconclusive or unread or cases"
$ uv run --quiet --script scripts/sdlc.py cases 313
$ uv run --quiet --script scripts/sdlc.py config
