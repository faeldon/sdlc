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

Fresh review: skipped, the factory's rounds stand in

## F1. [nit] [correctness] `scripts/run_records.py` (`skipped_reviews`): the tests use shapes the builder invented, because no real `- SKIP REVIEW:` replies exist yet.

`scripts/run_records.py` (`skipped_reviews`): the tests use shapes the builder invented, because no real `- SKIP REVIEW:` replies exist yet. After the first real light runs, add some from a change folder's `build/`

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] `plugins/factory/scripts/factory.py` (`panel_reading`): it calls `base_config(root)` a second time, after `skippable_reviewers(base, ...)` has already read the same config.

`plugins/factory/scripts/factory.py` (`panel_reading`): it calls `base_config(root)` a second time, after `skippable_reviewers(base, ...)` has already read the same config. It is cheap, but it could be passed in

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [important] [contract] plugins/factory/scripts/factory.py:3192 (`panel_reading()` / `_apply_panel()`): the builder can now leave a light build round with no reviewer at all.

plugins/factory/scripts/factory.py:3192 (`panel_reading()` / `_apply_panel()`): the builder can now leave a light build round with no reviewer at all. The floor and the skippable set come from the base branch's config, but `before` and `run["reviewers"]` come from `cfg`, which `verdicts` and `run_state.loop_state()` load from the change's own checkout (`load_config(root)`). A builder, or a prompt injection that steers it, needs to do two things. First, edit `.sdlc/factory.toml` in the change to set `[light] reviewers = ["behaviour"]`. Before this change that already dropped `code`, but it could never empty the panel, because `_depth_keys()` refuses an empty list. Second, write `- SKIP REVIEW: behaviour: prose only` in the first report. The base branch's config counts `behaviour` as skippable, so the skip stands and the run's reviewers become `[]`. With `docs`, `ui` and `ux` not joining, `_judge_rounds()` then marks the round complete, since `set([]) <= …` is always true. The build rounds pass to the approver with no reviewer, and only the landing's behaviour round ever reads the code. That breaks the spec's constraint that no reviewer a rule requires is ever left out on the builder's word. I confirmed it in-process: a stubbed base config at the defaults, the change's config set as above, and a vouched `SKIP: behaviour: prose only` record give `skipped=[behaviour]`, `refused=[]` and `run["reviewers"] == []`. Fix: let a skip stand only while the run's reviewers still hold every reviewer of the base branch's floor, `base_config(root)["light"]["reviewers"]`. Otherwise refuse every skip with a fixed why, for example `the run's light panel lacks the base branch's floor`. Or take `before` and the reviewers the skips come off from `light_reviewers(base_config(root), tier)` rather than from `cfg`. Add a test in `tests/test_factory_depth.py` with this case (the change's own `[light] reviewers = ["behaviour"]` plus a `behaviour` skip) that expects the reviewers not to be empty.

Evidence: reviews/round-1/security.md
Class: security review, round 1
Disposition: fixed
By: security

## F4. [pre-existing] [contract] `[light]` and the top-level `reviewers` are read from the change's own `.sdlc/factory.toml`.

plugins/factory/scripts/factory.py:1066: `[light]` and the top-level `reviewers` are read from the change's own `.sdlc/factory.toml`. `[models]`, `[mode]`, `[ui]` and others are read from the base branch, with a warning when the checkout differs. So a change can already narrow its own review panel at either depth (for example `reviewers = ["code"]`), against the rule that a change can't lighten its own review. It belongs in its own change: read `reviewers` and `[light]` from the base branch the way the other tables are.

Evidence: plugins/factory/scripts/factory.py:1066
Class: security review, round 1
Disposition: recorded
By: security

## F5. [nit] [contract] `RECORD_GLOBS` doesn't list `build/round-*.panel.md`, so `forged_records()` won't flag a tampered panel record at land.

plugins/factory/scripts/factory.py:5518: `RECORD_GLOBS` doesn't list `build/round-*.panel.md`, so `forged_records()` won't flag a tampered panel record at land. A tampered one already reads as none, so the run is never lightened by it

Evidence: plugins/factory/scripts/factory.py:5518
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F6. [nit] [contract] a skip reason goes onto the landing question's `Review:` line with no length limit, so a very long reason could push the rest of the block down

plugins/factory/scripts/landing.py:503: a skip reason goes onto the landing question's `Review:` line with no length limit, so a very long reason could push the rest of the block down

Evidence: plugins/factory/scripts/landing.py:503
Class: security review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F7. [nit] [context] the parenthesis opened at `window.by_way` now holds `by_approval` and `by_panel` and nests a second list.

docs/REFERENCE.md:2290: the parenthesis opened at `window.by_way` now holds `by_approval` and `by_panel` and nests a second list. It reads heavily but is correct.

Evidence: docs/REFERENCE.md:2290
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F8. [nit] [context] plugins/factory/README.md:~796: the added sentence about skips is one very long run-on, and the line that follows it is overlong.

plugins/factory/README.md:~796: the added sentence about skips is one very long run-on, and the line that follows it is overlong.

Evidence: reviews/round-2/docs.md
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
