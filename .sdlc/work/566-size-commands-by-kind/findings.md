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

## F1. [important] [correctness] plugins/factory/scripts/factory.py:9267 (`_pytest_suite`, `_script_words`): a redirect is read as a test path, so a whole-suite run is sized `small`.

plugins/factory/scripts/factory.py:9267 (`_pytest_suite`, `_script_words`): a redirect is read as a test path, so a whole-suite run is sized `small`. I ran `command_kind` on these:

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] plugins/factory/scripts/factory.py:9235 (`PYTEST_VALUED`): value-taking pytest options missing from the set make their value look like a path, so the run is wrongly `small`.

plugins/factory/scripts/factory.py:9235 (`PYTEST_VALUED`): value-taking pytest options missing from the set make their value look like a path, so the run is wrongly `small`. `pytest -q --cov src` and `pytest --junitxml r.xml` both gave `small`. The error runs the unsafe way, against the spec's "conservative side". Add `--cov`, `--junitxml`, `--cov-report`, `--log-level`, `--timeout`, `--ignore-glob`, `--confcutoff` and similar. Better, treat a non-dash word as a path only when it looks like one: it contains `/`, `.py` or `::`, or it exists. That is safer than enumerating options.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] `COMMAND_ENDS` holds `&`, `(`, `)` and `;;`, which are harmless but untested.

plugins/factory/scripts/factory.py:9236: `COMMAND_ENDS` holds `&`, `(`, `)` and `;;`, which are harmless but untested.

Evidence: plugins/factory/scripts/factory.py:9236
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [context] plugins/factory/MACHINE.md:~50-60: the added `command_kind()` paragraph runs past the wrapped line width, and the line after "fixed weight." is long.

plugins/factory/MACHINE.md:~50-60: the added `command_kind()` paragraph runs past the wrapped line width, and the line after "fixed weight." is long. Reflow it.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [nit] [context] plugins/factory/README.md:~436 and ~470: the new `command_kind()` sentences make over-long lines.

plugins/factory/README.md:~436 and ~470: the new `command_kind()` sentences make over-long lines. Reflow them.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F6. [nit] [context] plugins/factory/README.md:~467-472: the sentence about the command's size is placed mid-paragraph, just before the unrelated sentence on Bash permission rules.

plugins/factory/README.md:~467-472: the sentence about the command's size is placed mid-paragraph, just before the unrelated sentence on Bash permission rules. It reads better at the end of the preceding sentence group.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [correctness] `COMMAND_ENDS` holds `&`, `(`, `)` and `;;`, which are harmless but untested.

plugins/factory/scripts/factory.py:9234: `COMMAND_ENDS` holds `&`, `(`, `)` and `;;`, which are harmless but untested.

Evidence: plugins/factory/scripts/factory.py:9234
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F8. [nit] [context] plugins/factory/README.md:~436 and ~470: the new `command_kind()` sentences make over-long lines.

plugins/factory/README.md:~436 and ~470: the new `command_kind()` sentences make over-long lines. The `waiting for cores (1.0 of 10 reserved, load 9.5; …` line is also long. Reflow them.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F9. [nit] [context] plugins/factory/MACHINE.md:~187: the `waiting for cores` bullet's last sentence is over-long.

plugins/factory/MACHINE.md:~187: the `waiting for cores` bullet's last sentence is over-long. Reflow it.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F10. [nit] [correctness] plugins/factory/scripts/factory.py:~9355: `_pytest_suite()` treats a bare directory with no `/`, such as `pytest tests`, as no test path, so it counts as a suite.

plugins/factory/scripts/factory.py:~9355: `_pytest_suite()` treats a bare directory with no `/`, such as `pytest tests`, as no test path, so it counts as a suite. That errs conservative, and the docstring says so.

Evidence: reviews/land-1/code.md
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F11. [nit] [context] The new `command_kind()` sentence was inserted mid-paragraph.

plugins/factory/MACHINE.md:53-62: The new `command_kind()` sentence was inserted mid-paragraph. It leaves one overlong line ("little history of its own falls back to its fixed weight. Once a step's step and level have enough runs there, and") and puts the cores-by-kind detail ahead of the "enough runs" condition it qualifies. Re-wrap it.

Evidence: plugins/factory/MACHINE.md:53-62
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F12. [nit] [context] plugins/factory/README.md:443-444 and :485-487: Both new insertions leave lines far over the file's wrap width.

plugins/factory/README.md:443-444 and :485-487: Both new insertions leave lines far over the file's wrap width. Re-wrap them.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F13. [nit] [context] plugins/factory/MACHINE.md:~195: The "reserved" line is also over-wide.

plugins/factory/MACHINE.md:~195: The "reserved" line is also over-wide.

Evidence: reviews/land-1/docs.md
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
