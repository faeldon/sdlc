---
id: 251
slug: ship-rereview-reads-fixes
kind: spec
created: 2026-12-04
updated: 2026-12-04
---

# 251 — ship rereview reads fixes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Assumptions I checked in the code before writing these:

- Each `/sdlc:ship` step that passes `--shipping` writes the change's ship marker, `sdlc-ship.<NNN-slug>.json` in the git common dir (`_write_ship_marker()`). The marker holds `{change, step, since}`. `ship` removes it. `shipping_of()` reads `change`, `step` and `since` and ignores any other key.
- `findings <NNN> --shipping` runs after every review: in Step 4, and in Step 6's fix-then-commit rerun. When Step 4 rewrites the file after an `edit the message` answer, it reads it back with the same call.
- `_question_head()` decides the lead and the options from the findings alone. `ship_question()` is its only caller. The factory never calls `preflight --question` and never writes or reads the ship marker (nothing under `plugins/factory/` names either).
- `FRESH_RE` already reads `Fresh review: ran, <anything>` as `ran`, and keeps the rest as `said`.
- `findings` and `preflight` are in `READ_ONLY`. Their only writes today are the ship marker and the CI cache, both in the git common dir.

The requirements:

1. **R1.** `findings <NNN> --shipping` records the review round in the change's ship marker under a new `reviews` key. Each round holds:
   - its number
   - `at`, a UTC stamp
   - `head`, from `git rev-parse HEAD`
   - `through`, the highest finding id in `findings.md`
   - `answered`, the ids then `open` or `fix`
   - `read`, the paths that round's review read
   - `blobs`, on a deep diff only (see R2)

   A rerun on a tree that differs only in the change's own `findings.md` updates the last round's `through` and `answered` and adds no round. A rerun on any other change of the tree adds round n+1.
   Test: `test_findings_shipping_records_a_round_and_a_reread_is_the_same_round` fails if rereading after an edit to `findings.md` alone counts a second round, or if a changed source file doesn't count one.

2. **R2.** On a deep diff (`_risk_report()`'s `deep`), the round also records `blobs`: each path of the change's diff (`changed_paths()`, both sides of a rename, the change's `findings.md` left out), mapped to the blob id of its content at that moment (`git hash-object -w`), or `null` for a deleted path. On a diff that isn't deep, no blob is written.
   Test: `test_only_a_deep_diff_snapshots_its_paths` fails if a round on a non-deep diff holds `blobs`, or a deep one lacks a path its diff changes.

3. **R3.** Without `--shipping`, `findings` writes no marker and no `reviews`. Every other `--shipping` step (`base`, `resolve`, `preflight`, `accept`) rewrites the marker's `step` and `since` and keeps its `reviews` unchanged. `shipping_of()` returns exactly what it returns today.
   Tests: `test_findings_without_shipping_records_no_round` and `test_other_shipping_steps_keep_the_review_rounds`. The existing marker tests in `tests/test_board.py` and `tests/test_sdlc.py` still pass.

4. **R4.** A last round whose `at` is `SHIP_STALE` old or more reads as no rounds. The next `findings --shipping` records round 1, and the next fresh review is full.
   Test: `test_a_stale_review_round_starts_over_at_round_one` fails if a round from more than `SHIP_STALE` ago still counts.

5. **R5.** `preflight <NNN> --fixes` prints one JSON object: `round` (the round about to run), `scope` (`full` or `fixes`), `why`, `since` (the last round's number), `paths`, `new_paths`, `answers` (the last round's `answered`) and `diff`. When the fix diff touches only paths an earlier round read, `scope` is `fixes`:
   - `paths` holds every path whose current content differs from the last round's `blobs`, over the union of the blob paths and the current diff's paths.
   - `diff` is a unified diff from each blob to the current file, for those paths only. A binary side reads as `Binary <path> changed`.

   This is the intent's narrowing.
   Test: `test_a_fix_inside_read_paths_gets_the_fix_diff_and_the_findings_it_answers` fails if `diff` holds a hunk from before the last round, or `answers` isn't the last round's `open` and `fix` ids.

6. **R6.** When the fix diff touches a path that no earlier round's `read` holds, an untracked new file included, `scope` is `full` and `new_paths` names each such path. The round a full review runs reads every path of the change's diff. A `fixes` round reads its `paths`. That is what R1's `read` records.
   Test: `test_a_fix_touching_an_unread_path_gets_a_full_review`. This is the intent's third test.

7. **R7.** `scope` is `full` in each of these cases, with a `why` naming which:
   - no round is recorded (round 1, a stale round, or a ship run without `--shipping`)
   - the last round has no `blobs` (it wasn't deep)
   - `HEAD` differs from the last round's `head` (a rebase or a commit since)
   - a blob the last round names is gone from the object store

   Test: `test_the_fix_scope_is_full_without_a_usable_last_round`, parametrized over the four cases, fails if any one gives `fixes`.

8. **R8.** `preflight --fixes` writes nothing in the checkout and adds no object to the store. It hashes with `git hash-object` without `-w` and reads blobs with `git cat-file`. With `--shipping`, it marks the step `review`.
   Test: `test_preflight_fixes_writes_nothing` fails if `git status --porcelain` or `git count-objects -v`'s `count` changes across the call.

9. **R9.** `--fixes` is refused alongside `--question` or `--preview`, as those two already refuse each other, and the question-only flags without `--question` stay refused.
   Test: `test_preflight_fixes_is_refused_with_question_or_preview`.

10. **R10.** `_question_head()` winds down when all of the following hold. Its lead is then `Commit this after review round <n>, filing <ids> as nits` (`as a nit` for one), and its options are `yes`, then `fix <ids> first`, then `fix all N first` when more could be fixed than the `fix` findings, then `edit the message`.
    - at least one finding is `fix`, every `fix` finding is a Nit, and none is `open`
    - the round is 2 or later, and either:
      - no finding numbered above the previous round's `through` is Important, or
      - the round is `SHIP_ROUNDS` or later

    The old `commit without fixing, recording …` option is dropped there, since `yes` now does what it did.
    Test: `test_a_round_raising_only_nits_recommends_filing_them`. This is the intent's first test.

11. **R11.** `SHIP_ROUNDS` is a constant, 3. At round 3 or later the head winds down under R10's other conditions, even when that round raised an Important that is no longer `fix` or `open` (dismissed or fixed).
    Test: `test_the_round_limit_recommends_filing_the_nits`. This is the intent's second test. It fails at `SHIP_ROUNDS - 1` with an Important raised, and passes at `SHIP_ROUNDS`.

12. **R12.** The head never winds down with a finding `open`, with an Important `fix`, at round 1, or with no rounds at all. In every such case the question is the one today's code words.
    Test: `test_question_never_winds_down_past_an_important_or_without_rounds`. The existing `test_question_leads_with_what_ship_recommends` cases pass unchanged.

13. **R13.** Every head `_question_head()` can return has 2 to 4 options, `yes` first, and only `yes` commits. `fix <ids> first` and `fix all N first` lead back to the question, as `fix all N first` does today.
    Test: `test_every_question_head_offers_two_to_four_options_yes_first`, parametrized over the heads above.

14. **R14.** `cmd_ship_question()` reads the rounds from the change's marker itself. The skill passes no flag for them, so a skill can't leave a round out.
    Test: `test_the_question_command_reads_the_review_rounds_from_the_marker` fails if a marker at round 2 with only Nits raised doesn't change the printed lead.

15. **R15.** The ship skill names the new behaviour.
    - `fresh.md` runs `sdlc.py preflight <NNN> --fixes --shipping` before spawning the reviewer.
    - On `scope: fixes`, the reviewer's prompt holds `diff`, the `findings.md` sections of each id in `answers`, the change's folder and the review docs' paths. On `full`, it holds what it holds today.
    - The note line on a `fixes` round reads `Fresh review: ran, on the fixes since round <n>`.
    - Step 5 shows the wound-down lead and says what `fix <ids> first` does.
    - Step 6 counts `fix <ids> first` among the answers that fix and ask again.

    Test: `test_ship_s_fresh_review_reads_the_fix_diff_the_script_scopes` in `tests/test_skills.py` pins those lines. The existing allowed-tools, one-WAIT and `test_ship_asks_the_question_the_script_words` tests pass unchanged: the existing `preflight *` rule covers the call.

16. **R16.** `Fresh review: ran, on the fixes since round 2` reads as ran (`findings_fresh()` gives `{"ran": True, "said": …}`), and `ship` stamps a deep diff whose note holds it.
    Test: `test_a_fixes_round_note_counts_as_the_fresh_review_ran`.

17. **R17.** AGENTS.md's *Updates* paragraph says the ship marker also holds ship's review rounds, and that `findings --shipping` writes the reviewed content's blobs to the object store on a deep diff.
    Test: `test_agents_md_names_every_state_write_and_factory_read` gains an assertion that the paragraph names `review rounds`, and keeps its `three writes made with no WAIT` assertion.

## Design

**Where the rounds live: the ship marker.** The marker is already written by `findings --shipping`, the step that runs once a review is done. It lives in the git common dir, so it dirties no checkout, and `ship` removes it once the folder is stamped. `_write_ship_marker(root, change, step, reviews=None)` reads the existing marker first. When `reviews` isn't given, it carries the existing `reviews` key over, so `base`, `resolve`, `preflight` and `accept` keep it. The marker is still written whole, through a temporary file and `os.replace`. `shipping_of()` is untouched: it reads only its three keys. `findings.md` stays exactly as it is. No template changes, no new note line beyond the fresh line's `said`, and no `Sdlc-Findings` key, so retro and metrics see nothing new.

**Recording a round: `record_review_round()`.** `cli_findings` calls it when `--shipping` is given, after `findings_entries()`.

1. It reads the change's diff with `changed_paths()`, both sides of a rename, and leaves out `<folder>/findings.md`. Those are the round's candidate paths.
2. It computes a content key for each path with `git hash-object` (no `-w`), so a rerun can be compared without writing anything.
3. If the last round isn't stale (R4) and its key map equals this one, it updates that round's `through` and `answered` and stops (R1).
4. Otherwise it appends round n+1, and its `read` is:
   - round 1, or a round whose scope was `full`: every candidate path
   - a `fixes` round: its fix diff's paths, from the same function `--fixes` uses

   Either way it is added to the union of all earlier rounds.
5. On a deep diff only, it also runs `git hash-object -w --stdin-paths` over the candidates and stores `blobs` (R2). That is the one new kind of write, inside a step that already writes.

Both git calls go through a helper that passes `encoding="utf-8"`, and paths are posix, as `changed_paths()` already gives them.

**Scoping a re-review: `fix_scope()`, behind `preflight --fixes`.** It is pure apart from read-only git calls (`rev-parse HEAD`, `hash-object` without `-w`, `cat-file -e` and `cat-file blob`).

1. It loads the rounds and applies R7's full cases in order.
2. Otherwise, for each path in the union of the last round's `blobs` keys and the current candidates, it compares the current hash with the blob id. A path missing on one side counts as changed.
3. Changed paths outside the union of every round's `read` are `new_paths`. If there are any, the scope is `full` (R6).
4. Otherwise it builds `diff` with `difflib.unified_diff` over the decoded texts. A side that holds a NUL or fails to decode as UTF-8 gives `Binary <path> changed`.

It writes nothing (R8). `cli_preflight` gains `--fixes`, which is mutually exclusive with `--question` and `--preview` in the same refusal those two share (R9). With `--shipping` it marks `review`.

**The question: `_question_head(findings, rounds=None)`.** `rounds` is `{"round": n, "no_important": bool}`, built by `review_rounds()` from the marker. `no_important` means no finding numbered above the previous round's `through` is Important. A round that raised nothing counts as raising no Important. `ship_question()` takes `rounds=None` and passes it through. `cmd_ship_question()` reads it (R14).

The existing branches stay in their order: `open` first, then `fix`, then `Commit this`. The wind-down sits inside the `fix` branch and applies only under R10's conditions, so an Important is never recommended for filing (R12). A wound-down head is a commit head (`commits = True`), so every clause `ship_question()` adds still follows it. The skill passes `--nits`, as it does today for `commit without fixing`, so the clause naming the register stays. On a yes, Step 5's account is the old `commit without fixing`: each `fix` finding becomes `recorded`, with its `[nit]` entry as shown in Step 4, and `ship` takes no `--fixed`.

**The skill.**
- **`fresh.md`**, Step 3: before the reviewer, run `preflight <NNN> --fixes --shipping`.
  - On `full`, the prompt is today's.
  - On `fixes`, the prompt holds `diff`, the answered findings' sections copied from `findings.md`, the folder and the review docs' paths. It tells the reviewer that its job is whether those findings are fixed, and what the fix itself broke: a fault only in lines the diff adds or changes, or newly reaches.
  - The note says `Fresh review: ran, on the fixes since round <since>`. A skip keeps its old line.
- **`SKILL.md`**:
  - Step 5 gives the wound-down example and the meaning of `fix <ids> first`. Nothing commits on it: the fixes are made, the gate runs, Step 3 reruns, and the question is asked again.
  - Step 6's opening names only the old `yes` as fix-then-commit.
  - Step 4's report says which round this is when the round is 2 or later.
  - No new bash command, so no new rule. One WAIT heading.

**Edge cases.**
- Step 4's `edit the message` reread is the same round (R1).
- A rebase or commit between rounds gives a full review (R7).
- A fix that turns a diff deep has no blobs from the last round, so it gets a full review (R7).
- Blobs pruned by `git gc` give a full review (R7).
- A ship abandoned and picked up past `SHIP_STALE` starts again at round 1 (R4).
- The factory and autopilot never pass `--shipping`, so they never have rounds, and their questions and reviews are unchanged.

## Contracts touched

- **Ship asks only the question `preflight --question` words, and its first option is its recommendation.** The wound-down lead is worded by `_question_head()`, and `cmd_ship_question()` reads the rounds itself (R14). The skill's `Never word the question by hand` stays, pinned by `test_ship_asks_the_question_the_script_words`.
- **Every WAIT asks in a dialog with 2–4 answers, and only a chosen yes approves.** Every head keeps 2 to 4 options, `yes` first (R13). The new non-yes option, `fix <ids> first`, never commits: it leads back to the question, as `fix all N first` does. I rejected a `fix …, then commit` option because a non-yes answer would then approve a commit.
- **Writes before a WAIT, and state writes outside the six.** No artifact write is added. The rounds go into the ship marker, one of the three state writes AGENTS.md names, which dirties no checkout. **Said loudly:** on a deep diff, `findings --shipping` also writes blobs to the git object store (`hash-object -w`). They are unreferenced objects: no ref, no index, no stash, no file in any checkout, and `git gc` prunes them in its own time, after which the scope falls back to full. `findings` stays in `READ_ONLY` with this write, as it already is with the marker's. AGENTS.md's *Updates* paragraph says so (R17). If the person reads "adds no new write" as excluding the object store too, the fallback is to keep the reviewed text in the marker itself (see *Alternatives rejected*).
- **Never a stash.** No `git stash`, and no `stash create` either. The snapshot is per-path blobs whose ids sit in the marker.
- **`findings.md` decides nothing, is rewritten each run, and keeps its ids.** It isn't changed in shape. The new `Fresh review: ran, on the fixes since round <n>` line is a `ran` line by the existing `FRESH_RE` (R16), so ship's deep-diff refusal and the question's fresh clause mean what they meant.
- **`ship --fixed --through` refuses when anything new was raised.** Untouched. A wound-down yes passes no `--fixed`, and the old fix-then-commit yes keeps its rerun and its refusal.
- **Narrow `allowed-tools`, one WAIT heading.** The new call is `preflight … --fixes --shipping`, covered by the existing `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py preflight *)` rule. No `if` or loop goes in a bash block: the full-or-fixes decision is the script's. No heading is added.
- **The base branch is never written into a git call as `main`.** `changed_paths()` already takes `trunk`. The new calls name `HEAD` and blob ids only.
- **The scripts run on Windows.** Every new `subprocess.run` names `encoding="utf-8"`. Paths are git's posix output. The marker is written with `newline="\n"`. `difflib` is the standard library.
- **No effect on the factory's landing or on autopilot.** Neither passes `--shipping`, and nothing under `plugins/factory/` reads the marker or `_question_head()`.

No invariant needs to change: no `- CONTRACT:` or `- RELAX:` line.

## Alternatives rejected

- **A tree object or `git stash create` as the snapshot.** A tree needs a temporary index and `write-tree`, which is more moving parts than per-path blobs and buys nothing: the scope is computed per path anyway. `stash create` writes no stash ref, but it reads as a stash, and the rule says never one.
- **The reviewed text kept in the marker itself.** This adds no object write at all. But the board and `status` read the marker on every poll through `shipping_of()`, and a deep diff's files would make it hundreds of kilobytes. This is the fallback if the person rules out the object store.
- **The round count in `findings.md`'s note (`Review round: 3`).** It would be committed with the change, it would need a `templates/findings.md` edit (an irreversible path), and it means nothing once the change lands.
- **Counting a round at every `findings --shipping` call.** Step 4 rereads the file after every `edit the message`, so the count would climb with no review run. Only a changed tree makes a round.
- **A `[review] rounds` config key.** It would mean a new key, `READS_CONFIG`, REFERENCE.md and setup drift for a number no host has asked to tune. Since it is a constant, a key can come later without breaking anything. Left open below.
- **Winding down from round 1, on a first review that raised only Nits.** That would overturn the nit rubric's "fix the cheap ones now", and today's `one-nit` case, for every change. The loop is the problem, not the first round.
- **A `fix …, then commit` option beside the wound-down yes.** It would let an answer other than `yes` approve a commit.
- **A new `sdlc.py` command for the scope.** A new thing ship needs belongs in `preflight`, which already holds the `--question` and `--preview` print modes.

## Verification

- `./check.sh` exits 0: ruff, the format check, the full pytest run, and `claude plugin validate --strict`.
- `uv run --group dev pytest -q -n auto tests/test_preflight.py tests/test_findings.py tests/test_skills.py tests/test_modules.py tests/test_board.py` passes, with each test R1–R17 names present and passing.
- `uv run --quiet --script scripts/sdlc.py drift` reports nothing: neither `defaults/` nor `guide/` is edited.
- **The person's:** one `/sdlc:ship` by hand on a deep diff with at least two fix rounds. Check three things:
  - The second fresh review's prompt holds only the fix diff and the findings it answers, and the note reads `Fresh review: ran, on the fixes since round 1`.
  - A fix that adds a file outside the diff brings back a full review.
  - After a round that raised only Nits, the question opens `Commit this after review round 2, filing … as nits` and still offers `fix … first` and `edit the message`.

  This is a paid, interactive pass, so it is never a requirement's check.

