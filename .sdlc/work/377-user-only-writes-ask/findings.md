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

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-15-1

## F1. [important] [correctness] a really typed skill is never recognised, so every skill's own writes are denied.

scripts/guard.py:96: a really typed skill is never recognised, so every skill's own writes are denied. Claude Code writes `<command-message>sdlc:intent</command-message>\n<command-name>/sdlc:intent</command-name>\n<command-args>…`. In this machine's transcripts, all 112 `sdlc` command entries I matched start with `<command-message>`. `COMMAND_RE` is anchored on `<command-name>`, so the entry is skipped and `active_skill()` returns None; I ran it on that shape and got `None`. Another plugin's command in the same shape would also be skipped, leaving an earlier `sdlc` skill active, against R6. Fix it in `guard.py` only: strip a leading `^\s*<command-message>[^<]*</command-message>\s*` from `text` before `metrics.COMMAND_RE.match` and `metrics.SKILL_RE.match`. Add tests in `tests/test_guard.py` with the real three-tag shape: an `sdlc` skill passes its own step, and `/sdlc-factory:land` or another plugin's command ends the span. `test_metrics.cmd()` alone doesn't produce this shape.

Evidence: scripts/guard.py:96
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `TEXT_COMMAND_RE` makes `:<skill>` optional, so a plain reply that starts with a path or word after a slash ends the skill.

scripts/guard.py:54: `TEXT_COMMAND_RE` makes `:<skill>` optional, so a plain reply that starts with a path or word after a slash ends the skill. In an interview under `/sdlc:intent`, the reply `/tmp is where drafts live` makes `active_skill()` return `tmp` (I ran it), and `new` is then denied, against R5. The plan says text form is `/<plugin>:<skill>`. Make the colon part required (`[A-Za-z0-9_-]+:[A-Za-z0-9_-]+`) and add a test with such a reply; typed built-ins like `/compact` still end the span through `COMMAND_RE`.

Evidence: scripts/guard.py:54
Class: code review, round 1
Disposition: fixed
By: code

## F3. [pre-existing] [correctness] `COMMAND_RE` only matches an entry that starts with `<command-name>`.

scripts/metrics.py:292: `COMMAND_RE` only matches an entry that starts with `<command-name>`. A non-`sdlc` command written `<command-message>` first is therefore not counted as a command, and its tags may be counted as the person's words.

Evidence: scripts/metrics.py:292
Class: code review, round 1
Disposition: recorded
By: code

## F4. [pre-existing] [correctness] `test_a_sessions_bash_timeouts_make_room_for_the_wait` doesn't clear inherited `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS`, so it fails in a builder session (from `notes.md`; I didn't rerun it).

tests/test_machine.py:2402: `test_a_sessions_bash_timeouts_make_room_for_the_wait` doesn't clear inherited `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS`, so it fails in a builder session (from `notes.md`; I didn't rerun it).

Evidence: tests/test_machine.py:2402
Class: code review, round 1
Disposition: recorded
By: code

## F5. [important] [correctness] R5 is only tested with `test_metrics.cmd()`, which puts `<command-name>` first, and the guard fails on the shape real sessions write.

tests/test_guard.py: R5 is only tested with `test_metrics.cmd()`, which puts `<command-name>` first, and the guard fails on the shape real sessions write. A typed plugin skill is recorded as `<command-message>sdlc:intent</command-message>\n<command-name>/sdlc:intent</command-name>\n<command-args>…</command-args>`; all 112 typed `sdlc` commands I counted in local session transcripts start with `<command-message>`. `scripts/guard.py` `active_skill()` uses the start-anchored `metrics.COMMAND_RE.match`, so it returns `None` for that entry (I ran it), and every guarded step is denied inside its own skill. Add that shape to the R5 pass cases, and one such `sdlc-factory:land` after `/sdlc:intent` to the R6 deny cases. Then fix `active_skill()` to accept the leading `<command-message>` block while still ignoring a tag quoted inside prose.

Evidence: tests/test_guard.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R6's harness cases can't fail.

tests/test_guard.py: R6's harness cases can't fail. `task-notification`, `compaction` and `compaction-after-a-skill` put `Task done: ` or `Summary: ` before the quoted tag, so the start-anchored match rejects them with or without `metrics._harness(entry)`, and deleting that check leaves every test green. Make the harness entry's text begin with the command (`user(0, QUOTE, origin={"kind": "task-notification"})`, the same with `isCompactSummary=True`, and one ` /sdlc:intent` text form). Also add a pass case where a harness entry beginning `/other:thing` follows a typed `/sdlc:intent` and does not end its span.

Evidence: tests/test_guard.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [nit] [correctness] no test reaches `decide()`'s "the plugin's skills couldn't be read" `ask`; stub `guard.guarded` to raise on a `new` call and assert `ask`

tests/test_guard.py:1: no test reaches `decide()`'s "the plugin's skills couldn't be read" `ask`; stub `guard.guarded` to raise on a `new` call and assert `ask`

Evidence: tests/test_guard.py:1
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F8. [nit] [correctness] `test_no_agent_or_factory_skill_runs_sdlc_by_hand` passes if its three globs match nothing; assert each finds files

tests/test_guard.py:123: `test_no_agent_or_factory_skill_runs_sdlc_by_hand` passes if its three globs match nothing; assert each finds files

Evidence: tests/test_guard.py:123
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F9. [nit] [correctness] the end-to-end run uses `sys.executable`, not the hook's `uv run --quiet --script` command that the plan names, so the PEP 723 block is never exercised as the hook runs it

tests/test_guard.py:380: the end-to-end run uses `sys.executable`, not the hook's `uv run --quiet --script` command that the plan names, so the PEP 723 block is never exercised as the hook runs it

Evidence: tests/test_guard.py:380
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [important] [correctness] the guard denies a skill's own write steps after the person types the skill.

scripts/guard.py:96: the guard denies a skill's own write steps after the person types the skill. Real sessions record a typed command as `<command-message>sdlc:intent</command-message>` followed by `<command-name>/…`, but `metrics.COMMAND_RE` only matches `<command-name>/` at the start of the text, so `active_skill()` skips the typed command. With that shape, `sdlc.py new` after `/sdlc:intent` prints `deny`, while spec R5 says it prints nothing. All 112 typed `sdlc` commands in this machine's transcripts have this shape, so every skill run would be refused at its first write. Fix: allow the leading `<command-message>` block, for other plugins' commands too so they still end the span, and add that real shape to the R5 and R6 tests in `tests/test_guard.py`, which only build the `<command-name>`-first shape.

Evidence: scripts/guard.py:96
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F11. [nit] [context] "the skill's own rules decide, with no prompt beyond its WAIT" reads as a promise about the whole run.

docs/REFERENCE.md:566: "the skill's own rules decide, with no prompt beyond its WAIT" reads as a promise about the whole run. What the diff guarantees is narrower: the guard adds no prompt. Saying "and the guard adds no prompt" would claim only that.

Evidence: docs/REFERENCE.md:566
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F12. [nit] [context] the README names only the `SessionStart` hook.

README.md:211: the README names only the `SessionStart` hook. A user whose session is refused a step would find the guard sooner with one sentence there pointing to REFERENCE.md's *The user-only guard*. Nothing there is false now.

Evidence: README.md:211
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
