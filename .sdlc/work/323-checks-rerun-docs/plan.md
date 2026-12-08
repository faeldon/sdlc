---
id: 323
slug: checks-rerun-docs
kind: plan
created: 2026-12-08
updated: 2026-12-08
---

# 323 — Who runs a host's command and who reruns a change's checks, said truly everywhere · plan

> Written after reading the code: the Tier 1 Approach touches five files, so the work order and
> its checks are kept here.

## Files to change

- `plugins/factory/scripts/factory.py`: `_run_check()`'s docstring only, "the one function that
  runs a host's check and build", naming `_run_setup()` and `shots()` as the other host commands,
  in `landing.py`'s header's words (which already read that way, so nit 2026-12-08-16 needs no
  edit there).
- `docs/FEATURES.md`: the `checks.md` entry names `factory.py accept` at the factory landing:
  before the commit unless the build's `precheck` already passed the checks on the change as it
  stands (`_land_readiness()`), and again once the train moves the change, which opens its landing
  round (`land_verdict()`'s `accept`). D1 settled this qualified wording over the intent's
  unconditional one.
- `guide/process.md`: the Acceptance bullet says the same, in a guide's terms.
- `.sdlc/setup.json`: rewritten by `sdlc.py record` after the guide edit.
- `plugins/factory/skills/land/SKILL.md`: the fullest question reads as `land_question()` words
  it (`plugins/factory/scripts/landing.py`): "its slow gate run once at the tip", then "its
  failed, inconclusive or skipped skills' cases approved as shown", and "its undone notes
  carried, filed as bugs or dropped".
- `.sdlc/work/323-checks-rerun-docs/checks.md` (new): one acceptance check per outcome.

## Work order

1. Write `checks.md`, run each check, see each fail on the current text.
2. The docstring, then the feature map, then the guide and `sdlc.py record`, then the skill; rerun
   each check after its edit.
3. Run the tests that read these files: `tests/test_feature_map.py`, `tests/test_defaults.py`,
   `tests/test_land.py`, `tests/test_skills.py`, and `sdlc.py drift`.

## Tests

No behaviour changes, so nothing goes in the suite: each outcome is an acceptance check in
`checks.md` only a revert could fail. The existing docs tests (`test_feature_map.py`,
`test_defaults.py`, the drift check in the gate) prove the edits keep the docs' shape.

## Rollback

`git revert` undoes all of it. A host that recorded the guide's new checks block through
`/sdlc:setup` keeps its own copy; the guide is read in place, so nothing is copied out.
