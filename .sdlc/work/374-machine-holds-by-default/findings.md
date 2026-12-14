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

## F1. [important] [correctness] `hook_settings()` puts `str(hook)` into the hook's `command` without quoting it, and a `command` hook is run by a shell.

plugins/factory/scripts/factory.py:7565: `hook_settings()` puts `str(hook)` into the hook's `command` without quoting it, and a `command` hook is run by a shell. The wrapper lives in the git common dir, so a repo path containing a space (or `(`, `&`, `$`) makes the hook fail with "not found". The call's own timeout is then silently not raised, so R7 and R8 have no effect on that host, and per-command holds are now the default. The hook also passes through the session's prefix to `_run_unheld()`, which runs it with `bash -c`, so it splits there too. Fix: use `"command": shlex.quote(str(hook))`. In `tests/test_machine.py`, make `_hook_of` return the command string and have `test_a_per_command_session_raises_its_calls_timeouts` run it as `["sh", "-c", command]` rather than `[str(hook)]`, with a git common dir whose path contains a space. Today the test runs the file directly, so it can't catch this.

Evidence: plugins/factory/scripts/factory.py:7565
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] R8's cap has no test where `_claude()` wires it.

tests/test_machine.py: R8's cap has no test where `_claude()` wires it. `test_a_per_command_session_raises_its_calls_timeouts` sends `timeout: 1000`, so it still passes if `command_timeout_hook()` gets `10**12`, or `BASH_DEFAULT_TIMEOUT_MS` instead of the raised `BASH_MAX_TIMEOUT_MS`. The `test_command_timeout_*` tests pass their own `cap`, so they don't see this. Set `BASH_MAX_TIMEOUT_MS` with `monkeypatch` (say `700000`, so the test doesn't depend on the runner's environment), run the session's hook with a `timeout` above the cap minus the wait (say `800000`), and assert the raised `timeout` is `700000 + COMMAND_WAIT * 1000`.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F3. [nit] [correctness] the spec's Design gives two error paths that have no test: `_take_hold()` returning `(None, None)` with no lock or content left behind, and `_note_cause()` dropping a missing or unreadable ticket.

tests/test_hand_gate.py: the spec's Design gives two error paths that have no test: `_take_hold()` returning `(None, None)` with no lock or content left behind, and `_note_cause()` dropping a missing or unreadable ticket. Make the hold's write raise `OSError`, then assert `_hand_slot()` still yields its slot and no `sdlc-factory-gate-hold-*` stays.

Evidence: tests/test_hand_gate.py
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F4. [nit] [correctness] `test_the_hold_copies_are_the_factorys` compares the factory's gate hold with a dict written in the test, not with the one `_hand_slot()` builds.

tests/test_hand_gate.py:1552: `test_the_hold_copies_are_the_factorys` compares the factory's gate hold with a dict written in the test, not with the one `_hand_slot()` builds. Read the hold inside `with sdlc._hand_slot(...)` and compare its keys with `theirs`. R14's test does catch a missing required field.

Evidence: tests/test_hand_gate.py:1552
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F5. [nit] [correctness] in `_claude()`, a failed write of the hook wrapper (return 127, both wrappers removed) has no test.

plugins/factory/scripts/factory.py: in `_claude()`, a failed write of the hook wrapper (return 127, both wrappers removed) has no test.

Evidence: plugins/factory/scripts/factory.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F6. [important] [correctness] `hook_settings()` passes the hook wrapper's path as an unquoted shell command (`str(hook)`), so for a repo whose path holds a space the hook exits 127 (`sh: .../my: No such file or directory`) and the call's `timeout` is never raised.

plugins/factory/scripts/factory.py:7564: `hook_settings()` passes the hook wrapper's path as an unquoted shell command (`str(hook)`), so for a repo whose path holds a space the hook exits 127 (`sh: .../my: No such file or directory`) and the call's `timeout` is never raised. That breaks spec R7/R8 and the intent's "a held command's wait for a slot never counts against a timeout the model set". Quote it (`shlex.quote(str(hook))`) and have a test run the hook command through `sh -c` from a path with a space; `test_a_per_command_session_raises_its_calls_timeouts` runs `[str(hook)]` with no shell, so it can't see this.

Evidence: plugins/factory/scripts/factory.py:7564
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F7. [important] [context] it says "a hand gate holds slots without a hold, so the strip's count leaves it out".

docs/REFERENCE.md:1091: it says "a hand gate holds slots without a hold, so the strip's count leaves it out". The hand gate now keeps a hold while it holds its slots (`_take_hold()` in `_hand_slot()`), so the strip and `status`'s `Machine` line count it. Edit: end the sentence at "they make, take or remove none" and drop the parenthesis. At line 1088, change "from the holds the factory's running steps keep" to "from the holds the running steps keep, a hand gate's among them".

Evidence: docs/REFERENCE.md:1091
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [important] [context] it lists "`cause unknown` for a step that doesn't say, a hand gate's".

docs/REFERENCE.md:1083: it lists "`cause unknown` for a step that doesn't say, a hand gate's". A hand gate's ticket now says `slots` or `memory` (`_note_cause()`). Edit: drop ", a hand gate's".

Evidence: docs/REFERENCE.md:1083
Class: docs review, round 1
Disposition: fixed
By: docs

## F9. [important] [context] it says a `check` on a change built by hand leaves it as it was "unless it had to wait for the machine, when its wait row has already made `runs/`".

docs/REFERENCE.md:2238: it says a `check` on a change built by hand leaves it as it was "unless it had to wait for the machine, when its wait row has already made `runs/`". `_append_wait()` now writes only into an existing `runs/`. Edit: cut the "unless …" clause, leaving "(a `check` on a change built by hand leaves it as it was)".

Evidence: docs/REFERENCE.md:2238
Class: docs review, round 1
Disposition: fixed
By: docs

## F10. [important] [context] the same false clause, "unless it had to wait for the machine, when its wait row has already made `runs/`".

plugins/factory/README.md:439: the same false clause, "unless it had to wait for the machine, when its wait row has already made `runs/`". Edit: cut it. At line 419, also change "A step with a change folder that waited" to "A step that waited, in a change whose folder has `runs/`,", since a hand-built change's waiting `check` now adds no `runs/machine-waits.jsonl` row.

Evidence: plugins/factory/README.md:439
Class: docs review, round 1
Disposition: fixed
By: docs

## F11. [important] [context] it says a check inside an agent's session never waits on cores because "its session holds slots for it".

plugins/factory/README.md:349: it says a check inside an agent's session never waits on cores because "its session holds slots for it". With per-command holds now the default, the session holds nothing and the command running the check holds the slot. Edit: "(its session, or per command the command that runs it, holds a slot for it)".

Evidence: plugins/factory/README.md:349
Class: docs review, round 1
Disposition: fixed
By: docs

## F12. [nit] [context] "keeps a hold … so the hand gate's hold counts" says "hold" twice over; "so its slots count on the board's machine strip" is plainer

docs/REFERENCE.md:315: "keeps a hold … so the hand gate's hold counts" says "hold" twice over; "so its slots count on the board's machine strip" is plainer

Evidence: docs/REFERENCE.md:315
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
