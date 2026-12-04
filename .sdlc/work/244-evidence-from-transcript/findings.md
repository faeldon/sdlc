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
> `## Evidence` section: each command on a `$ ` line, the tail of its output, then `exit: <n>`.

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `cmd_agent()` calls `_record_evidence()` for every `EVIDENCE_ROLES` reply.

plugins/factory/scripts/factory.py:6373: `cmd_agent()` calls `_record_evidence()` for every `EVIDENCE_ROLES` reply. A resolver reply whose target has no `evidence_record()` mapping gets an `evidence` field in `agent`'s output saying "has no evidence record". That reads as a failure when nothing went wrong. Skip the call when `evidence_record()` is None.

Evidence: plugins/factory/scripts/factory.py:6373
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.

plugins/factory/scripts/factory.py:139: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "never ran". The mend would then ask for it again, and the second miss is a stop.

Evidence: plugins/factory/scripts/factory.py:139
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [important] [contract] `evidence_run_text()` writes every Bash call the session ran, not only the cited ones, with the last 20 lines of each call's output, into `build/*.evidence.md`.

plugins/factory/scripts/factory.py:1931: `evidence_run_text()` writes every Bash call the session ran, not only the cited ones, with the last 20 lines of each call's output, into `build/*.evidence.md`. That file is tracked, so it lands in the change's commit and in base-branch history, and gets pushed wherever `git.push` names. Before this change, an agent's reply held only the output it chose to copy. Now any debugging call by a builder, resolver or behaviour reviewer is committed as it printed. That includes calls like `env`, `printenv | grep TOKEN`, `gh auth token`, `cat .env` and a failing `curl -v` showing an `Authorization:` header. `_placeholders()` and `_defused()` only swap paths, the login name and the repo's refused terms. Nothing redacts credentials, so a secret printed once in a session ends up in public history, and removing it means rewriting history. Fix: before `_placeholders()` in `write_evidence_record()`, pass the command and output text through a secret-shape redactor and replace each hit with a mark such as `<redacted>`. It should cover:

Evidence: plugins/factory/scripts/factory.py:1931
Class: security review, round 1
Disposition: fixed
By: security

## F4. [nit] [correctness] R10 names `holds()` among the readers that must be unchanged by the records, but `readings()` never calls it.

tests/test_evidence_record.py:293: R10 names `holds()` among the readers that must be unchanged by the records, but `readings()` never calls it. Add `factory.holds("builder", CITES)` and a reviewer-role call.

Evidence: tests/test_evidence_record.py:293
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F5. [nit] [correctness] R1's test covers the behaviour land-mend and both mends, but not the resolver's land-mend path if it also fills `${problems}`.

tests/test_evidence_record.py:34: R1's test covers the behaviour land-mend and both mends, but not the resolver's land-mend path if it also fills `${problems}`. A one-line assertion would pin it.

Evidence: tests/test_evidence_record.py:34
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [nit] [correctness] the R2 test never asserts that the fixture holds a sub-agent call, so dropping the `parent_tool_use_id` filter could still pass if that entry were removed.

tests/test_evidence_record.py:121: the R2 test never asserts that the fixture holds a sub-agent call, so dropping the `parent_tool_use_id` filter could still pass if that entry were removed. Add an assertion on the fixture's `parent_tool_use_id` count.

Evidence: tests/test_evidence_record.py:121
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [context] docs/REFERENCE.md:~890: the phrase "the factory's one exit rule" is terse for a host-facing doc.

docs/REFERENCE.md:~890: the phrase "the factory's one exit rule" is terse for a host-facing doc.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.

plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "never ran". The mend would then ask for it again, and the second miss is a stop.

Evidence: plugins/factory/scripts/factory.py:2038
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [nit] [correctness] the `NAME=value` shape cuts an unquoted value at whitespace.

plugins/factory/scripts/factory.py:1920: the `NAME=value` shape cuts an unquoted value at whitespace. A `Authorization: Bearer x` is handled by its own shape. A password or connection string such as `postgres://u:pw@host/db` is not redacted, since its name holds no secret word and `pw` is not in a token shape. The comment already says the shapes are conservative, so this is an accepted limit.

Evidence: plugins/factory/scripts/factory.py:1920
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F10. [nit] [context] the "Shown, not said" paragraph has a line well over the wrap width, after the redaction clause was added.

plugins/factory/README.md:295: the "Shown, not said" paragraph has a line well over the wrap width, after the redaction clause was added.

Evidence: plugins/factory/README.md:295
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F11. [nit] [context] the redaction sentence names the command and output but not the `why` that `Exit: none (<why>)` prints; "each credential shape it holds" already covers the record's text, so this is optional wording.

plugins/factory/README.md:295: the redaction sentence names the command and output but not the `why` that `Exit: none (<why>)` prints; "each credential shape it holds" already covers the record's text, so this is optional wording.

Evidence: plugins/factory/README.md:295
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
