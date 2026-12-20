VERDICT: PASS

The shim, its test and its registry entry are gone, and the doc says what an old entry now does. I found nothing to change. The spec names no end-to-end command, so I ran the closest checks, which are the greps behind both checks in `checks.md`.

## Notes

- The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round`, exit 0). I didn't rerun it.
- **Check "The shim is gone":** I expect it to pass.
  - Nothing in `scripts`, `tests`, `docs` or `AGENTS.md` names `older_deploy`.
  - `test_a_deploy_record_from_before…` isn't in `tests/test_deploy.py`.
  - `.sdlc/deprecations.toml` has no `older-deploy-record` entry, and I expect the file itself still exists. I didn't test that directly.
- **Check "REFERENCE.md says what an old entry does":** I expect it to pass. The new sentence "An entry in any other state, which only an earlier plugin wrote, is read as it was written" is present. A search for the old phrasing "reads as one of the two states" finds 0 matches.
- I didn't run the `checks.md` commands. I read them and ran their grep pieces separately.
- I didn't run `release --check`. Its outcome follows from the registry entry being gone, but I haven't seen it.
- I read the Outcome items for `deploy_record()` and the `DEPLOY_RECORD` comment only through the `older_deploy` grep (no hits). I didn't read the code.

## Evidence

```
$ grep -rn "older_deploy" scripts tests docs AGENTS.md
$ grep -nE 'older-deploy-record' .sdlc/deprecations.toml
$ grep -n "test_a_deploy_record_from_before" tests/test_deploy.py
$ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF "An entry in any other state, which only an earlier plugin wrote, is read as it was written"
$ tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF "reads as one of the two states"
```
