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

## F1. [important] [correctness] `cmd_tell` finds the end of a finding's indented run with `lines[end][:1].isspace()`.

plugins/factory/scripts/factory.py:8867: `cmd_tell` finds the end of a finding's indented run with `lines[end][:1].isspace()`. A blank line (`"\n"`) counts as whitespace, so with a blank line between ledger entries the `  - CLARIFIED FROM:` line lands after the blank line, just before the next entry. It is no longer under its own finding. I ran the loop on `[D1, OPTION, "\n", D2]` and it stops at index 3, after the blank, not index 2. Fix: stop at the first line that is blank or isn't indented (for example `lines[end].startswith((" ", "\t"))`). Add a `test_tell_answers_a_finding_with_a_clarified_text` case with a blank line after the finding. R2 requires the sub-line to be last in that line's run of indented lines.

Evidence: plugins/factory/scripts/factory.py:8867
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] the docstring says the page doesn't show `clarified_from`, though the intent lists the board among the readers.

scripts/board.py:43: the docstring says the page doesn't show `clarified_from`, though the intent lists the board among the readers. That is fine, since it only needs to read the line, but the board test could assert the key is present.

Evidence: scripts/board.py:43
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [important] [context] The *Your instructions* paragraph says status prints each line's id, rank, words, names, condition and its how-to-check words.

docs/REFERENCE.md:909: The *Your instructions* paragraph says status prints each line's id, rank, words, names, condition and its how-to-check words. After this diff, `instruction_line()` also prints a `clarified from: <their words>` line before the how-to-check line, for a clarified instruction. Edit: add "a clarified line's `clarified from:` words" before "and its how-to-check words". Lines ~2517 of the same file already say the text prints `clarified from:`, so a pointer would be enough.

Evidence: docs/REFERENCE.md:909
Class: docs review, round 1
Disposition: fixed
By: docs

## F4. [important] [context] The *Directions* bullet opens with "The person's words … are a direction, `- [x] R<n> (person, direction): <words>`".

docs/REFERENCE.md:2478: The *Directions* bullet opens with "The person's words … are a direction, `- [x] R<n> (person, direction): <words>`". The same bullet now documents `--clarified`, but this opening still says the line holds only the person's words. Edit: say the line holds their words, or, with `--clarified`, a text they approved as shown. The sentences below already say the rest, so only this lead needs qualifying.

Evidence: docs/REFERENCE.md:2478
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [nit] [context] plugins/factory/README.md:~870: the paragraph wraps oddly.

plugins/factory/README.md:~870: the paragraph wraps oddly. "…its session hasn't been" is followed by a short line, "session hasn't been", and then a line starting "sent". Reflow it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F6. [nit] [correctness] the board test could assert the `clarified_from` key is present, since the board docstring says the page doesn't show it, though the intent lists the board among the readers.

tests/test_board.py: the board test could assert the `clarified_from` key is present, since the board docstring says the page doesn't show it, though the intent lists the board among the readers.

Evidence: tests/test_board.py
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [context] the paragraph still wraps oddly: "…its session hasn't been" is followed by a short line, `session hasn't been`, and then a line starting "sent".

plugins/factory/README.md:875: the paragraph still wraps oddly: "…its session hasn't been" is followed by a short line, `session hasn't been`, and then a line starting "sent". Reflow it.

Evidence: plugins/factory/README.md:875
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [correctness] `_instruction_from()` allows a multi-line from-file, while `_tell_from()` refuses one.

`plugins/factory/scripts/factory.py:7915`: `_instruction_from()` allows a multi-line from-file, while `_tell_from()` refuses one. Pick one rule or say why they differ.

Evidence: plugins/factory/scripts/factory.py:7915
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F9. [nit] [context] plugins/factory/README.md:~874: the paragraph still wraps oddly after the added text.

plugins/factory/README.md:~874: the paragraph still wraps oddly after the added text. "…its session hasn't been" is followed by a short line, `session hasn't been`, and then "sent". Reflow it.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
