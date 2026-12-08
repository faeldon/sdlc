VERDICT: PASS

## Notes

**End-to-end path.** The intent's real case is 313's round-3 behaviour reply, whose record is still on disk in that worktree. I judged both with this change's `evidence_problems()`, using a small script in my scratch directory that only reads them.
- It returned no problems, and the record's bytes were unchanged.
- The bare `pytest`, `sdlc.py config` and `grep` runs after the trip to `/tmp` are counted as run at home. The harness's reset line is what brought the session back.

**2026-12-08-19's shape.** That record comes from a host and isn't available here, so I relied on the change's own tests, which build it from a stream. The named tests passed (10 in `tests/test_evidence_record.py`, 15 mend-cause tests in `tests/test_factory_agent.py`). They cover:
- a green run followed by refusals reads with no problem;
- a citation whose runs were all refused is still a problem, in the new wording;
- a timeout or a missing result still counts as the latest run;
- a missing or wrong reset line still gives "never ran";
- 305's two `cd` tests still pass;
- the `refused` mend cause is reported.

**checks.md.** The change has none, so there is no check to predict. There is no `decisions.md` either.

**Whole suite.** I did not run it. The round-1 gate record shows `./check.sh` passing with exit 0.

## Evidence

$ uv run --quiet --with python-frontmatter --with pyyaml python "$TMPDIR/beh322/judge313.py" <path-to-clone>
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "a_refus or only_refused or started_with_no_exit or never_rewrites or cd_home_after or cd_into_the_worktree or cd_elsewhere or response_of_its_own or mend_markers"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_agent.py -k "mend_cause"
