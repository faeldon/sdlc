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

## F1. [important] [correctness] The intent's main case still fails.

plugins/factory/scripts/evidence.py:796: The intent's main case still fails. `_part_run()` skips any call with fewer than two parts (`if len(parts) < 2: continue`), and the whole-call match in `_expected_run()` still includes the comment text. So a call `# probe\npython3 x` exiting 0, cited as `python3 x`, matches neither way and still reads as never run. The same happens with `python3 x  # probe`. I reproduced both: `command_parts` returns `[('', 'python3 x')]` and `_expected_run` returns `(None, None)`. Fix: skip a single part only when it is the call's whole text, for example `text = ECHO_EXIT_RE.sub("", call["command"]); parts = command_parts(text); if len(parts) == 1 and parts[0][1] == text.strip(): continue`. `_part_exit()` already gives a lone part the call's exit, so the builder's exit rule holds. Add `_parted()` cases to `tests/test_evidence_record.py` for a comment line before a single command and for a trailing comment on a single command, each with exit 0 (counted) and exit 1 (red for the builder). The current test cites a command from `cd wt && python3 x.py`, which has two parts and so hides this.

Evidence: plugins/factory/scripts/evidence.py:796
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] a call holding one command and a comment (`# probe\npython3 x`, `python3 x # run it`, `python3 x\n# done`) cited as `python3 x` still reads "the session never ran it", for both the builder and the behaviour check.

plugins/factory/scripts/evidence.py:796: a call holding one command and a comment (`# probe\npython3 x`, `python3 x # run it`, `python3 x\n# done`) cited as `python3 x` still reads "the session never ran it", for both the builder and the behaviour check. `command_parts()` now returns the one part `python3 x`, but `_part_run()` skips any call with fewer than two parts (`if len(parts) < 2`), and the whole-call match still compares the text with the comment in it. The intent's Outcome says `# probe\npython3 x` has the part `python3 x`, and its Problem is that such a citation reads as never run. Let a lone part whose text differs from the call's stripped command be matched, and add an `evidence_problems()` test for a single command under a comment line.

Evidence: plugins/factory/scripts/evidence.py:796
Class: behaviour review, round 1
Disposition: fixed
By: behaviour
