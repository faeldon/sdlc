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

Skill evals: ran, 3 of 3; run: .sdlc/reports/cases-2026-12-25-1
Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] a `Retire`, `Set` or `Update <id>` line placed after the first entry is filed as that entry's prose, so the retirement or set silently doesn't happen and the commit says only `File <id>`; refuse an unfenced line matching those three patterns inside an entry

scripts/sdlc.py:7384: a `Retire`, `Set` or `Update <id>` line placed after the first entry is filed as that entry's prose, so the retirement or set silently doesn't happen and the commit says only `File <id>`; refuse an unfenced line matching those three patterns inside an entry

Evidence: scripts/sdlc.py:7384
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] `entries` lets `UnicodeDecodeError` or `OSError` escape as a traceback on an unreadable register, and every filing skill runs it first; print a refusal and exit 1, as `inbox-commit` does (`retro.py`'s `_register_plan` doesn't catch it either)

scripts/sdlc.py:12340: `entries` lets `UnicodeDecodeError` or `OSError` escape as a traceback on an unreadable register, and every filing skill runs it first; print a refusal and exit 1, as `inbox-commit` does (`retro.py`'s `_register_plan` doesn't catch it either)

Evidence: scripts/sdlc.py:12340
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [nit] [correctness] for a retag the question previews "the heading and lines as they become", but the edit file now holds the whole entry, retyped by the model; say "the whole entry as it becomes" here and at line 249, so the yes sees any changed prose

skills/bug/SKILL.md:223: for a retag the question previews "the heading and lines as they become", but the edit file now holds the whole entry, retyped by the model; say "the whole entry as it becomes" here and at line 249, so the yes sees any changed prose

Evidence: skills/bug/SKILL.md:223
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [nit] [correctness] `entries` prints the whole register inside a chain with `config`, `bugs` and `upstream` (`triage` and `intent` chain it too).

skills/bug/SKILL.md:37: `entries` prints the whole register inside a chain with `config`, `bugs` and `upstream` (`triage` and `intent` chain it too). This register is already 17 KB, and past the Bash output limit the other commands' output drops out of the preview; run `entries` as its own call

Evidence: skills/bug/SKILL.md:37
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [contract] `register.read(home, "HEAD")` sits outside the `try` that handles `UnicodeDecodeError`, so a committed register that isn't UTF-8 ends in a traceback instead of a refusal; nothing has been written by then.

scripts/sdlc.py:12495: `register.read(home, "HEAD")` sits outside the `try` that handles `UnicodeDecodeError`, so a committed register that isn't UTF-8 ends in a traceback instead of a refusal; nothing has been written by then. Move it inside the `try`

Evidence: scripts/sdlc.py:12495
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F6. [important] [correctness] [code] The new edit-file reader gives a misleading refusal for a malformed verb line.

tests/test_register_edits.py:303: [code] The new edit-file reader gives a misleading refusal for a malformed verb line. `Update 2026-10-01-1:`, `Set 2026-10-01-1 theme: x` and a fenced entry each got only "line 1: neither a `Retire <id>: <reason>` line nor an entry", which never mentions `Update` or `Set`. Make the edit-file refusal name every accepted form (`Retire <id>: <reason>`, `Set <id> <Priority|Theme|Issue>: <value>`, `Update <id>`, an unfenced `## [<id>] …` entry). Add cases for those three shapes that assert that text. The "a stray line" case asserts only `line 1: `.

Evidence: tests/test_register_edits.py:303
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] [code] `REFUSED` mostly asserts the diagnosis and not the mend, so dropping "take a new id from `next-entry`" or "fence it" leaves every case green.

tests/test_register_edits.py:275: [code] `REFUSED` mostly asserts the diagnosis and not the mend, so dropping "take a new id from `next-entry`" or "fence it" leaves every case green. Assert the fix text in each case. Where a message has none, add it: an id not in the register, two operations on one id, a repeated key line, an unclosed fence, and an update or set that changes nothing. Also add the missing case for `` `Update <id>` is there twice ``, which no test reaches.

Evidence: tests/test_register_edits.py:275
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] The edit file is a new reader of agent-written text, but it is tested only on short invented entries.

tests/test_register_edits.py:314: The edit file is a new reader of agent-written text, but it is tested only on short invented entries. Add round-trip cases (file, then update, then retire) built from several real entry shapes copied from the register's history, with names neutralised. Include a multi-paragraph idea, a nit with `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:`, a bug with `Severity:` and `Issue:`, and an entry holding a list or a code block.

Evidence: tests/test_register_edits.py:314
Class: test review, round 1
Disposition: wrong
Reason: it shows no defect and no requirement without a test; fenced blocks, multi-line prose and bug key lines are already covered, and the test reviewer's probe found all 153 recent entries pass the read-back check
By: test

## F9. [nit] [correctness] no test passes `--reason` together with `--from`, so the new "a reason is on the file's `Retire` line" refusal can be removed with the suite still green

scripts/sdlc.py: no test passes `--reason` together with `--from`, so the new "a reason is on the file's `Retire` line" refusal can be removed with the suite still green

Evidence: scripts/sdlc.py
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F10. [nit] [correctness] the `except BaseException: undo()` around writing the report has no test; make `retro_report` raise and assert the register is put back

scripts/retro.py: the `except BaseException: undo()` around writing the report has no test; make `retro_report` raise and assert the register is put back

Evidence: scripts/retro.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F11. [nit] [correctness] neither `inbox-commit --from` nor `retro-commit --from` has a test for `write()` refusing ("the register wasn't written")

scripts/retro.py: neither `inbox-commit --from` nor `retro-commit --from` has a test for `write()` refusing ("the register wasn't written")

Evidence: scripts/retro.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [nit] [correctness] `test_the_edit_file_is_written_only_after_the_yes` reads only `SKILL.md`, so a side file such as retro's `insights.md` could name the edit file before the WAIT

tests/test_skills.py: `test_the_edit_file_is_written_only_after_the_yes` reads only `SKILL.md`, so a side file such as retro's `insights.md` could name the edit file before the WAIT

Evidence: tests/test_skills.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F13. [pre-existing] [correctness] it says ship deletes each nit taken in, but close does that in the `Close` commit.

docs/REFERENCE.md:1230: it says ship deletes each nit taken in, but close does that in the `Close` commit.

Evidence: docs/REFERENCE.md:1230
Class: behaviour review, round 1
Disposition: recorded
By: behaviour

## F14. [important] [context] the edited line says `inbox.md` (a host's template) replaces what the register starts as "when the first entry is filed in a repo with none".

docs/REFERENCE.md:779: the edited line says `inbox.md` (a host's template) replaces what the register starts as "when the first entry is filed in a repo with none". That isn't so for close. `register_plan()` calls `plan(landing=True)`, and `register_file.plan()` skips the template in a landing (`if was is None and edits["file"] and not landing`), so held entries filed by close start a register with no heading. Edit: "when `inbox-commit --from` or `retro-commit --from` files the first entry in a repo with none (close, filing a change's held entries, starts it with no template)".

Evidence: docs/REFERENCE.md:779
Class: docs review, round 1
Disposition: fixed
By: docs

## F15. [important] [context] it says `/sdlc:idea --themes` proposes themes "from the main checkout".

docs/REFERENCE.md:1244: it says `/sdlc:idea --themes` proposes themes "from the main checkout". This diff removes that restriction from `skills/idea/SKILL.md`, and `Set` lines now work from any checkout. Edit: replace "behind a single approval, from the main checkout, and commits them" with "behind a single approval, from any checkout, and commits them in the main checkout".

Evidence: docs/REFERENCE.md:1244
Class: docs review, round 1
Disposition: fixed
By: docs

## F16. [important] [context] "The current register is read and changed through one interface, the backend `register_of()` names" is false for the factory.

AGENTS.md:280: "The current register is read and changed through one interface, the backend `register_of()` names" is false for the factory. `factory.py` and `autopilot.py` read `.sdlc/work/inbox.md` with their own parsing, and `train.py`'s `drop_entries()` rewrites a checkout's copy directly. A second backend written on this sentence would miss them. Edit: "`sdlc.py` reads and changes the current register through one interface, … (the factory still reads the file itself, and a train's `drop_entries()` edits it)".

Evidence: AGENTS.md:280
Class: docs review, round 1
Disposition: fixed
By: docs

## F17. [important] [context] the new row calls `scripts/register_file.py` "the one code that reads or writes it", but the factory's scripts read the file, and `train.py` writes it.

docs/CONTRIBUTING.md:387: the new row calls `scripts/register_file.py` "the one code that reads or writes it", but the factory's scripts read the file, and `train.py` writes it. Edit: "the one code in `scripts/` that reads or writes it (the factory's scripts have their own readers, and a train's `drop_entries()` edits it)".

Evidence: docs/CONTRIBUTING.md:387
Class: docs review, round 1
Disposition: fixed
By: docs

## F18. [important] [context] "The code reaches the inbox through one interface, `register_of()` in `sdlc.py`" has the same overstatement.

docs/REFERENCE.md:1089: "The code reaches the inbox through one interface, `register_of()` in `sdlc.py`" has the same overstatement. Edit: "`sdlc.py` reaches the inbox through one interface, `register_of()`, whose one backend today is `scripts/register_file.py`; the factory's scripts still read the file themselves."

Evidence: docs/REFERENCE.md:1089
Class: docs review, round 1
Disposition: fixed
By: docs

## F19. [pre-existing] [context] it says a change's `idea:` seeds and taken-in nits are deleted by ship ("and ship deletes each").

docs/REFERENCE.md:1230: it says a change's `idea:` seeds and taken-in nits are deleted by ship ("and ship deletes each"). Close deletes them, in the `Close` commit. `notes.md`'s unticked line lists other places with the same error but not this one.

Evidence: docs/REFERENCE.md:1230
Class: docs review, round 1
Disposition: recorded
By: docs

## F20. [nit] [context] "two operations on one id" is refused, but several `Set` lines on different keys of one id are accepted

docs/REFERENCE.md:1079: "two operations on one id" is refused, but several `Set` lines on different keys of one id are accepted

Evidence: docs/REFERENCE.md:1079
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F21. [nit] [correctness] `entries` still prints the whole register inside a `&&` chain with `config`, `bugs` and `upstream`.

skills/bug/SKILL.md:37: `entries` still prints the whole register inside a `&&` chain with `config`, `bugs` and `upstream`. Past the Bash output limit, the other commands' output drops out of the preview; run `entries` as its own call.

Evidence: skills/bug/SKILL.md:37
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F22. [nit] [context] "two operations on one id" is refused, but several `Set` lines on different keys of one id are accepted.

docs/REFERENCE.md:1080: "two operations on one id" is refused, but several `Set` lines on different keys of one id are accepted. I found no check against this in `register_file.py`. `sdlc.py:7421` refuses only the same key set twice.

Evidence: docs/REFERENCE.md:1080
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
