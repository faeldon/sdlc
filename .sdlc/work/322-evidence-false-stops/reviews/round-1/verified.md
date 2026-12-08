- KEPT: code: C1: plugins/factory/scripts/evidence.py:782: a citation whose every run was refused is skipped as copied output when any call printed `$ <command>`, so R3's `CITED_REFUSED` is never raised; check for a refusal before that skip and add the test case
- KEPT: test: C2: tests/test_evidence_record.py: no test covers R6's rule that a move only home brings an away session back; add the away, then `cd <tree> && ls`, then bare command case
- KEPT: test: C3: tests/test_evidence_record.py: no test covers R6's rule that the home walk skips refused calls; add the refused run and refused trip cases with a home-led citation
- KEPT: test: C4: tests/test_evidence_record.py: no test covers R3 for a `cd`-home citation whose only run was refused; assert `CITED_REFUSED`, not `CITED_NEVER_RAN`

## Notes

- **What I ran:** `git status`, `git diff` and `grep` over the tests, and read the intent, spec, plan, gate record and `evidence.py`. I ran no tests and did not run the gate, whose record is `GATE: PASS`. I did not run the mutations the test reviewer describes; I settled them by reading the code and tests.
- **C1:** refused calls are no longer in `calls`, so `call` and `part` are both None and the `printed` skip at line 782 runs before `_refused_why()`. If another cited command ran green, nothing reports the refused one. Before this change it stopped as `CITED_NO_EXIT`. The spec's design says the copied-output rule is unchanged, but R3 says a citation with only refused runs is still a problem. The proposed fix meets both: `printed` is still built from every call, and a refusal just takes precedence over the skip.
- **C2:** the existing "a cd home" cases, in both of 305's tests, start at home and never leave it. None of them depends on a move home bringing the session back.
- **C3 and C4:** the only tests with refused calls cite the bare command, and none combines a refusal with a `cd`-home citation or a trip elsewhere.
