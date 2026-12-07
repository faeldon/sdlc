---
id: 307
slug: retro-figure-gaps
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 307 — The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Fixed bugs under a milestone (2026-11-22-41):

1. **R1.** `_milestone_verdicts()` reads a seed in a milestone's `Groups:` line as `shipped`, with the change's name and close date, when a closed change's `Close` commit has an `Sdlc-Fixes:` trailer naming that seed's id. The same holds when the change's intent names it on `fixes:`. `test_a_bug_a_change_fixed_reads_shipped_under_its_milestone` (`tests/test_retro.py`) closes a change whose intent has `fixes: [<id>]` and whose `Close` commit has the trailer. It fails if the row reads `vanished`.
2. **R2.** A fix is matched id to id only (`same_ref()`). A `Groups:` reference written as a quoted title is never matched by a fix's id. `test_a_titled_group_ref_is_not_matched_by_a_fix_id` fails if it reads `shipped`.
3. **R3.** The retrospective's follow-through (`_milestone_follow()`) counts a milestone whose only grouped seed a change fixed as `done`, not `dropped`. `test_a_milestone_whose_bug_was_fixed_follows_through_as_done` fails otherwise.
4. **R4.** Seeds matched by `idea:`, seeds still in the register, retired seeds and vanished seeds keep today's verdicts. The existing `test_each_grouped_seed_and_change_says_what_it_became` and `test_a_seed_named_by_id_reads_shipped_open_or_vanished` pass unchanged.

Drift for a spec written by hand (2026-12-04-4):

5. **R5.** A new command, `sdlc.py mark-spec <NNN>`, does three things, run from the change's own checkout:
   - it writes `spec.md`'s content into the git object store (`git hash-object -w`);
   - it writes the blob id that command prints as `spec_hash: <id>` in `intent.md`'s frontmatter, editing the line in place by `stamp_shipped`'s rule and replacing an earlier `spec_hash:` line;
   - it prints `{change, spec_hash, refusals}` as JSON.

   Every other byte of `intent.md` is kept. `test_mark_spec_records_the_blob_of_spec_md` (`tests/test_sdlc.py`) fails if the id differs from `git hash-object spec.md`, if `git cat-file blob <id>` doesn't give the file back, or if any other frontmatter line changes (`id: 001` included).
6. **R6.** `mark-spec` refuses and writes nothing in these cases:
   - on the base branch (`trunk_refusal()`);
   - for an id this checkout's branch doesn't name;
   - for a change that isn't Tier 2;
   - at `stage: shipped` or `dropped`;
   - when `spec.md` is missing or still an unfilled scaffold (two or more lines starting with `<`).

   `test_mark_spec_refuses_and_writes_nothing` covers each case.
7. **R7.** `/sdlc:spec`'s Step 5 runs `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py mark-spec <NNN>`. It runs after the WAIT, after the `Edit`s and before `vet --strict`. Its `allowed-tools` gets the matching `Bash(...)` rule, written exactly as it runs. `test_spec_marks_the_spec_after_its_wait` (`tests/test_skills.py`) fails if the call appears before Step 5. The existing rule-coverage tests in `tests/test_skills.py` fail if the rule and the call differ.
8. **R8.** For a Tier 2 change with no spec-writer draft (`factory_records.spec_counts()` returns None) and a `spec_hash:` line, close's `Sdlc-Spec` line is built as follows (`sdlc.hand_spec_counts()`):
   - It keeps `model=hand` and adds `drift=`, `drift_reqs=` and, when any changed, `drift_ids=`, computed by `metrics.spec_line()` against the approved text.
   - When the landed `spec.md` blob id equals `spec_hash`, the approved text is the landed text, so `drift=0 drift_reqs=0` even with the blob gone.
   - When the ids differ, the approved text is `git cat-file blob <spec_hash>`.

   `test_a_hand_spec_with_a_recorded_hash_gets_drift` (`tests/test_archive.py`) checks both cases and fails if either field is missing.
9. **R9.** A hand spec whose ids differ and whose blob no longer exists leaves the drift fields out, never writes 0, and never fails the close. A hand spec with no `spec_hash:` writes exactly today's line: `requirements=` and `model=hand` alone. `test_a_hand_spec_without_its_approved_text_has_no_drift` covers both.
10. **R10.** When a closed Tier 2 change's `Close` commit has no `Sdlc-Spec`, the retrospective's history path in `spec_view()` uses the same `hand_spec_counts()` at the change's own commit. That gives `source: history` rows the same drift fields. `test_spec_view_reads_a_hand_specs_drift_from_history` fails otherwise.

Autopilot's calls a person overturned (2026-11-21-49):

11. **R11.** `factory_records.autonomy_counts()` adds `autopilot_calls: {stood, overturned, unread}`. The rules:
    - Each `D<n>` that the change's `runs/autopilot.md` records as `decided by autopilot: D<n> (<kind>): <answer>` is one call. The last line wins for a given id.
    - A call **stood** when the landed ledger's line still reads `→ decided by autopilot:`, or reads the person's `→ decided:` with the same answer.
    - A call is **overturned** when the ledger line reads the person's `→ decided:` with a different answer.
    - Anything else is **unread**: the line is gone, open, or in any other shape.

    `test_autonomy_counts_read_each_autopilot_call_by_its_ledger_line` (`tests/test_retro.py`) fails if any of the three is miscounted.
12. **R12.** `retro`'s `autonomy` gains `autopilot_overturned: {overturned, stood, n, rate, unread, missing}`, where `n` is stood plus overturned and `rate` is overturned over `n` (null when `n` is 0). `missing` names the record that doesn't exist: "a later change's reversal of a landed call: no record names the call it reverses". `test_retro_autonomy_counts_autopilot_overturns` fails if `rate` isn't computed from a fixture with one call of each kind.
13. **R13.** The approver's `overturned` figure is unchanged: `count: None`, and `OVERTURNED` stays in `UNMEASURED`. `test_retro_says_what_autonomy_cannot_count` passes unchanged.
14. **R14.** The report's *Autonomy* section has one line for autopilot's calls overturned, with its `n`, and `—` when null. `test_autonomy_text_names_autopilot_overturns` fails if the line is missing.
15. **R15.** The note-line regex in `factory_records.py` is a copy of the line format in `autopilot.py`'s `record_calls()`/`note()`, pinned in `tests/test_modules.py`: `test_autopilot_note_line_copy_matches`. It renders a line with autopilot's own code and fails if the copy no longer reads it.

The surface's key scan (2026-11-20-56):

16. **R16.** A new pure function, `retro._code_read_kinds(texts, config)`, gives each `@command` a map from each key it reads to `every run` or `branch`. The rules:
    - **Every run:** the key is read at a site that is unconditional in its function, and the function is reached from the command through a chain of call sites that are each unconditional by the same rule.
    - **Branch:** every other read that today's mention reach finds.
    - A site is **unconditional** when:
      - none of its ancestors inside the function is an `if`, `?:` expression, `for`, `while`, `match`, the handlers, `else` or `finally` of a `try`, a later operand of `and`/`or`, a comprehension or a lambda;
      - no statement before it in an enclosing block contains a `return`, `raise`, `break` or `continue`, nested definitions aside.

    A function reached only by being mentioned (a callback, a dispatch table) counts as `branch`. `test_the_scan_tells_every_run_reads_from_branch_reads` (`tests/test_surface.py`) uses a fixture like `SCANNED` with each shape and fails on any misplaced key.
17. **R17.** `_code_reads()` returns exactly the union of `_code_read_kinds()`'s keys, so readers, states, shares and retire candidates read as today. `test_the_scan_follows_what_a_command_reads_by_name`, `test_every_key_has_a_reader` and `test_a_key_is_used_when_a_reader_of_it_ran` pass unchanged.
18. **R18.** Each `key` item in `surface.items` gains `read_on`:
    - `every run` when some command reads it on every run;
    - `branch` when command readers read it only on a branch;
    - absent when only skills name it.

    The surface's line in the Simplicity report says how many keys are read on every run and how many only on a branch. `test_surface_keys_say_when_they_are_read` fails if a fixture key carries the wrong `read_on`.

## Design

**Fixed bugs.** `_milestone_verdicts()` in `sdlc.py` is the one reader. It serves `retro`'s `direction.milestones`, `_milestone_follow()` and `next_up()`'s `done_milestones`. The `shipped` search changes from `ideas_of(c)` alone to `ideas_of(c)`, plus `c["fixes"]` (the intent's `fixes:` line, already read by `_change_record()`), plus the keys of `(c["metrics"] or {}).get("fixes")` (the `Close` commit's `Sdlc-Fixes:` trailers, already parsed by `metrics.parse_trailers()`). Each is compared by `same_ref()`. Reading both sources means a change whose intent line was dropped from its own commit still counts. The trailer is built from `fixes:` (`closing.fix_trailers()`), so the two agree when both exist. `_seed_follow()` already reads `fixes`, so the two follow-through kinds now agree. `next_up()` treats `shipped` and `vanished` alike for "done", so status doesn't change.

**Hand spec drift.**
- **Where the hash goes.** `cmd_mark_spec()` in `sdlc.py` runs `git hash-object -w -- <rel spec.md>` through `_git()` from the change's checkout. That puts the approved text in the object store and gives git's own blob id, the same id `git rev-parse <ref>:<path>` gives later, with the same clean filters and object format, so no sha1 is worked out in Python. It writes the id to `intent.md` as `spec_hash:` with the in-place line edit `stamp_shipped` uses: it replaces the line if present, otherwise inserts it before the closing `---`.
- **When it runs.** The spec skill runs it once per approval, so a revised spec re-marks it and drift counts from the last yes.
- **What close and retro do with it.** A new `sdlc.hand_spec_counts(home, ref, folder)` reads `spec_hash` through `frontmatter_list()` from `<ref>:<folder>/intent.md`, compares it with `rev-parse <ref>:<folder>/spec.md`, and returns `{"draft": <approved text>, "writer": False}` or None. It lives in `sdlc.py` because both `closing._spec_trailer()` (ref = the branch) and `retro.spec_view()` (ref = the change's commit) call it, and `closing.py` holds only what close alone calls. Each calls it only when `spec_counts()` returns None, so a factory run is untouched.
- **No change to `metrics.spec_line()`.** Given `writer: False` it already writes `model=hand`, and given a `draft` string it already computes drift. The metrics module docstring's line on `hand` is updated.

**Autopilot overturns.**
- **What exists.** Autopilot logs each call in the change's committed `runs/autopilot.md` (`note()`: `- <stamp> decided by autopilot: D<n> (<kind>): <answer>`) and ticks the ledger with `DECIDED_AUTOPILOT`. The decide skill says an overturn is a hand edit of the ledger. So the landed ledger, compared against the log, is the record.
- **The reader.** `factory_records.py` gets `AUTOPILOT_NOTES = Path("runs") / "autopilot.md"` and the line regex, both copies pinned by test. `autonomy_counts()` adds the `autopilot_calls` pass, and `retro._autonomy()` sums it.
- **What it can't see.** An answer rewritten through `_placeholders()` reads as the same answer only if the text matches. Anything the script can't read is `unread`, never overturned. A reversal after landing, by a later change, has no record naming the call, which is what `missing` says.

**Key scan.**
- **One pass, two labels.** `_code_read_kinds()` extends `_code_reads()`'s single AST pass:
  - for each function, a set of unconditional nodes, worked out by walking its body with a "still unconditional" flag;
  - the flag clears inside the branch constructs R16 lists, and after any statement in the same or an enclosing block that contains an exit.
- **How reach is followed.** Calls whose node is unconditional give the every-run edges. Today's reach by mention gives the rest. A read is every-run only when both its site and its function's reach are. Parameter-bound sections are followed as today, and the read site decides the label.
- **What changes for callers.** `_code_reads()` becomes `{cmd: set(kinds)}` over the new function. `_key_readers()` keeps its tuples and also records each command reader's label in a parallel map that `surface()` uses to set `read_on`. `_states()`, `_surface_share()` and `_retire()` don't change.

**Docs.** REFERENCE.md's autonomy paragraph, its `spec` paragraph and its retro `surface` text. The new command goes in REFERENCE.md, `docs/FEATURES.md` and `docs/PROCESS.md` (the spec skill's `calls:`), and in CONTRIBUTING.md only if it lists commands.

## Contracts touched

- **Mechanism vs. judgment.** The hash is computed and written by `sdlc.py mark-spec`, not by the skill, so no logic sits in a skill's bash and a permission rule covers it exactly.
- **Skills' invariants.**
  - The spec skill keeps one WAIT, and `mark-spec` runs only after it.
  - Its new rule is written exactly as the call, and every rule is used.
  - No plain `Bash`.
  - `READS_CONFIG` is unchanged.
  - `mark-spec` writes, so it is in neither `READ_ONLY` nor `ALLOW_RULES`.
- **Writes before a WAIT.** No new exception: the edit to `intent.md` comes after the yes. The object written by `hash-object -w` is an unreferenced blob, as ship's deep-diff rounds already write. It dirties no checkout and `git gc` may prune it, which R9 handles.
- **Frontmatter.** It is edited in place by `stamp_shipped`'s rule, never through `frontmatter.dumps()`, and read as text through `frontmatter_list()`. No template changes, so `TEMPLATE_READS` and `RETIRED_KEYS` are untouched.
- **Metrics trailers are a contract.** A hand `Sdlc-Spec` line gains fields `spec_line()` already defines; nothing is redefined. A field that can't be known is left out, never written as 0, and measuring never refuses.
- **The factory boundary.** Core reads `runs/autopilot.md` only through `factory_records.py`, with copies of autopilot's format pinned by test (`tests/test_modules.py`). No other core file names the record, and `factory.py`/`autopilot.py` are never imported.
- **Modules loaded by path.** `metrics.py` and `factory_records.py` stay pure. `hand_spec_counts()` runs git, so it is in `sdlc.py`. Retro reaches it as `sdlc.hand_spec_counts`.
- **Retrospectives.** Read-only except for its report, with no new host command run. `unmeasured` stays honest: the approver's overturn stays listed, and autopilot's figure names its own missing record.
- **The base branch.** `mark-spec` asks `trunk_refusal()` and never names `main` in a git call.
- **Windows.** Every `_git` call already uses UTF-8 and no shell, any write passes `newline="\n"`, and paths given to git are `as_posix()`.
- **A doc's claim the change made false** (REVIEW.md). The `_code_reads()`, `_milestone_verdicts()`, `spec_line()`/metrics module and `autonomy_counts()` docstrings and REFERENCE.md's lines 1516–1534 are each updated in the same diff.
- **`[review] sensitive`.** `closing.py` changes (`_spec_trailer()`); if the base branch's config names it, ship's fuller review applies, as intended.

No invariant needs to change.

## Alternatives rejected

- **Committing a copy of the approved spec in the change folder (`spec.approved.md`).** It would survive `gc` and every clone. But it is a second spec in every folder that a reader or agent could take for the real one, and the intent asks for a hash. Left as question 1.
- **A ref (`refs/sdlc/spec/<change>`) pinning the blob until close.** It keeps the blob from being pruned, but it is new local state close would have to clean up, and other clones still lack it.
- **Recording the hash only, with no blob.** That gives "drifted or not" alone, not the drift figure a factory spec gets.
- **Counting the approver's settled-call overturns from `decision.md`'s `- SETTLED:` lines against the ledger.** A restart archives the decision, and a hand edit has no shape the script reads. The intent asks for autopilot's calls, and stretching to the approver's would count guesses.
- **Counting reversals after landing through a later change's `reworks:`.** `reworks:` names a change, not a call, so it would count a guess. It is named as `missing` instead.
- **Replacing the scan's mention reach with calls only.** Callbacks and dispatch tables would lose their reads, so a key still read would show `unused` and become a retire candidate. That is the unsafe error 204 chose to avoid. The union stays, and calls only decide the `every run` label.
- **Making a key read only on a branch `unmeasured` instead of `used`.** That changes the share and the retire list, and the intent asks only to separate the two. Left as question 4.
- **Resolving a titled `Groups:` reference to the fixed bug's id through `retired_entries()`.** That matches by title on the fix path, which the register's reference rule forbids.

## Verification

- `./check.sh`: ruff, ruff format, the full pytest run and `claude plugin validate --strict`, all green. Every test named in R1–R18 is new or passes as named.
- `uv run --group dev pytest -q tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_skills.py tests/test_modules.py -n auto`, all green.
- `uv run --group dev pytest -q -m portable`, green: `mark-spec`'s test is marked `portable` if it uses no shebang fakes.

What a person checks, since no gate can:

- On a real Tier 2 change made by hand, `/sdlc:spec`'s yes leaves `spec_hash:` in `intent.md`. After `/sdlc:close`, `git log -1 --format=%B` on `main` shows `Sdlc-Spec: requirements=<n> model=hand drift=<n> drift_reqs=<n>`.
- `uv run --quiet --script scripts/sdlc.py retro` in this repo: under `direction.milestones`, a grouped bug that a closed change fixed reads `shipped` (e.g. 2026-11-20-27 by 198, if its milestone is still open). The surface's key items carry `read_on`, and *Autonomy* has the autopilot-overturned line with its `n`.
- `run-cases` for the `spec` skill's case is the person's to run, a paid call, once the skill text changes.

