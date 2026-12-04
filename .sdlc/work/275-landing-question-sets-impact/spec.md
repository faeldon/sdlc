---
id: 275
slug: landing-question-sets-impact
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 275 — The landing's question lets the person change the impact · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. The dialog shows each change's impact.** `land_shown()` gives each change an impact line
   right under its title: `  Impact: <part> (its approver's)`, or `  Impact: none proposed` when
   `decision.md` has no `- IMPACT:`. Without it the yes approves an impact the preview never showed,
   and the person has nothing to change. `test_land_shown_names_each_changes_impact` fails if either
   line is missing or out of place.
2. **R2. The question offers the change.** `land_question()` opens with `each shipped with its
   approver's impact as shown, or the one you give`. It ends `(yes / yes, with a change / leave one
   out / no)`. Four answers stay, and `yes, with a change` takes the place of `yes, with a fix`.
   The existing question tests in `tests/test_land.py` and `tests/test_train.py` (the full-form,
   ungated and person's-steps ones) are updated to the new words. They fail if the old wording comes
   back.
3. **R3. `train --begin` takes the person's impact by value.** `--impact <NNN>=<part>` can be given
   more than once. `<part>` is one of `major`, `minor`, `patch`, `none`, checked against a tuple
   `IMPACTS` in `factory.py`, and a test pins that tuple to `sdlc.py`'s `IMPACTS`. The impact is
   stored on that change's entry in the train's state as `impact`.

   `--begin` refuses, writing no state, in these cases:
   - `--by` is not `person`;
   - the change named isn't in the batch (matched by `names_change()`);
   - the value isn't one of the four;
   - one change is named with two different values.

   An impact equal to the approver's is no change, and nothing is stored for it. Tests:
   - `test_train_begin_stores_the_persons_impact`
   - `test_train_begin_refuses_an_impact_not_by_person`
   - `test_train_begin_refuses_an_impact_outside_the_batch_or_the_values`
   - `test_factory_impacts_match_sdlcs`
4. **R4. The change lands with the person's impact.** `land <NNN> --by person` reads its change's
   train entry (`train_names()`, as `_train_fix()` does). When that entry holds an `impact`, it sets
   that value on `intent.md`'s `impact:` line through `_set_impact()`. Otherwise it sets the
   approver's, as today. `RUN_STEPS` is unchanged. Tests:
   - `test_a_batch_landed_with_a_changed_impact_stamps_it`: the commit's `intent.md` reads the
     person's part.
   - `test_a_batch_landed_without_a_change_keeps_the_approvers`: it reads `decision.md`'s.
5. **R5. The commit says whose impact it is.** When the person's impact was set, the change's
   commit ends `Sdlc-Landed: by=person impact=<person's> proposed=<approver's, or unset>`, and any
   `unreviewed=` comes after these fields. Without it, the trailer is the same bytes as today.
   `parse_trailers()` reads it back as `landed: {"by": "person", "impact": …, "proposed": …}`, and
   `metrics.py`'s docstring documents both fields beside `unreviewed=`. Tests:
   - `test_a_changed_impact_is_recorded_on_sdlc_landed` (`tests/test_land.py`)
   - `test_sdlc_landed_reads_back_impact_and_proposed` (`tests/test_metrics.py`)
6. **R6. The person can supply an impact the approver didn't.** When `decision.md` has no
   `- IMPACT:` and the train entry holds a person's impact, `_land_readiness()` no longer refuses
   with `no impact to set`, and the change lands with the person's impact. The `decision.md proposes
   no - IMPACT:` signal is still raised, so the batch is never clear.
   `test_a_persons_impact_lands_a_change_with_none_proposed` fails if the refusal stands or the
   signal goes.
7. **R7. `impact: major` stays a signal.** `land_signals()` reads only the approver's `decision.md`,
   never the train's stored impact. A change whose approver proposed `major` keeps the
   `impact: major` signal and `clear: false`, and `land --by auto` refuses it, whatever the person
   gave. With R3's refusal of `--impact` for `auto` and `autopilot`, no self-approving landing ever
   carries a changed impact. `test_a_changed_impact_never_clears_a_batch` fails if any of these
   changes.
8. **R8. The skill passes the impact by value and never as words.** The land skill:
   - describes `yes, with a change` in Step 2 as a fix to one change, another impact for one or more
     changes, or both;
   - takes each impact from what the person typed as one of the four values, or asks for it as plain
     text when that's unclear or isn't one of them;
   - passes each impact to `--begin` as `--impact <NNN>=<part>`, never their words;
   - keeps a fix's handling as it is (`decisions.md`'s `(person, fix)` line, `--fix <NNN>=R<n>`).

   The fullest form of its quoted question ends with the answers `land_question()` prints. Step 3's
   `commit` bullet says it sets the person's impact where one was given, else the approver's. The
   frontmatter description says the same. `test_the_land_skill_passes_a_changed_impact_by_value`
   (`tests/test_land.py`) fails if `SKILL.md` lacks `--impact <NNN>=`, names fewer than the four
   values, or quotes other answers than the script's. The generic WAIT tests in
   `tests/test_skills.py` still pass: one WAIT, 2–4 answers, preview named.
9. **R9. Nothing still names the old answer.** `plugins/factory/README.md` (its lines on what a
   batch ships with and on `yes, with a fix`) and the land skill say `yes, with a change`, and say a
   change ships with its approver's impact or the person's.
   `test_no_doc_names_yes_with_a_fix` (`tests/test_land.py`) fails if `yes, with a fix` is left in
   `plugins/factory/` or `README.md`. The repo's change folders are left out, since history keeps
   the old words.

## Design

**What the person sees.** `land-check` already returns each change's `impact`, and Step 1 of the
skill shows it as text. R1 adds it to `shown`, the dialog's preview, so what the yes approves
includes it. `land_question()` changes only its first clause and its answers (R2).

**How the answer travels.** Only a person answering `yes, with a change` gives one. The skill reads
which changes and which part from the typed Other text. Anything unclear (a change not in the batch,
a word that isn't one of the four) is asked again as plain text. That follow-up is not a second
approval, just as with a fix today. Step 3 adds `--impact <NNN>=<part>` for each to the `train
--begin` it already runs. The existing `Bash(… factory.py train *)` rule covers the flag. The value
goes on the command line because it is one of four fixed words that the script checks before writing
anything. The person's words for it never do.

**Where it is held.** `_train_begin()` checks each `--impact` (R3) and stores it on the change's
train entry, `state["changes"][name]["impact"]`, in the git common dir like the rest of the state.
`--fix` is checked and stored the same way. `cli_train` gets `arg("--impact", action="append",
metavar="NNN=<part>")`, passed through `cmd_train()`.

**How it lands.**
- `cmd_land()` and `_land_readiness()` read the entry through `train_names(root, folder)`. The value
  used is the stored impact, else `read_impact(folder)`.
- `_land_readiness()` uses that value for its `no impact to set` refusal (R6). The train's own
  reading calls `_land_readiness()` before it names `commit`, so it agrees.
- `cmd_land()` passes that value to `_set_impact()`, which already edits by line and never through
  YAML.
- `_land_commit()` and `land_message()` take the person's impact and the approver's, and put
  `impact=` and `proposed=` on the `Sdlc-Landed` line only when a person's impact was stored (R5).

**What stays the same.**
- `land_signals()` and `land-check`'s `clear` read only `decision.md` (R7).
- The rerun path (`_commit_failed()`) doesn't set the impact again: the first run set it before ship
  stamped the change, so the commit it finishes already has it.

**Edge cases.**
- A change ejected from the train goes back to its pre-train commit, which is its landing commit. It
  keeps the person's impact and trailer, and a later landing finds that commit made and lets it
  stand.
- `train --stop` likewise.
- Autopilot never passes `--impact`, and `--begin` refuses it with `--by autopilot`.

**Reused, not re-derived:** `read_impact()`, `_set_impact()`, `train_names()`, `factory.names_change()`,
`--fix`'s checking pattern in `_train_begin()`, and `parse_trailers()`, which already reads
`key=value` fields into the `landed` dict.

## Contracts touched

- **Words never go on a command line** (intent constraint; the fix's `decisions.md` indirection).
  Only `<NNN>=<part>` crosses, and `--begin` checks both against fixed sets before writing. A typed
  word that isn't one of the four never reaches the shell; the skill asks again.
- **Writing skills' WAIT shape** (`tests/test_skills.py`): still exactly one WAIT, asked in
  `AskUserQuestion` with four answers, the yes options' preview still `land-check`'s `shown`, now
  with the impact in it. `test_every_gate_offers_two_to_four_answers` is why there's no fifth answer.
- **Writes before a WAIT:** none added. `--begin` runs after the yes, as today.
- **Metrics trailer contract** (`scripts/metrics.py`: extend, never redefine): `impact=` and
  `proposed=` are new `key=value` fields on `Sdlc-Landed`. `by=` keeps its three values, so no
  reader that branches on it changes. A commit without the fields means the approver's impact stood,
  as on every landing before this change.
- **Autopilot's calls are its own** (AGENTS.md, the factory): autopilot never sets an impact. The
  only value it lands with is the approver's, as today.
- **The loop runs `RUN_STEPS` and no other command:** unchanged. `land` reads the train's state
  instead of taking a new argument.
- **`factory.py` never imports `sdlc.py`:** `IMPACTS` is copied into `factory.py` and pinned by a
  test, as `IMPACT_RE`'s values already mirror `sdlc.py`'s.
- **Frontmatter edited in place:** `_set_impact()` is reused, and nothing goes through
  `frontmatter.dumps()`.
- **`[review] sensitive`:** `plugins/factory/scripts/landing.py` is sensitive, so this change gets
  the deep review.
- **Windows:** no new subprocess or file write beyond the train state's existing writer.

No invariant needs to change.

## Alternatives rejected

- **A fifth answer, `yes, with impact`.** `AskUserQuestion` takes at most four options, and
  `test_every_gate_offers_two_to_four_answers` enforces that.
- **Folding the impact into `yes, with a fix` under its old label.** A fix sends the change back to
  its builder, opens a landing round, and leaves `LANDING_FIXED` as a signal for the rest of the
  change's life, so it can never land by itself later. Changing the impact is not new behaviour and
  shouldn't do any of that. Keeping the label would also tell the person their impact is a "fix".
- **A non-yes `change an impact` answer that re-asks, as ship's `edit the message` does.** That
  takes the place of `leave one out` or `no`, and needs `land-check` to read a pending impact from
  somewhere before any yes. The person types the impact themselves, so their yes already approves
  what they wrote, as it does a fix's words today.
- **A ticked `(person, impact)` line in `decisions.md`, passed by id like a fix.** That indirection
  exists because a fix is prose. An impact is a fixed word, so it can be checked and passed directly.
  Its record is `intent.md` plus the trailer, both in the commit.
- **Rewriting `decision.md`'s `- IMPACT:` line.** That is the approver's record. Overwriting it
  would erase exactly what the retrospective needs to compare against.
- **A `--impact` flag on `land`, filled in by `RUN_STEPS`.** The step templates are fixed tuples,
  and an optional argument would need a placeholder value. Reading the train entry is how `land-fix`
  already finds its fix.

## Verification

- `uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_metrics.py tests/test_skills.py`
  should be all green, with the R1–R9 tests among them.
- `./check.sh` should exit 0: ruff, format check, the full pytest run and
  `claude plugin validate --strict` all clean.
- `rg -n "yes, with a fix" plugins/ README.md` should print nothing.
- **The person's check (unattended runs can't do it):** in a host or scratch repo with two ready
  factory changes, one whose approver proposed `major`:
  1. Run `/sdlc-factory:land`.
  2. Check the dialog's preview shows `Impact: major (its approver's)`.
  3. Answer `yes, with a change` with `<NNN> as minor`.
  4. After the train lands, check that the change's commit (`git log --format=%B -1 <its commit>`)
     ends `Sdlc-Landed: by=person impact=minor proposed=major`, and that its `intent.md` reads
     `impact: minor`.
  5. Check the other change's commit has no `impact=` and carries its approver's impact.

