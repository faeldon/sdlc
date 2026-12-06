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

## F1. [nit] [correctness] `_shown_setup()` re-reads and re-parses `shown`, which `_shown_refusals()` has already parsed.

plugins/factory/scripts/factory.py:9150: `_shown_setup()` re-reads and re-parses `shown`, which `_shown_refusals()` has already parsed. One shared reader would do.

Evidence: plugins/factory/scripts/factory.py:9150
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [nit] [correctness] `ENTRY_TITLE_RE` sits between functions, away from the other module-level regexes.

plugins/factory/scripts/factory.py:8610: `ENTRY_TITLE_RE` sits between functions, away from the other module-level regexes.

Evidence: plugins/factory/scripts/factory.py:8610
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [important] [correctness] `seed`'s `id` argument is now `nargs="+"`, so `args.id` is a list.

plugins/factory/scripts/factory.py:9909: `seed`'s `id` argument is now `nargs="+"`, so `args.id` is a list. `main()` passes it to `change_root(root, args.id)`, which calls `names_change` and then `ident.isdigit()`. Every real `factory.py seed …` call, one id or several, crashes with `AttributeError: 'list' object has no attribute 'isdigit'` before `cmd_seed` runs. R1 and R13's S1 therefore cannot run end to end. The tests pass because they call `cmd_seed` directly and never go through `main()`. The fix is for `main()` or `change_root` to skip or normalise a list `id`, and for a test to run `seed` through the CLI.

Evidence: plugins/factory/scripts/factory.py:9909
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F4. [important] [context] It says `_run_check()` holds "the only places it runs a host's command".

plugins/factory/README.md:834: It says `_run_check()` holds "the only places it runs a host's command". `open-seed` now also runs the base branch's `[commands] worktree_setup` (`_run_setup()`). AGENTS.md already carries the exception. Edit: after "`_run_check()`)" add "; but for `open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it, and never under autopilot (`_run_setup()`)".

Evidence: plugins/factory/README.md:834
Class: docs review, round 1
Disposition: fixed
By: docs

## F5. [important] [context] It says `sdlc.py nits` gives each entry a `building` key.

docs/REFERENCE.md:655: It says `sdlc.py nits` gives each entry a `building` key. The diff adds a `taken_by` key to the same report: the open change that takes the nit on a `Nits taken in:` or held `Retire` line, else null. Edit: after "name or null", add "`nits` also gives each a `taken_by` key, the open change that takes it on a `Nits taken in:` line or a held `Retire` line, else null."

Evidence: docs/REFERENCE.md:655
Class: docs review, round 1
Disposition: fixed
By: docs

## F6. [nit] [context] it covers `/sdlc:intent` batches only, with no pointer to build's multi-seed form.

README.md:98: it covers `/sdlc:intent` batches only, with no pointer to build's multi-seed form. The factory README covers it.

Evidence: README.md:98
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [correctness] `_shown_setup()` re-reads and re-parses `shown`, which `_shown_refusals()` has already parsed.

plugins/factory/scripts/factory.py:9173: `_shown_setup()` re-reads and re-parses `shown`, which `_shown_refusals()` has already parsed. One shared reader would do.

Evidence: plugins/factory/scripts/factory.py:9173
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F8. [nit] [correctness] `ENTRY_TITLE_RE` sits between functions, away from the other module-level regexes.

plugins/factory/scripts/factory.py:8625: `ENTRY_TITLE_RE` sits between functions, away from the other module-level regexes.

Evidence: plugins/factory/scripts/factory.py:8625
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [nit] [context] the build summary says "a seed's register id", where it now takes several ids.

docs/FEATURES.md:95: the build summary says "a seed's register id", where it now takes several ids.

Evidence: docs/FEATURES.md:95
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F10. [nit] [context] the README says the seed folder is "named by its first id", and the sentence then breaks across lines.

plugins/factory/README.md:30: the README says the seed folder is "named by its first id", and the sentence then breaks across lines. It reads fine, but it could say "the group's lead id" to match the code and `AGENTS.md`.

Evidence: plugins/factory/README.md:30
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
