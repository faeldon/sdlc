---
id: 651
slug: reviews-run-where-they-catch
kind: spec
created: 2026-12-28
updated: 2026-12-28
---

# 651 — Reviews run where they can catch something · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Four trims, each behind a condition the script reads from records it already keeps or, for the UI
reviewers, one new screenshot set. Every trim errs towards running the review. A record the
script can't read, a missing record or any doubt keeps the review.

**The landing's behaviour review**

R1. A landing round that resolved no conflict wants no reviewer when all of these hold: the run
  reviewed at the full depth; the newest round of the run, counted from its restart or upgrade,
  holds a behaviour reply whose verdict reads `PASS` and that `runs/unrun` doesn't list; no patch
  round of the change is done, whether a person's or a train's; and the base branch names a check,
  the gate the landing reads (`_land_gate_state()`) is a current `PASS`, and no gate attempt on the
  change at landing read red, bisects left out. That covers every landing round's
  `build/land-<n>.gate.md` and every train gate entry for the change. `land-verdicts` then goes
  from `gate` and `accept` to `pass` with `missing: []`. `test_a_clean_full_depth_landing_runs_no_behaviour_review`
  (`tests/test_land.py`) fails today, where `wanted` is always `["behaviour"]`.

R2. If any one condition of R1 fails, the behaviour review still runs, and after a resolved conflict
  every reviewer of the panel runs before skips (`unskipped()`), as today. In
  `test_the_landing_behaviour_review_still_runs_when` (`tests/test_land.py`), each case breaks one
  condition: `resolved`, `light`, `changes` (the last round's behaviour asked for changes), `no-reply`,
  `unrun`, `patched-by-person`, `patched-by-train`, `no-gate`, `red-earlier-round`, `red-train-entry`.
  Removing any guard fails its case.

R3. `land-verdicts` names each reviewer it leaves out and why, as `left_out: [{"role", "why"}]`.
  The why names the round whose full-depth behaviour review passed, for example "a full-depth
  behaviour review passed round 3, the rebase was clean and the gate green on its first run". The
  landing's step record carries it, and the board's landing card names it beside its review step,
  as it names a builder's skip. Checked by a test in `tests/test_land.py` on the output and one in
  `tests/test_board.py` on the card's label and title.

R4. The landing question's block for a change that already meets R1's depth, round and patch
  conditions at `land-check` adds a line `Review: behaviour at landing only after a resolved conflict
  or a red gate (a full-depth behaviour review passed round <N>)`. A change that doesn't meet them
  gets no new line. The line is shown, never a risk signal: the change's `signals`, and whether the
  batch may land `by=auto`, are the same with it or without it. Checked by a test on `land_blocks()`
  and `land-check`'s `signals` (`tests/test_land.py`).

**A patch round's review**

R5. In a round the person opened, `patch_review_due()` still decides whether the round is reviewed,
  from `[review] sensitive` and `[patch] review_lines`, as today. A due round is reviewed by the
  reviewer roles that raised what it builds and no others. Those roles are the role of each `KEPT:`
  line, and the raising role of each `ANSWER:` line, read from its ledger line's `source`
  `<role> round <N>` where the role is one of `REVIEWERS` (a look included). A due round whose ask
  names no line a reviewer raised (only a builder's, an approver's, a carried fix or the person's
  words) is reviewed by the run's full panel, as today. Checked by
  `test_a_patch_round_is_reviewed_by_the_roles_it_answers` (`tests/test_patch_round.py`): a due round
  building a `code` kept line and a `ui` look wants `code` and `ui` alone, a due round of the
  person's words alone wants the full panel, and a round under the limit touching no sensitive path
  wants none.

R6. A round a landing train opened is reviewed by the roles of the kept lines it builds, plus the
  docs reviewer where its own rule joins (`docs_review()`). It never gets the full panel because it
  is due. It no longer adds `code` for a code path, `test` for a test path, or `test` for a red.
  Checked by `test_a_train_round_is_reviewed_by_its_kept_roles`
  (`tests/test_patch_round.py`) on `train_round_reviewers()`.

R7. No reviewer runs on a round whose diff outside the change folders is empty (either kind), nor on
  a train round opened for a red gate (`CAUSE: gate`) that builds no kept line. `patch-verdicts` goes
  from a green gate to `done` with `review: {"due", "why", "roles": []}`, its why naming which case
  held. The same holds where `[patch] review_lines` is 0, since there is no code to read. Checked by
  `test_an_empty_or_gate_fault_patch_round_is_not_reviewed` (`tests/test_patch_round.py`), one case
  for each kind.

R8. The patch round's question and preview (`patch_question()`, `patch_preview()`) and the landing
  question's train clauses (`PATCHED_SAID`, `PATCHED_KEPT_SAID`) say who reviews: the roles that
  raised what the round builds, the full panel when none did, and none for a round that changes no
  code or only answers a red. Checked by tests on the three texts (`tests/test_patch_round.py`,
  `tests/test_land.py`), which fail on today's "reviewed at full depth" and "reviewed by what it
  changes".

**The light depth's test review**

R9. With `[light] reviewers` unset, `light_reviewers()` gives `code`, plus `behaviour` when the full
  depth runs it, at either tier. `test` is no longer added at Tier 2, so `skippable_reviewers()`
  offers `behaviour` alone. `start`'s question and preview, which read both, name no test reviewer
  at the light depth. Checked by `test_the_light_depth_runs_no_test_review`
  (`tests/test_factory_depth.py`), at Tier 1 and Tier 2, on both functions and on `build_question()`.

R10. A host that set `[light] reviewers` keeps its list whole, `test` included when it lists it.
  Checked by a case in `tests/test_factory_depth.py` that sets `["code", "test"]` and gets both at
  Tier 2.

R11. A test reply in a light run's round never counts as beyond `[light]` in `depth()`. A Tier 2
  light run already under way when this lands, whose earlier rounds hold test replies, stays light.
  Checked by `test_a_light_runs_old_test_replies_never_deepen_it` (`tests/test_factory_depth.py`),
  which fails if `beyond` reads the test reply.

**The UI reviewers**

R12. Where the base branch's `[ui]` is complete and the change's intent or spec names a path under
  `[ui] paths` (named as `touches_sensitive()` reads named paths), the change's first build session
  first takes a base screenshot set. That is every page at every width, from the worktree as it
  stands, held as a UI reviewer's screenshots are. It is taken only while no path outside the change
  folders differs from the merge base, and only once. It lives under
  `.sdlc/reports/shots/<change>/base/`, in a layout whose PNGs no `<label>/<role>/shots.json` glob
  matches. If the shots fail, the failure goes in the base set's record and never refuses or delays
  the builder past the shots. Checked by `test_a_ui_change_shoots_its_base_once`
  (`tests/test_factory_ui.py`) with a fake shoot command: shot once, not shot when the diff is
  non-empty, not shot with no `[ui] paths` path named, and a failing shoot still starts the builder.

R13. When `agent --task review` runs for `ui` or `ux` in a build round, after it takes the round's
  shots as today, it compares them with a complete base set. If every page at every width is the
  same byte for byte, it starts no `claude` session. Instead it writes a vouched record naming the
  role, the round and why ("its screenshots match the base's on every page and width") and emits
  `left_out`. Any differing byte, a missing or failed base set, or a landing round runs the session
  as today. Checked by `test_a_ui_review_whose_shots_match_the_base_is_left_out`
  (`tests/test_factory_ui.py`), with a fake `claude` that fails the test if it starts, and its cases
  for one changed byte, no base set and a landing round.

R14. A build round doesn't expect a role R13 left out: `verdicts`' `missing` omits it, the round
  reads complete without it, and `verdicts` names it in `panel.left_out` with its why.
  `runs/step.md` carries it, the board's review step names it as it names a builder's skip, and the
  landing question's `Review:` line names it beside the builder's skips. A left-out record the
  records ledger doesn't vouch for reads as none, so the role is expected. Checked by tests in
  `tests/test_factory_ui.py` (verdicts, and a forged record), `tests/test_board.py` (the label) and
  `tests/test_land.py` (the block).

R15. Ship's UI review never reads the base set as a change's screenshots: `_current_shots()`
  (`scripts/sdlc.py`) gives a `round-<N>` set, or none, beside a newer base set. Checked by a test in
  `tests/test_preflight.py`.

R16. The build question's UI clause says the condition: the ui and ux reviewers, "each left out of
  a round whose screenshots match the base's". Checked by a test on `run_clauses()`
  (`tests/test_factory_ui.py`).

**The docs**

R17. The factory README says the new panels in four places. *Depth follows risk* names no test
  reviewer at the light depth. The patch round paragraph names who reviews a round. The landing text
  says the behaviour review runs after every rebase only where R1 doesn't hold. The `[ui]` section
  names R13's rule. The `[light]` comment in the config sample and `tuning.py`'s `[light] reviewers`
  words no longer say a Tier 2 adds the test reviewer. Checked by the `checks.md` section *The docs
  name the trimmed panels*. It greps that "a Tier 2's add the test reviewer too", "and \"test\" for a
  Tier 2" and "the run's full-depth reviewers read its diff" are gone from `plugins/factory/README.md`
  and `plugins/factory/scripts/tuning.py`, and that the README holds "screenshots match the base's".

## Design

**Assumptions, checked in the code.** 648's fix of the misread skip is in this branch's base
(`run_records._says_none()`, marked 648), so the dependency the intent names is met. Light-depth
skips (569) exist only at the light depth, and the landing trim only at the full depth, so the two
never meet. The shoot step today has only the change's build: `shots()` takes one set per round and
role, of the worktree as it stands, and nothing shoots the base. The intent's recommended image diff
therefore needs a base set this change must take (R12). `.sdlc/factory.toml` in this repo sets no
`[light]` or `[patch]`, and sets a complete `[ui]` over the board. Every trim applies here.

**The landing.** `land_verdict()` computes `wanted` in one helper beside `unskipped()`, in
`landing.py`. A resolved conflict gives `unskipped(run)`, as today. Otherwise the helper reads R1's
conditions:

- the depth is `run["depth"]`;
- the newest round is the last of `_rounds_at_depth()`'s rounds at or after the run's first;
- done patch rounds come from `done_patches()`;
- the gate comes from `_land_gate_state()`;
- "no red before" comes from every `build/land-*.gate.md`'s non-bisect attempts and, in a train,
  the train state's gate entries for the change.

It returns `[]` and a why, or `["behaviour"]`. Before the gate has run, the gate isn't a current
`PASS`, so behaviour is wanted. The step order (`gate`, then `accept`, then `review`) means it is
never asked before the next reading, which sees the green gate and wants none. An empty `wanted`
reaches the existing `pass` branch: no reviews, nothing missing, nothing to arbitrate.
`kept_at_landing()` and `_close_guards()` already pass over a landing round with no reply. The
why goes in `out["left_out"]` and in `runs/land-step.md`, as a line `run_records.read_land_step()`
reads (its copy in `factory.py` is pinned to it). The board's landing track reads that line.
`land-check` knows the depth, the round and the patches before any rebase, so `land_parts()` adds the
R4 line from the same helper, with the gate left as the condition still to meet.

**Patch rounds.** One pure function in `patch_round.py`, `raised_roles(ask, ledger)`, gives the
reviewer roles of the `KEPT:` lines and of the `ANSWER:` lines' ledger sources. It reads sources
with the `<role> round <N>` shape that `sources` in `factory.py` writes, and only for roles in
`REVIEWERS`. `patch_verdicts()` keeps `patch_review_due()` for whether a round is reviewed. When it
is due, the roles are `raised_roles()`, or `cfg["reviewers"]` when that is empty. `_train_verdicts()`
passes `raised_roles()` to `train_round_reviewers()`, which keeps the docs join and drops the by-path,
red and due additions. Both kinds first check R7: `_patch_diff()`'s paths are empty, or the ask's
`cause` is `gate` with no kept line. Then `roles` is `[]` and `review.why` says which. `patch_reviews()`
and `patch_kept()` are unchanged: a stopped round's replies are read for whatever roles wrote them.

**The light depth.** `light_reviewers()` drops `{"test"} if tier == 2`. `depth()`'s `beyond` leaves
`test` out of the comparison (R11), as its docstring already promises for a Tier 2's own test
reviewer. `tier` stays a parameter because R11 and callers read it. A run approved before this lands
but not yet started hashes `light` in its digest (`RUN_KEYS`), so `start` asks for it again, as for
any change to the base branch's config. A run under way reads the new panel at its next `verdicts`
and expects fewer replies, never more.

**The UI reviewers.** In `agent --task build`, for the first round of the change's first run, before
the builder's session and under the same `shots` hold a UI review takes, `shots()` is called with the
label `base` into a folder outside the `<label>/<role>/` shape. The guard uses
`holding.named_paths()` over `[ui] paths`, `_changed_paths()` empty outside the change folders, and
no base record already there. In `agent --task review` for `ui` or `ux` at a build round, after
`shots()` returns, the script compares each PNG's bytes with the base set's file of the same name.
When every one matches and the base record has `problem: null`, it writes
`build/round-<N>.left-out.md`, vouched before it is written, with one `LEFT-OUT: <role>: <why>` line
per role. It lives beside the panel record, never under `reviews/round-<N>/`, whose every `.md` is
read as a reply. The step then returns with no session, no `closes:` record and no session row.
`_judge_rounds()` reads the vouched record and takes its roles out of that round's expected reviewers.
`loop_state()` adds `panel.left_out`, and `step_text()` writes it as `LEFT-OUT:` lines beside
`SKIPPED:`. The board and `land_parts()` read them as they read `skipped`. Each round is compared
afresh, so a later round whose page changed runs its reviewers. `ui_review()`'s rule that a run that
looked keeps looking is unchanged. Byte equality is the only comparison: a page with a clock or a
random id differs every time, and its reviewers run, as today.

**Edge cases the requirements name.** A train's tip gate red, then bisected, then patched gives a
done train round, so behaviour runs (R2 `patched-by-train`). A landing with no gate configured
always runs behaviour. A person's patch round of their own words alone, past the line limit, gets
the full panel (R5). A light Tier 2 run's in-flight test replies never deepen it (R11). A UI change
whose intent names no `[ui] paths` path gets no base set, and its reviewers run as today.

## Contracts touched

- **The landing approves itself only when no change carries a risk signal** (AGENTS.md, *The
  factory*). A left-out review is shown, never a signal, as a builder's skip is (R4, R14), and a
  resolved conflict still runs every reviewer and is still `LANDING_RESOLVED`. The rule for
  `by=auto` reads the same signals. A landing with no review is now possible where it never was. This
  is a change to what the landing's yes approves, made in the question the yes reads (R4, R8). It
  isn't a policy edit.
- **A host's `[light] reviewers`, once set, is the host's.** R10 keeps a set list whole. The unset
  default changes for every host: a Tier 2's light rounds lose the test reviewer. That is a default's
  meaning changing, which the process doc puts at Tier 2. This change is Tier 2.
- **`[patch] review_lines` keeps its meaning**, which rounds are reviewed (R5). What changes is who
  reviews a due round. Whether a host that set the key expected the full panel is a question for the
  person, below.
- **Agents that judge have no Write; no agent but the builder runs `checks.md`.** No agent changes.
  Every new record (the left-out record, the base set) is the script's, vouched where a verdict reads
  it, so a builder can't write one to skip a review.
- **Vouched records** (`vouched()`). A left-out record the ledger doesn't vouch for reads as none
  (R14).
- **`factory.py` never imports `sdlc.py`.** `_current_shots()` is `sdlc`'s copy of the shots layout.
  R15 pins that the base set stays outside it, and the factory README's *What sdlc reads and writes
  of the factory's* names the base folder.
- **The scripts run on Windows.** Shots are compared with `read_bytes()`, and every new text record
  is written with `newline="\n"`.
- **569's reason for letting the builder skip light reviewers** was that the landing still runs
  behaviour on every change. That stays true wherever a skip can happen, since R1 trims only at the
  full depth.
- **Design rule: no new prescription.** Every trim is the script's reading of its own records. No
  agent prompt, skill step or config key is added.

## Alternatives rejected

- **Dropping the landing behaviour review outright.** Its one catch in 81 runs came on a light
  change after a clean rebase and a green tip, which R1 keeps (the intent).
- **Asking scope questions at the build's WAIT instead.** Only 2–3 of 16 ESCALATEs and 2 of 25 patch
  rounds were knowable up front (the intent).
- **Merging ui and ux into one reviewer.** The design notes list it, and the intent leaves it open,
  recommending they stay two under one condition. Merging is a rewrite of two agent prompts, with its
  own risk and no saving the condition doesn't already give. R13 leaves both out together when the
  shots match.
- **Dropping the light depth's behaviour review together with the landing trim** (the notes). With
  R1, a light change's round behaviour review is its only one before landing at the full depth's
  standard. The intent recommends keeping it.
- **Shooting the base at review time from a fresh checkout of the base branch** (`_base_tree()`). A
  fresh tree has none of the host's installed dependencies (`worktree_setup` ran only in the change's
  worktree), and it would cost a server start every round. R12 shoots once, in the change's own
  worktree, while it still is the base.
- **A perceptual image diff with a tolerance.** It adds a dependency and a threshold to tune, and a
  false "same" would lose a review. Byte equality can only err towards running.
- **The subtraction under the UI trim: shooting the page the change touched.** In 14–21 of the 38
  runs the shots missed the changed state because `[ui] pages` is a fixed list. Fixing what is shot
  would make those reviews worth their cost rather than leaving them out. It is a different change,
  with a new host-facing rule, outside this intent.
- **Removing the patch round's review entirely** (0 kept in 41). A kept line's own role re-reading
  the patch that answers it is the one check that the answer reads as asked. Narrowing keeps it at a
  fraction of the cost.
- **Keeping a train round's by-path reviewers** (`code` for any code path, `test` for a test path).
  The intent asks for the roles that raised what a round builds, and none on a red's round. The gate
  still gates every round.
- **A host key to turn the trims back on.** Nobody asked for one, and the records show nothing it
  would catch. A host that wants test at the light depth sets `[light] reviewers`.

## Verification

```bash
./check.sh
uv run --group dev pytest -q -n auto --dist worksteal tests/test_land.py tests/test_patch_round.py tests/test_factory_depth.py tests/test_factory_ui.py tests/test_board.py tests/test_preflight.py
```

Healthy: every check and test passes. The new tests named in R1–R16 are among those collected, and
`sdlc.py accept` on the change runs *The docs name the trimmed panels* to `PASS`.

The person's, after landing, from the next factory runs on this repo:

- The next full-depth change that lands with a clean rebase and a first green gate shows
  `left_out: behaviour` in `land-verdicts` and on its board card, with no `reviews/land-1/behaviour.md`
  and a shorter landing time.
- The next Tier 2 light run's build question names no test reviewer.
- The next board change: whether its base set's shots match a round's byte for byte. The board's
  fixture may render times that differ between shots, in which case the ui and ux reviewers run as
  today. That is the safe direction, but it would mean this repo gets none of the UI saving.

