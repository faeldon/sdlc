VERDICT: PASS

The doc and script match. The gate record is green. The spec names no end-to-end command beyond the `status` and board wording, which `docs/REFERENCE.md` now describes and `scripts/sdlc.py` implements.

## Notes
- `docs/REFERENCE.md` now says a `reask` stop, once recorded as a mend, reads `mending`. It also says `stopped: rerun to ask an agent afresh` and `stopped: ship it by hand` are the two further ways. `scripts/sdlc.py` has `"reask": "rerun to ask an agent afresh"`, `"hand": "ship it by hand"` and `MENDING_WAYS = ("mend", "reask")`, used at lines 5808 and 5847. Line 11770 prints "the factory is mending the <role>: wait for it". These agree.
- `build/round-2.gate.md` is `GATE: PASS` (exit 0, `./check.sh`). I did not rerun the gate.
- `checks.md` does not exist in the change folder, so there are no acceptance checks to read.
- I did not run the end-to-end `status` output. The evidence is a read of the diff against the script.

## Evidence
$ git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) -- docs/REFERENCE.md
$ cat .sdlc/work/264-mend-spent-way-on/build/round-2.gate.md
$ ls .sdlc/work/264-mend-spent-way-on
$ grep -n "afresh\|ship it by hand\|MENDING_WAYS\|factory is mending" scripts/sdlc.py
$ cat .sdlc/work/264-mend-spent-way-on/checks.md
