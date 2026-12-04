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

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] the `# fmt: skip` on the `_placeholders(_own_folder(...))` call hides a clumsy line break; a local variable would read better

plugins/factory/scripts/factory.py:349: the `# fmt: skip` on the `_placeholders(_own_folder(...))` call hides a clumsy line break; a local variable would read better

Evidence: plugins/factory/scripts/factory.py:349
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [important] [contract] The narrowed `SECRET_NAME` now redacts a name only when it *ends* in a secret's word.

plugins/factory/scripts/factory.py:1995: The narrowed `SECRET_NAME` now redacts a name only when it *ends* in a secret's word. Secrets whose names carry a suffix are no longer redacted, and 244's pattern caught them. I checked this against the patterns in the diff: `SECRET_KEY_BASE=abc123def`, `DB_PASSWORD_PROD=hunter2`, `token_value=zzz` and `password_file=…` all come through unchanged. A builder, resolver or behaviour session that runs `cat .env`, `env` or `printenv` (common when debugging) would write e.g. Rails' `SECRET_KEY_BASE` or a `*_PASSWORD_<ENV>` value into `build/*.evidence.md`. That file is committed and pushed, so the secret stays in the history for good. The fix: keep 244's wide match (a name that *holds* the word, with any `[A-Za-z0-9_]*` suffix) and carve out only what the intent names. Either skip the word when it is the plural `tokens` (`max_tokens`, `num_tokens`, `tokens_used`), or leave a value alone when it is all digits or `true`/`false`. Then add `SECRET_KEY_BASE=…` and `DB_PASSWORD_PROD=…` to the redacted list in `test_redaction_keeps_a_key_that_only_holds_a_secrets_word`, beside `max_tokens: 4096` in the kept list.

Evidence: plugins/factory/scripts/factory.py:1995
Class: security review, round 1
Disposition: fixed
By: security

## F3. [nit] [contract] the comment above `_record_evidence()`'s call still says a record that can't be written stops nothing and the reply is judged as before; say it is noted in `runs/unrecorded` and the reply stops

plugins/factory/scripts/factory.py:7093: the comment above `_record_evidence()`'s call still says a record that can't be written stops nothing and the reply is judged as before; say it is noted in `runs/unrecorded` and the reply stops

Evidence: plugins/factory/scripts/factory.py:7093
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F4. [nit] [context] the redaction sentence runs on as one very long line, past the wrapping used elsewhere.

plugins/factory/README.md:329: the redaction sentence runs on as one very long line, past the wrapping used elsewhere.

Evidence: plugins/factory/README.md:329
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F5. [nit] [correctness] the `# fmt: skip` on the `_placeholders(_own_folder(...))` call hides a clumsy line break; a local variable would read better

plugins/factory/scripts/factory.py:2077: the `# fmt: skip` on the `_placeholders(_own_folder(...))` call hides a clumsy line break; a local variable would read better

Evidence: plugins/factory/scripts/factory.py:2077
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [nit] [correctness] `tokens` is skipped as a plural, so a secret named `AUTH_TOKENS=abc` is left unredacted.

plugins/factory/scripts/factory.py:1997: `tokens` is skipped as a plural, so a secret named `AUTH_TOKENS=abc` is left unredacted. The `token(?!s)` carve-out has no test that pins this edge, and the likelihood is low

Evidence: plugins/factory/scripts/factory.py:1997
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F7. [nit] [context] the redaction sentence runs on as one very long line (142 characters), past the wrapping used elsewhere.

plugins/factory/README.md:329: the redaction sentence runs on as one very long line (142 characters), past the wrapping used elsewhere.

Evidence: plugins/factory/README.md:329
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [correctness] the `NO_EXIT` comment now says "filed with no evidence record", but the constant still includes `3 passed` output and no `exit:` line.

tests/test_land.py:3042: the `NO_EXIT` comment now says "filed with no evidence record", but the constant still includes `3 passed` output and no `exit:` line. A reader may take the missing `exit:` as the cause

Evidence: tests/test_land.py:3042
Class: test review, landing round 3
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: test
