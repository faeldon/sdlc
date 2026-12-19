VERDICT: PASS

The change does what the intent says. A citation that is only a whole-word run inside a call `command_parts()` kept whole now gets a refusal that names the call and the reason, and says to run the command on its own. A call that splits, and a citation in no call at all, read as before.

## Notes
- **No spec.** This is a Tier 1 change, so I used the intent's Approach and Outcome.
- **No `checks.md`.** There are no acceptance checks to read.
- **Gate.** I read `build/round-1.gate.md`: PASS, `Scope: round`, exit 0. I did not rerun the gate.
- **End-to-end path.** The path is `evidence_problems()` judging a reply against the session's calls. I ran `tests/test_evidence_record.py` whole. It has 92 tests, and all pass. The 473 tests in it cover these cases:
  - Each of the nine reasons a call stays whole: substitution, backtick, subshell, background `&`, `|&`, here-string, unread heredoc, open quote and empty command. Each is refused with `CITED_NEVER_RAN`, `CITED_UNSPLIT`, the call's text and the reason, for both the builder and the behaviour check. The mend cause stays `never-run`.
  - A `! ` (negated) citation is handled the same way.
  - A plain `2>&1 | tail; ls` chain still passes.
  - A citation in no call, or one that is only a piece of a word, is refused in the old words. The piece-of-a-word case does not get the unsplit wording.
  - `command_parts()` returns the same parts as before.
  - The prompt sentence "never inside a substitution, a subshell or a background job" is in `builder.md`, `reviewer-behaviour.md`, `resolver.md` and `mend.md`.
- **Reading the code.** `_unsplit_run()` is called only on the branch where no call ran the citation. The check cannot make a refused citation pass. The copied-reply refusal still comes first.
- **Unrun.** Nothing.

## Evidence
```
$ SDLC_CPUS=2 uv run --group dev pytest tests/test_evidence_record.py -q -n 2 2>&1 | tail -5
```
