VERDICT: PASS

The change does what the intent says. A leading `! ` on a cited command makes the evidence check expect a non-zero exit.

- **Negated citation:** it matches a run of the command with the `!` or without it. A citation whose run exited 0 fails with "its last run exited 0, where `!` expects a non-zero exit". A citation whose run exited non-zero passes.
- **Chained commands and the exit rule:** the same holds for a cited part of a chained command. The exit rule for every other citation is unchanged.
- **Unrun commands:** a `!` command the session never ran still fails with "the session never ran it".
- **Behaviour reviewer:** its rule is untouched. Non-zero exits are still allowed for `RUNS_THE_CHANGE` roles.
- **Tests:** `tests/test_evidence_record.py` passed (27 tests), including the absence-check cases.
- **Gate:** `build/land-2.gate.md` is green (`GATE: PASS`, exit 0).

The diff also contains two small changes the intent doesn't mention. One makes a heading of any level end a requirement item in `requirement_items()`. The other computes each role's nit paths once in `agent_findings()`. These look like the nits the intent says it takes in, and nothing in them fails.

## Notes
- Tier 1 change: there is no `checks.md` and no `spec.md`. The intent's Approach was the reference.
- I did not run the whole suite. The gate record covers it.
- I did not check that the two briefs' `## Evidence` sections carry the `! git grep …` sentence. The stat shows `builder.md` and `resolver.md` changed.

## Evidence
$ cat .sdlc/work/255-expected-exit-evidence/build/land-2.gate.md
$ cat .sdlc/work/255-expected-exit-evidence/intent.md
$ git diff e56491c5841b6575d804c16353852afa5863d992...HEAD --stat
$ git diff e56491c5841b6575d804c16353852afa5863d992...HEAD -- plugins/factory/scripts/factory.py
$ uv run --group dev pytest tests/test_evidence_record.py -q
