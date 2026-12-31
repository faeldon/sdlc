VERDICT: CHANGES

- CHANGE: scripts/trackers/github.py:788: [correctness] This diff takes `AttributeError` out of `pull()`'s `except (ValueError, KeyError, TypeError, AttributeError):`, and the spec doesn't ask for that. `pull()` isn't part of this change. The evidence record shows how it happened (`build/round-1.evidence.md`, Call 19). The builder had added `AttributeError` to `_allows()` and then dropped it again with a global `s.replace("except (ValueError, KeyError, TypeError, AttributeError):", …)`. That replace also matched `pull()`'s handler, which already had `AttributeError` before this change. Since then, a reply with an unexpected shape crashes `/sdlc:review-pr`'s read with a traceback instead of returning `{why}`. Two examples: an `author` that is a string (`(pr.get("author") or {}).get(...)`), or a null `state` (`pr["state"].lower()`). Fix: put `AttributeError` back in `pull()`'s except tuple, so the change's diff to `github.py` touches only `ALLOWS_QUERY`, `proposal()`/`_allows()`, `allow_auto_merge()` and the module docstring.

## Notes

- NIT: skills/setup/drafts.md:98: the reflowed Step 2 line (`your yes`, `<repo>` its `auto_merge.repo`, when …) runs well past the file's wrap width. The rest of the paragraph is wrapped at about 100 columns, so rewrap it. {style S low}
- NIT: skills/setup/drafts.md:286: "turn it on in `<repo>` … after `setup-commit`" followed by "whether or not `setup-commit` ran" reads as two orders for one step. Saying "after `setup-commit` when it ran" would remove the doubt the change set out to settle. {docs S med}

What is done well:
- The name comes from the same GraphQL reading that the offer rests on, so no extra call is made. The fake returns `nameWithOwner` only when the query asks for it, so dropping the field from the query fails the test. The name match runs before the already-on check, so a mismatch is never reported as `changed: false`.
- The shape check runs before any `gh` call, and the tests assert that zero calls are made. The case-insensitive match is tested too.
- R7–R9 and R11 are each covered by a `checks.md` section that greps with `-z` and whitespace classes. These are prose that only a revert could fail, so suite tests aren't needed for them. I read these checks but didn't run them.

Requirements walked:
- R1: `_allows()`, tested.
- R2 and R3: `_pr_defaults()`, tested, including the new no-name case.
- R4, R5 and R6: `cmd_allow_auto_merge`, the CLI `--repo` argument and the tracker's PATCH, each tested.
- R7, R8, R9 and R11: `checks.md`.
- R10: `SKILL.md` has no edit, and the existing `allow-auto-merge *` rule covers the new argument.

The gate record (`build/round-1.gate.md`) shows PASS, scope round. I ran no tests. Everything I ran was read-only: `git diff`, `git status`, `git log -S`, and reads of the change's files and the evidence record.
