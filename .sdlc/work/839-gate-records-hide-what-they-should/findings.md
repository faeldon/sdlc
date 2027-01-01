# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] The writer and the checker clean in different orders, so a record the script has just written can be refused at its own landing.

plugins/factory/scripts/factory.py:7481: The writer and the checker clean in different orders, so a record the script has just written can be refused at its own landing. The gate, the hand gate and the acceptance checks write `_placeholders(redacted(output))`, but `forbidden_lines` / `_cleaned_lines` run `redacted()` again on the text after placeholders, and on each 4-space block rather than the whole output. Fix: clean after placeholders in the writers, or check in the writers' order on the same text. Failure scenario: The base branch's `[evidence] redact` holds a pattern that matches a placeholder mark (for example `(?i)\buser\b` or `home`), or an anchored one (`^…`, `\A…`) that matches the first line of the 80-line tail. Every new gate record then has a line `_cleaned_lines` says cleaning would change. `leak_scan` refuses the landing and the approver stops on records the script wrote itself, until `defuse` is run each time.

Evidence: plugins/factory/scripts/factory.py:7481
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] The acceptance-check record is cleaned only after the output has been cut, even though the new comment says it is 'cleaned whole before the cut, as the gate's output is'.

plugins/factory/scripts/factory.py:14152: The acceptance-check record is cleaned only after the output has been cut, even though the new comment says it is 'cleaned whole before the cut, as the gate's output is'. `sdlc.py accept` (`cmd_accept`, scripts/sdlc.py:5048) already keeps only the last `CHECK_OUTPUT_LINES` (40) lines before `_accept_attempt` calls `run_records.redacted()`, so a shape whose start falls above the cut is never seen whole. Fix: redact in `cmd_accept` before the `[-CHECK_OUTPUT_LINES:]` cut, or pass the whole output through and cut in `_accept_attempt` after cleaning. Failure scenario: A host sets `[evidence] redact = ['(?s)BEGIN-CONFIDENTIAL.*?END-CONFIDENTIAL']`, and an acceptance check prints a 60-line confidential block. The cut drops the BEGIN line, the pattern no longer matches, and the rest of the block is committed in build/land-accept.md. The same happens to a private key printed without its END line: the body lines after the cut have no marker and are kept.

Evidence: plugins/factory/scripts/factory.py:14152
Class: code review, round 1
Disposition: fixed
By: code

## F3. [important] [correctness] The new first credential shape `\A(?:(?!BEGIN).)*?END` runs in `redacted()` on every whole, uncut text: a gate's full output, an evidence call's command, a fallback reason, a park value.

scripts/run_records.py:3950: The new first credential shape `\A(?:(?!BEGIN).)*?END` runs in `redacted()` on every whole, uncut text: a gate's full output, an evidence call's command, a fallback reason, a park value. Any text that holds a PEM END line with no BEGIN before it is replaced by `<redacted>` from its very start up to that line. Fix: apply the 'starts inside a key' shape only where a tail was cut (for example in `cleaned_record()` on old records), not in the writer's `redacted()`. Failure scenario: A test that checks PEM parsing fails and pytest prints `assert out.endswith('-----END RSA PRIVATE KEY-----')`. The whole gate output before that line, including earlier FAILED lines and tracebacks, becomes one `<redacted>` in round-N.gate.md. An evidence call such as `grep -c -- '-----END PRIVATE KEY-----' key.pem` is recorded as `<redacted>' key.pem`.

Evidence: scripts/run_records.py:3950
Class: code review, round 1
Disposition: fixed
By: code

## F4. [important] [correctness] `_pr_red_attempt()` writes a new landing gate record (`land-N.gate.md`) and puts the tracker's failing check names, and the pull request's URL and links, into the record's indented output block without cleaning them.

plugins/factory/scripts/landing.py:4663: `_pr_red_attempt()` writes a new landing gate record (`land-N.gate.md`) and puts the tracker's failing check names, and the pull request's URL and links, into the record's indented output block without cleaning them. This falls inside the intent's first Outcome: "No new gate … record holds a credential the rule knows, or a match of the base branch's `[evidence] redact`". A host's redact pattern can easily match a CI check name, for example a client's name in a job name. The next landing's leak scan (`forbidden_lines()`) then stops on a record this change's own code just wrote, and a person has to run `defuse`. The builder noted this in `notes.md` rather than fixing it. `test_every_writer_of_command_output_cleans_it` misses this writer because it looks only for `[-GATE_TAIL:]` slicing. The fix: pass each `red` line (name, state and link) through `factory.run_records.redacted(..., factory.evidence_redact(tree))` before it is joined, and add `("plugins/factory/scripts/landing.py", "_pr_red_attempt")` to the test's writer set (alongside `BUSY_WRITERS`, since it has no tail cut), with one test showing that a check name matching a listed pattern comes out as `<redacted>` and the record is still vouched for.

Evidence: plugins/factory/scripts/landing.py:4663
Class: code review, round 1
Disposition: fixed
By: code

## F5. [nit] [correctness] the shape for output that starts inside a key (`\A…PRIVATE_END`) also runs on the whole output in `_gate_step()`, `_accept_attempt()` and `cmd_gate()`, where no cut has happened yet.

scripts/run_records.py:466: the shape for output that starts inside a key (`\A…PRIVATE_END`) also runs on the whole output in `_gate_step()`, `_accept_attempt()` and `cmd_gate()`, where no cut has happened yet. So any lone `-----END … PRIVATE KEY-----` line hides everything printed before it. I checked: `'12 passed\nFAILED tests/t.py::test_a\nprinted <END>\n1 failed'` comes out as `'<redacted>\n1 failed'`, which loses the test id. It errs towards hiding and pytest's summary usually comes after any captured output, so it's low risk. Applying this shape only in `cleaned_record()`, where the cut may have happened, would keep the full-output path exact.

Evidence: scripts/run_records.py:466
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F6. [nit] [correctness] the new `==` separator has no `!=` partner, so `assert password != 'abc'` still shows the value.

scripts/run_records.py:474: the new `==` separator has no `!=` partner, so `assert password != 'abc'` still shows the value.

Evidence: scripts/run_records.py:474
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F7. [nit] [correctness] `test_every_writer_of_command_output_cleans_it` parses source text, so a renamed cut helper could drop out of its search without it failing.

tests/test_record_redaction.py:169: `test_every_writer_of_command_output_cleans_it` parses source text, so a renamed cut helper could drop out of its search without it failing. Assert that the search finds at least the known writers.

Evidence: tests/test_record_redaction.py:169
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F8. [nit] [context] the new credential sentence sits mid-list and splits "the main checkout and the change's checkout … written `<path-to-clone>`" across a clause break.

docs/REFERENCE.md:2279-2284: the new credential sentence sits mid-list and splits "the main checkout and the change's checkout … written `<path-to-clone>`" across a clause break. A semicolon or a separate sentence would read better.

Evidence: docs/REFERENCE.md:2279-2284
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F9. [nit] [correctness] the `==` separator has no `!=` partner, so `assert password != 'abc'` still shows the value.

scripts/run_records.py:3957: the `==` separator has no `!=` partner, so `assert password != 'abc'` still shows the value.

Evidence: scripts/run_records.py:3957
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F10. [nit] [context] the new credential sentence sits mid-list.

docs/REFERENCE.md:2279-2284: the new credential sentence sits mid-list. It splits "the main checkout and the change's checkout … written `<path-to-clone>`" across a clause break. A semicolon or a separate sentence would read better.

Evidence: docs/REFERENCE.md:2279-2284
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
