# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-20-11] [idea] A ready change's wait before its landing starts gets a timed cause of its own

Ready-and-waiting is 29% of a factory change's lead time (n 117), and 92% of it is "rest": no train, dialog, gate, slot or check was timed. It is the largest share of lead time with no cause, larger than the gate's 6%. Time the stretch from `stage: test` to the first landing step as a cause of its own (ready, no landing started), so the next retrospective can say whether it is the person's choice or something the factory could shorten. Raised by the retrospective of 2026-12-20.
Theme: retro

## [2026-12-20-17] [idea] Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer

`/sdlc-factory:spec` hasn't run here for three retrospective windows, and none of the five host repos read shows a run of it: every Tier 2 change got its spec through `/sdlc-factory:build`'s spec-writer, and a spec written without a build is `/sdlc:spec`'s. Retire it, with a `.sdlc/deprecations.toml` entry pointing at `/sdlc-factory:build` and `/sdlc:spec`.

What a build can't do yet is change the spec it builds to beyond adding: the script's fixed edits add a requirement (`add a requirement:`, `amend`), move one to Verification (`move`) or write a Tier 1's spec (`upgrade`), but a person's answer that rewords or drops a numbered requirement, `follow R<k> over R<n>` included, lives in `decisions.md` alone, so the spec and the ledger can disagree, and a host once had to rewrite a spec by hand for it. Add a fourth fixed edit, run by the script only on the person's blocking answer starting `change R<n> to: <words>` (and `drop R<n>`), marked `(changed by D<n>)` or struck `(dropped by D<n>)`, as `amend_spec()` marks its line, so no agent edits an approved spec and the spec stays the record; the builder offers it where it now offers `follow R<k> over R<n>`. Autopilot never takes it, as it never moves or amends one.

Keep `/sdlc:spec`, for running each step by hand, and `sdlc.py lookup`, which `/sdlc:intent` and `/sdlc:spec` call for a host's issue fields: unmeasured, not unused. Raised by the retrospective of 2026-12-20.
Theme: factory

## [2026-12-20-30] [idea] The board's card shows a patch round in progress

A change in a patch round shows no progress on its board card: the round track knows build rounds (B<n>) and landing rounds (L<n>) only, so while the builder, gate and reviewers work on a patch, the card has no `→ now:` line, and the only sign is the next-step text ("the factory is patching it, in patch round 1"). Seen on 484's patch round 1, which built D6, was gated and reviewed by four reviewers, with nothing on its card saying so.

The card should say `→ now: patching · <step>` (`P<k>` beside the B and L rows), with the patch round's steps as the build round's are shown (build, gate, review, done or stopped), and a short line of what is being patched: the answers and kept lines the round builds, by id (D6), not their full text. Kept concise: one row and one line, as a build round's.

A change at `stage: shipped` that a train put back shows not even the next-step text, which only `stage: test` gets, so its patch round leaves no sign on its card at all (seen on 495's patch round 2). The P rows also show a change collecting patch rounds, a hint that a rebuild may suit it better.
Theme: factory
Raised 2026-12-20.

## [2026-12-20-29] [idea] Fold factory._unseen_paths() and landing._all_untracked_outside() into one reader. They are copies in two modules, so this needs a pinned-copy decision.

Left undone by 484-landing-reuses-a-green-build-gate, carried forward when it landed: `factory._unseen_paths()` (484) and `landing._all_untracked_outside()` both list untracked paths outside a change, each with its own exemptions. Folding them into one would keep their rules in step.
See .sdlc/work/484-landing-reuses-a-green-build-gate/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-43] [idea] A seed's preview names the docs-only round its question names

Left undone by 502-tests-that-can-fail, carried forward when it landed: `seed_preview()` calls `build_preview(start, check)` without `sensitive`, so a seed's preview never names the docs-only round its question names (210's question and preview agree). A test calling `cmd_seed_start` with `[review] sensitive` on the base would show it.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-46] [idea] Test that the docs reviewer's session prompt gets docs_prompt's text

Left undone by 502-tests-that-can-fail, carried forward when it landed: `tests/test_factory_docs.py::test_the_prompt_names_the_docs_and_their_stale_lines` calls `docs_prompt()` alone: no test shows the docs reviewer's prompt gets that text (`factory.py`'s `cmd_agent`, `if role == "docs" …: prompt += docs_prompt(...)`).
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-50] [idea] Rewrite the board's page-text tests that pass when the behaviour breaks

Left undone by 502-tests-that-can-fail, carried forward when it landed: The ~38 board page-text tests the audit named as a softer pattern, left out by the intent.
See .sdlc/work/502-tests-that-can-fail/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-20-41] [idea] Merge the `KEPT_APART` record-reader pairs, one change per pair

Left undone by 495-one-record-reader, carried forward when it landed: The nine `KEPT_APART` pairs are candidates to merge, each a change of its own, since merging one changes a reader's fields (spec Boundaries: asks first).
See .sdlc/work/495-one-record-reader/notes.md in its commit.
Raised 2026-12-20.

## [2026-12-21-5] [idea] A host's deploy that hands the rest to the person reads as waiting on them, not as stopped with an error

When a host's `[commands] land_deploy` runs the session's own steps and hands the rest to the
person, the host's script exits with a code it reserves for that handover, and may print a JSON
line with the person's command (`"command": "! <runner> deploy -- <NNN>"`). Close's
`_step_deploy()` reads any nonzero exit as stopped, so the board's deploy card shows `deploy ·
stopped` with the task runner's own error line, which reads as a failure: a person took it for a
bug. A host lists its handover exit codes beside `land_deploy` in core config, `[commands]
land_deploy_handover = [77]` (core, since close runs `land_deploy`); a deploy exiting with one shows
as `deploy · waiting on you`, with the person's command when its script printed one, any other
nonzero exit stays stopped, and `sdlc.py deployed <NNN>` clears either. Never reuse `[park] exit`:
a park is a busy resource retried before a deadline, and a handover is the person's next step that
nothing retries, so one shared code would make each look like the other.
Theme: deploy
Origin: host
Raised 2026-12-21.

## [2026-12-21-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding main locally. A team that reviews through pull requests
would want ship to push the branch and open a PR (its body carrying Closes #N), close to wait for
the merge on GitHub and then fast-forward from the remote, and the PR's review to stand alongside
ship's. An opt-in way of landing, not a default.
Theme: landing
Priority: low
Raised 2026-12-21; first filed as 2026-10-24-6.

## [2026-12-22-1] [idea] Make `.sdlc/reports/` and its `.gitignore` before autopilot's ranking file is written

Left undone by 513-autopilot-takes-scoped-seeds, carried forward when it landed: The ranking file is ignored only through the `.gitignore` that `factory._reports()` writes in `.sdlc/reports/`. Any factory step makes it, but `--preview` is pinned to write nothing, so a host where no factory step has run yet would see `.sdlc/reports/autopilot-ranking.md` untracked until `--begin` removes it. A later change could have `factory.py config` (Step 0) or the skill make the folder with its `.gitignore` first.
See .sdlc/work/513-autopilot-takes-scoped-seeds/notes.md in its commit.
Raised 2026-12-22.

## [2026-12-22-2] [nit] the `shown` ranking block is uncapped and sits before `Bounds:`, so a long ranking can push the bounds and guards past the dialog's 40-line cut

Raised by the security review of 513-autopilot-takes-scoped-seeds, round 1: plugins/factory/scripts/autopilot.py:2161: the `shown` ranking block is uncapped and sits before `Bounds:`, so a long ranking can push the bounds and guards past the dialog's 40-line cut

Theme: robustness
Paths: plugins/factory/scripts/autopilot.py
Cost: S
Value: med
Raised by: 513-autopilot-takes-scoped-seeds (contract)
