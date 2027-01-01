VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/landing.py:4663: `_pr_red_attempt()` writes a new landing gate record (`land-N.gate.md`) and puts the tracker's failing check names, and the pull request's URL and links, into the record's indented output block without cleaning them. This falls inside the intent's first Outcome: "No new gate … record holds a credential the rule knows, or a match of the base branch's `[evidence] redact`". A host's redact pattern can easily match a CI check name, for example a client's name in a job name. The next landing's leak scan (`forbidden_lines()`) then stops on a record this change's own code just wrote, and a person has to run `defuse`. The builder noted this in `notes.md` rather than fixing it. `test_every_writer_of_command_output_cleans_it` misses this writer because it looks only for `[-GATE_TAIL:]` slicing. The fix: pass each `red` line (name, state and link) through `factory.run_records.redacted(..., factory.evidence_redact(tree))` before it is joined, and add `("plugins/factory/scripts/landing.py", "_pr_red_attempt")` to the test's writer set (alongside `BUSY_WRITERS`, since it has no tail cut), with one test showing that a check name matching a listed pattern comes out as `<redacted>` and the record is still vouched for.

## Notes

- NIT: scripts/run_records.py:466: the shape for output that starts inside a key (`\A…PRIVATE_END`) also runs on the whole output in `_gate_step()`, `_accept_attempt()` and `cmd_gate()`, where no cut has happened yet. So any lone `-----END … PRIVATE KEY-----` line hides everything printed before it. I checked: `'12 passed\nFAILED tests/t.py::test_a\nprinted <END>\n1 failed'` comes out as `'<redacted>\n1 failed'`, which loses the test id. It errs towards hiding and pytest's summary usually comes after any captured output, so it's low risk. Applying this shape only in `cleaned_record()`, where the cut may have happened, would keep the full-output path exact. {robustness S low}
- NIT: scripts/run_records.py:474: the new `==` separator has no `!=` partner, so `assert password != 'abc'` still shows the value. {robustness S low}
- `defuse` now re-vouches only a file whose current content the ledger already vouched for (`vouched()` checks the hash), so a record someone edited by hand can't get vouched through it. That part is sound.
- What's done well:
  - Cleaning runs on the full output before the 80-line cut, at every writer that cuts.
  - `cleaned_record()` touches only the output blocks and the `Fallback:` and `- problem:` lines, so `read_gate_attempts` reads a cleaned record back the same.
  - A host pattern can't match inside an existing mark, so cleaning twice changes nothing.
  - The older-record test goes all the way through: the landing refuses it, `defuse` cleans it, it stays vouched, and a second `defuse` changes nothing.
  - The bisect's `HIDDEN` guard stops a half-hidden test id from passing as green.
- The gate record (`build/round-1.gate.md`) shows a green round-scope attempt, but it has no test count because its output went to the builder's session.
- What I ran: `uv run --group dev pytest -q -n 1 tests/test_record_redaction.py tests/test_failed_gate.py tests/test_factory_gate.py -k "redact or hide or …"` passed 206 tests. I also ran an inline `python -I` check of `run_records.redacted()` on the two edge cases in the nits.
