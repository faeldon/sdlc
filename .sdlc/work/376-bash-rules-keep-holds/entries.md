# 376-bash-rules-keep-holds — entries

## [2026-12-14-27] [idea] Catch Bash rule matcher drift when `claude` updates

Left undone by 376-bash-rules-keep-holds, carried forward when it landed: Matcher drift on a later `claude`: since D1, `deny` and `ask` rules always fall back, so drift can no longer unbind one; a later release that matched the wrapper could still make a host's narrow `allow` rule stop matching under `auto`, sending a call to the classifier. A follow-up could rerun the capture's recipe as a person's step on each `claude` update. Not in this change's scope.
See .sdlc/work/376-bash-rules-keep-holds/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-28] [nit] "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers" says nothing new, because any `claude` below `COMMAND_SLOTS_FROM` (the same 2.1.346) already falls back whatever its rules.

Raised by the code review of 376-bash-rules-keep-holds, round 1: docs/REFERENCE.md:314: "a `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which no finding covers" says nothing new, because any `claude` below `COMMAND_SLOTS_FROM` (the same 2.1.346) already falls back whatever its rules. The same clause is in `plugins/factory/README.md` (around line 390) and in `command_slots()`'s docstring ("and before it, any Bash rule does"). Cut it to "a `claude` older than 2.1.346" in all three; `RULES_MATCH_FROM` only starts to matter if the two constants diverge.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: med
Raised by: 376-bash-rules-keep-holds (correctness)

## [2026-12-14-29] [nit] no synthetic capture has `plain` running under `default` (the `echo` case the builder hit) or `plain` not running under `bypassPermissions`, so dropping either `plain` condition from `rules_finding()` fails no test; add one capture for each that expects None

Raised by the test review of 376-bash-rules-keep-holds, round 1: tests/test_machine.py:1786: no synthetic capture has `plain` running under `default` (the `echo` case the builder hit) or `plain` not running under `bypassPermissions`, so dropping either `plain` condition from `rules_finding()` fails no test; add one capture for each that expects None

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 376-bash-rules-keep-holds (correctness)

## [2026-12-14-30] [nit] every test that expects holds to stay on with a Bash rule runs at exactly `RULES_MATCH_FROM`, so `version == RULES_MATCH_FROM` in place of `>=` would pass the suite, though R5 and R6 say "at or above"; add one case with a newer `claude` and an `allow` rule

Raised by the test review of 376-bash-rules-keep-holds, round 1: tests/test_machine.py:2136: every test that expects holds to stay on with a Bash rule runs at exactly `RULES_MATCH_FROM`, so `version == RULES_MATCH_FROM` in place of `>=` would pass the suite, though R5 and R6 say "at or above"; add one case with a newer `claude` and an `allow` rule

Theme: tests
Paths: tests/test_machine.py
Cost: S
Value: med
Raised by: 376-bash-rules-keep-holds (correctness)

## [2026-12-14-31] [nit] "nothing is newly allowed or refused" rests on the 2.1.346 capture, but newer versions also hold per command.

Raised by the docs review of 376-bash-rules-keep-holds, round 1: plugins/factory/README.md:372: "nothing is newly allowed or refused" rests on the 2.1.346 capture, but newer versions also hold per command. Say that they are taken to match the same way until the capture is rerun with the recipe in the fixture's `how`. The `factory.py` comment only calls the version a lower bound, and `notes.md` already records the drift risk for `allow` rules under `auto`.

Theme: docs
Paths: plugins/factory/README.md
Cost: S
Value: med
Raised by: 376-bash-rules-keep-holds (context)
