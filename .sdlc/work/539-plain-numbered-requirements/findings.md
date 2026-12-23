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

## F1. [important] [correctness] `_plain_words()` doesn't strip every opening that `REQ_SHAPE_RE` (line 491) counts as an `R<n>` item.

plugins/factory/scripts/factory.py:3412: `_plain_words()` doesn't strip every opening that `REQ_SHAPE_RE` (line 491) counts as an `R<n>` item. I ran `change R2 to: R2 (the list) reads well on a phone.` and `**R2 (list)** reads well.` through `rewrite_spec` and `amend_spec` on a plain spec. All four edits succeed, and afterwards `requirement_items()` returns `[]`: every requirement has vanished from the factory's reading, and the spec is left that way. `add a requirement: R1 (save) also …` is the same case. Fix it so that no words an edit writes can turn a plain section into a non-plain one, without garbling the person's text. One way is to have `REQ_SHAPE_RE` ignore the `\s+\(` form on a `<n>.` line. Another is to strip every shape it matches. Add tests with `R2 (…)` and `**R2 (…)**` words for both change and add, asserting the ids still read `R1`, `R2`, ….

Evidence: plugins/factory/scripts/factory.py:3412
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `REQ_SHAPE_RE` starts `^\s*`, so an indented wrapped line of prose counts as an `R<n>` item.

plugins/factory/scripts/factory.py:491: `REQ_SHAPE_RE` starts `^\s*`, so an indented wrapped line of prose counts as an `R<n>` item. On a plain spec, a continuation line `   R1) does.` (from "(as R1) does") or `   R1 (saving) does.` makes `requirement_items()` return `[]`, while `metrics.requirements()` still reads the items. The run then stops exactly as before this change, and the intent's Outcome (a spec with no `R<n>` item reads as metrics reads it) isn't met. A wrapped `R1.` behaves differently but is also wrong: it reads as a single bogus item `R1`. Fix it so that an indented line with no list marker is a continuation and doesn't decide the section's shape, for example `^(?:\s*(?:\d+\.\s+|[-*]\s+))?(?:\*\*)?R\d+…`. Add a test with these wrapped lines. For the `R1.` line, the plain path must also be the one taken.

Evidence: plugins/factory/scripts/factory.py:491
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [context] the new sentence sits before "It is the second fixed edit of an approved spec beside `move`", so "It" now seems to point at `rewrite` or the plain number; write "`amend` is the second…"

docs/REFERENCE.md:2818: the new sentence sits before "It is the second fixed edit of an approved spec beside `move`", so "It" now seems to point at `rewrite` or the plain number; write "`amend` is the second…"

Evidence: docs/REFERENCE.md:2818
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F4. [nit] [context] the edited line, and `plugins/factory/README.md:995`, run well past the wrap width of the lines around them; rewrap them

docs/REFERENCE.md:2818: the edited line, and `plugins/factory/README.md:995`, run well past the wrap width of the lines around them; rewrap them

Evidence: docs/REFERENCE.md:2818
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F5. [important] [correctness] the rework narrowed `REQ_SHAPE_RE` on a `<n>.` line to `REQ_LABEL`, which needs either no bold or closed bold around just the id.

plugins/factory/scripts/factory.py:496: the rework narrowed `REQ_SHAPE_RE` on a `<n>.` line to `REQ_LABEL`, which needs either no bold or closed bold around just the id. So `1. **R1. Saving.** Keeps a draft.` no longer counts as an `R<n>` item, although `REQ_ITEM_RE` reads it.

Evidence: plugins/factory/scripts/factory.py:496
Class: code review, round 2
Disposition: recorded
By: code

## F6. [important] [correctness] `REQ_SHAPE_RE` no longer counts `1.

plugins/factory/scripts/factory.py:495: `REQ_SHAPE_RE` no longer counts `1. **R1. Title.** text` as an `R<n>` item, because `REQ_LABEL` needs the bold closed right after the id. `REQ_ITEM_RE` at `HEAD` does count it. The section is therefore read as plain: item text now starts `**R1. Title.**`, and `change R2 to:` writes `2. <words> (changed by D1)`, which removes the `R2.` id and title. 72 of 299 `spec.md` versions in history that have `R<n>` items now read differently, one with 14 items where `HEAD` reads 12. This breaks the intent's "A spec holding any `R<n>` item reads exactly as it does today". Fix: make every `<n>.` line that `REQ_ITEM_RE` matches, including `**R<n>.` with the bold still open, count as an `R<n>` item. Have `_plain_words()` handle that opening without garbling it, for example `**R2. Title.** x` to `**Title.** x`, so an edit's words still can't unread a plain list. Add a test with `1. **R1. Title.** text` items.

Evidence: plugins/factory/scripts/factory.py:495
Class: behaviour review, round 2
Disposition: recorded
By: behaviour
