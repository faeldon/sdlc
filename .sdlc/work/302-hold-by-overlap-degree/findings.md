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

## F1. [important] [correctness] `git diff -U0` follows the user's git config.

plugins/factory/scripts/factory.py:2017: `git diff -U0` follows the user's git config. With `diff.external` or `GIT_EXTERNAL_DIFF` set (difftastic, for example), or `color.ui=always`, the output has no line starting `@@` (I checked both: 0 matches). `_hunks()` then returns nothing, `touched` is empty and a same-code overlap silently gets `hold: false`. Pass `--no-ext-diff --no-textconv --no-color`, and add a test that sets `diff.external` (or `color.ui=always`) in the open change's repo and still expects `named_fn` on `touched`.

Evidence: plugins/factory/scripts/factory.py:2017
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] R2's "each single-asterisk italic span" is missed in two common cases, so the wait doesn't hold.

plugins/factory/scripts/factory.py:1894: R2's "each single-asterisk italic span" is missed in two common cases, so the wait doesn't hold. An italic wrapped across a line (`*Writing a\ntracker*`, usual in 100-column intents) gives nothing. An italic holding a code span (``*`.sdlc/work/` and worktrees*``) also gives nothing, and ``*The `held` record*`` gives `The   record`, because code spans are blanked before the italics are read. Keep a code span's text inside an italic (drop only its backticks, and don't let a `*` inside code open or close one). Let an italic cross a single newline, with its whitespace collapsed to one space. Add both cases to `test_named_symbols_reads_spans_and_never_a_path`.

Evidence: plugins/factory/scripts/factory.py:1894
Class: code review, round 1
Disposition: fixed
By: code

## F3. [important] [correctness] parts of R4 and the spec's edge cases have code but no test that would fail without it.

tests/test_factory.py:562: parts of R4 and the spec's edge cases have code but no test that would fail without it. These are an insertion hunk (`-a,0`) inside a named function, a shared path the open change deleted (every named span is `touched`), and a path git can't read (`unread`, so the wait holds). Only the wording of `unread` is tested, from a hand-built dict. Add a case for each through `_wait()`, asserting `touched` or `unread`, and `hold`.

Evidence: tests/test_factory.py:562
Class: code review, round 1
Disposition: fixed
By: code

## F4. [nit] [correctness] the `numstat` call lacks the `if fork else None` guard its neighbours have.

plugins/factory/scripts/factory.py:2018: the `numstat` call lacks the `if fork else None` guard its neighbours have. With no merge base and an untracked shared path, `None` reaches `subprocess.run` and raises `TypeError` instead of reading `unread`

Evidence: plugins/factory/scripts/factory.py:2018
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F5. [nit] [correctness] an `unread` path returns before `; sensitive` is added, although R7 marks every sensitive path

plugins/factory/scripts/factory.py:1567: an `unread` path returns before `; sensitive` is added, although R7 marks every sensitive path

Evidence: plugins/factory/scripts/factory.py:1567
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [correctness] `named_paths()` rebuilds its basename index over every tracked file for each backticked span.

plugins/factory/scripts/factory.py:1887: `named_paths()` rebuilds its basename index over every tracked file for each backticked span. On a large host that is spans × files on every `start`; build the index once

Evidence: plugins/factory/scripts/factory.py:1887
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [nit] [correctness] a shared binary or non-UTF-8 file always reads `unread` and so always holds, whatever the texts name.

plugins/factory/scripts/factory.py:2017: a shared binary or non-UTF-8 file always reads `unread` and so always holds, whatever the texts name. The spec's `unread` case was about git failing

Evidence: plugins/factory/scripts/factory.py:2017
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F8. [important] [correctness] R4's "diff against the open change's fork" has no test that would fail without it.

tests/test_factory.py: R4's "diff against the open change's fork" has no test that would fail without it. Every open-change edit in the 302 tests is uncommitted, so `overlap_of()` diffing against `HEAD` would still pass. Add one that commits the edit to `named_fn` on 288's branch and asserts `touched == ["named_fn"]` and `hold` true.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] R4's "the span is read from the file at the fork" has no test.

tests/test_factory.py: R4's "the span is read from the file at the fork" has no test. Every edit keeps the line numbers, so reading spans from the worktree's text would still pass. Add one where 288 inserts several lines above `named_fn` and also edits its body, and one where the same shift comes with an edit to `other_fn` only. Assert `touched` for each.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F10. [important] [correctness] R4's insertion rule (`-a,0` lies at old line `a`) has no test, since every hunk in the tests is a one-line replacement.

tests/test_factory.py: R4's insertion rule (`-a,0` lies at old line `a`) has no test, since every hunk in the tests is a one-line replacement. Add a pure `_hunks()` case for `-a,0`, `-a` and `-a,n`, or a pure insertion inside `named_fn` that asserts it is touched.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F11. [important] [correctness] R4's "a deleted path touches every span it had", also a spec edge case, has no test.

tests/test_factory.py: R4's "a deleted path touches every span it had", also a spec edge case, has no test. Removing the `else: out["touched"] = named` branch would fail nothing. Add one where 288 unlinks `src/run_state.py` and assert `touched == ["named_fn"]` and `hold` true.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F12. [important] [correctness] the spec's error-path edge case (git can't read a path, so it is `unread` and the wait holds) is tested only as wording, from a hand-built dict.

tests/test_factory.py: the spec's error-path edge case (git can't read a path, so it is `unread` and the wait holds) is tested only as wording, from a hand-built dict. Nothing fails if `overlap_of()` never sets `unread` or `waits_on()` drops `o["unread"]` from `hold`. Add one with a named file that isn't UTF-8 at the fork and assert `unread` and `hold` true. Also cover `overlap_of(tree, None, …)`: from reading the code, the `numstat` call at `factory.py` passes `None` to git without the `if fork` guard its neighbours have, so it would raise `TypeError` instead of returning `unread`.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F13. [important] [correctness] R3's heading match (ignoring case, `` ` `` and `*` removed, or the symbol as a whole word) and its `function` lines have no test.

tests/test_factory.py: R3's heading match (ignoring case, `` ` `` and `*` removed, or the symbol as a whole word) and its `function` lines have no test. The only heading match tested is exact, and it is on a rewrap. Add cases for a heading differing in case and carrying backticks, for a symbol inside a longer heading but not as part of a word, and for a JS `function` or `export function` span. Include one non-layout edit to a named `.md` section that asserts `hold` true.

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: fixed
By: test

## F14. [nit] [correctness] `test_each_wait_is_shown_with_its_measure` builds a sensitive, non-holding wait but never asserts `wait["hold"] is False`, so R6's "`sensitive` never decides" is unpinned

tests/test_factory.py: `test_each_wait_is_shown_with_its_measure` builds a sensitive, non-holding wait but never asserts `wait["hold"] is False`, so R6's "`sensitive` never decides" is unpinned

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F15. [nit] [correctness] nothing shows `sensitive` is read from the base branch's config rather than a worktree's, since every tree inherits the same file

tests/test_factory.py: nothing shows `sensitive` is read from the base branch's config rather than a worktree's, since every tree inherits the same file

Evidence: tests/test_factory.py
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F16. [nit] [context] the section comment still says that with any wait, the question puts the hold first.

plugins/factory/scripts/factory.py:1746: the section comment still says that with any wait, the question puts the hold first. That is now true only when a wait's `hold` is true (`depends_on`, the same code, or an unread path).

Evidence: plugins/factory/scripts/factory.py:1746
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F17. [nit] [context] plugins/factory/skills/build/SKILL.md:161 and :397: both give the hold rule as `depends_on` or the same code, but a path git couldn't read (`unread`) also holds.

plugins/factory/skills/build/SKILL.md:161 and :397: both give the hold rule as `depends_on` or the same code, but a path git couldn't read (`unread`) also holds. The `waits_on()` docstring that line 161 points to does say so.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F18. [nit] [context] the measure is listed as same code, layout only or only mentioned.

plugins/factory/README.md:49: the measure is listed as same code, layout only or only mentioned. It leaves out "names a symbol the open change leaves untouched", which the skill does list.

Evidence: plugins/factory/README.md:49
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
