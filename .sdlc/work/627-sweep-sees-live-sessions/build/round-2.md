I made the one change the review kept, and the full check passed with nothing edited after it.

- KEPT (docs, `docs/CONTRIBUTING.md:106`): I added a sentence after the `slots_on` one. It says `conftest.py` also stands in for `live_sessions()`, sweep's `claude agents --json`, so no test lists this machine's sessions. It also says a test marked `real_sessions` runs the real reader against the `claude` the test puts on `PATH`.

This round changed no code and no tests, so there was nothing new to break and prove. The full check ran on the remote gate (run 52071920770) and passed, and both plugin manifests validated.

The remote gate warned that its mirror's Actions budget runs out in about 0.4 days, before the month resets on 2027-01-01. It says raising the limit by $162 would carry it to the reset. Once it runs out, gates fall back to running on this machine.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 627
```
