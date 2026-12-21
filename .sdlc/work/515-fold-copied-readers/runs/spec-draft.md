---
id: 515
slug: fold-copied-readers
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 515 — Fold the readers two changes left copied: the untracked-path readers and the `KEPT_APART` pairs · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

What I checked in the code before designing. The two untracked-path readers differ in one thing only:
- `factory._unseen_paths()` leaves out every change folder (`.sdlc/work/`).
- `landing._all_untracked_outside()` leaves out only the one change's folder.

The intent names two other differences, and neither is real:
- `COUNTER` and `.sdlc/` + `STATE_FILES` are the same path, `.sdlc/last-id`.
- Both readers leave out what the checkout's own ignore rules ignore: `ls-files --exclude-standard` and `git status` read the same rules. The landing's "those the base ignores included" means paths the base branch's rules would ignore. `_unseen_paths()` keeps those too.

Of the landing's four callers, three are code (`_ship_args()`, `_amend_record()`, `_amend_patch()`). The fourth, `_untracked_outside()`, is called only by `tests/test_land.py`.

R1. **One reader.** `landing.untracked_outside(entries, root, own)` returns every `??` path in `_status_entries()`'s `entries` for checkout `root` that is outside folder `own` and isn't a `.sdlc/<STATE_FILES>` path. Paths the base ignores are included. The folder is named by its resolved path, so a worktree reached through a symlink still leaves it out. The check is a new test, `test_one_reader_lists_the_untracked_paths_outside_a_change` (`tests/test_land.py`), on a worktree holding five files:
- `new.txt`
- a file under the change's own folder
- `.sdlc/work/002-other/notes.md`
- `.sdlc/last-id`
- `debug.log`, which only the base branch's rules ignore

Given the change's folder, the reader lists `new.txt`, the other change's file and `debug.log`. Given `root / ".sdlc/work"`, it lists `new.txt` and `debug.log`. The symlink case that `test_ship_args_and_the_fix_share_one_untracked_list` holds today moves into this test.

R2. **The build gate counts through it.** The `Untracked:` count on a round attempt is the length of `landing.untracked_outside(landing._status_entries(root) or [], root, root / work_rel(root))`, so every change folder stays exempt, as now. When git fails, the count is 0, as now. The check is `test_the_gate_counts_untracked_paths_as_the_landing_reads_them` (`tests/test_factory_gate.py`). A round attempt on a worktree holding `new.txt`, `.sdlc/last-id` and an untracked file under another change's folder records `Untracked: 1`. `test_a_round_attempt_records_its_tree_and_changed_paths` still passes unchanged.

R3. **The landing's callers keep their results.** `_ship_args()`, `_amend_record()` and `_amend_patch()` each get their list from `untracked_outside(entries, root, folder)`, with only the change's own folder exempt. They stage, leave and refuse exactly what they do today. The checks are tests that already exist and pass unchanged:
- `tests/test_land.py`: `test_land_commits_the_builds_new_file_and_refuses_a_stray`, `test_land_without_a_snapshot_refuses_an_untracked_path` and `test_a_landing_leaves_out_what_the_base_ignores`
- `tests/test_train.py`: `test_a_put_back_change_takes_its_patch_into_its_landing_commit` and `test_a_relanded_close_never_commits_a_staged_stray`

`test_ship_args_and_the_fix_share_one_untracked_list` is rewritten without `_untracked_outside()`. It asserts that `_ship_args()`'s `--add` paths are the reader's list minus `_base_ignored()`, and that its `--leave` paths are the ignored ones.

R4. **The copies are gone, and the reader stays in landing.py.** `factory._unseen_paths()`, `landing._all_untracked_outside()` and `landing._untracked_outside()` are deleted. `untracked_outside` is added to `LANDING_NAMES` in `tests/test_modules.py`, so `test_the_landing_lives_in_landing` fails if `factory.py` defines it. The deletions themselves are checked by the `checks.md` section `## The copied readers are gone`.

R5. **`capped_park` merges.** `parking.py`'s `capped_park()` is deleted. `park_now()`, and the two readers in `run_state.py` that call it, call `factory.run_records.capped_park(park, cfg["park"]["deadline"])` instead. The checks:
- `test_a_forged_park_never_waits` and the rest of `tests/test_factory_park.py` pass unchanged.
- `test_both_park_caps_cut_a_record_alike` is retired. It compared the copy with the original, and there is now one definition.

R6. **`shown_items` merges.** `landing.shown_items(folder)` becomes `landing.decision_shown(folder)`. It reads the current `decision.md` strictly as UTF-8 and returns `factory.run_records.shown_items(lines)`, or `[]` when there's no decision. Both of its callers use it. The checks:
- `test_shown_lines_read_in_every_shape` (`tests/test_factory_decisions.py`), pointed at the new name, passes with the same expected lists.
- `test_shown_notes_are_asked_shown_and_committed` (`tests/test_land.py`) passes unchanged.
- The `factory.landing.shown_items` assertion in `test_look_readers_are_the_factorys` is removed, since one definition compared with itself proves nothing.

R7. **`resolved_files` merges.** `landing.resolved_files(folder)` becomes `landing.conflicts_resolved(folder)`, the name and shape of `sdlc.py`'s wrapper. It reads `folder / run_records.CONFLICTS` strictly as UTF-8 (or `""` when the file is missing) and returns `factory.run_records.resolved_files(text)`. `resolution_signals()` calls it. The check is `test_the_landings_resolutions_are_the_ones_sdlc_reads`, pointed at the new name, which passes with its current expectations.

R8. **`_terms` merges.** `factory._terms(root)` becomes `factory._main_terms(root)`. It returns `[]` when `root` is None. Otherwise it finds the main checkout (`_all_checkouts(root)[0]`, else `root`) and returns `run_records._terms(main)`. `_defused()` and `forbidden_lines()` call it. The check is `test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder` (`tests/test_factory_gate.py`), which passes unchanged.

R9. **`KEPT_APART` holds only pairs that mean different things.** Its keys are exactly `("factory.py", "landing")`, `("autopilot.py", "_whole")`, `("landing.py", "gate_kind")`, `("landing.py", "look_mark")` and `("evidence.py", "REPLY_RE")`, each with the sharper reason given in Design. The check is `test_no_record_reader_is_defined_twice`. It fails if a merged pair is still listed ("lists a pair one side no longer defines") or if a merge left a factory definition behind ("defined … again").

R10. **No doc or docstring names what is gone.** Every text that names a deleted or renamed function now says what is true:
- `docs/CONTRIBUTING.md`'s substring example (line 213), rewritten as "`_terms(` also matches `_main_terms(`"
- `run_records.py`'s module docstring (its examples of kept pairs become `landing()`, `gate_kind()`, `look_mark()`), the docstrings of its `capped_park()`, `shown_items()` and `_terms()`, and its comment naming `landing.shown_items()`
- `parking.py`'s module docstring
- the two docstrings in `run_state.py`
- the docstrings in `landing.py` and `factory.py` that named the old readers

The check is the `checks.md` section `## No doc names a removed reader`.

## Design

**The untracked-path reader.** `untracked_outside()` goes in `landing.py`, right where `_all_untracked_outside()` is now, with that function's body. It takes the exempt folder as `own`, where today it reads a fixed `folder`. Every caller names its exemption in the call:
- The landing passes the change's `folder`.
- The gate passes `root / work_rel(root)`.

The two exemptions differ on purpose, and the reader's docstring says why:
- **The gate leaves out every change folder.** Its `Untracked:` line says whether a check that reads git's index ran blind to a code path. Its sibling list, `_changed_with_fork()` (what `SDLC_CHANGED` tells the round check), leaves out every change folder in the same way. Counting another change's records would block a reuse for files no check reads as code.
- **The landing leaves out only its own folder,** because it decides what this change's commit may take. A file in another change's folder is a stray, refused by name (REVIEW.md, *A commit that stages what the change didn't write*).

`.sdlc/last-id` is exempt for both through `STATE_FILES`, which `test_land.py` pins to `sdlc.py`'s. `factory.COUNTER` stays for its other readers (`_hand_paths()`, `resolve`). Today it names the same path. If `sdlc.py`'s `STATE_FILES` ever grows, the gate will leave out the new file too, which is right: it is the change's own state, untracked until ship commits it.

The gate now reads `git status --porcelain -z --untracked-files=all` (`landing._status_entries()`) where it read `ls-files -z --others --exclude-standard`. The two list the same paths, unquoted, relative to the root, under the same ignore rules, so the count doesn't change. With one source, a path the gate counts is one the landing lists, by construction. It runs once, inside the slot and before the check, where `ls-files` ran. `git status` may refresh the index's stat cache under an optional lock. Nothing else writes this worktree's index during a gate: the builder isn't running, and `worktree_tree()` uses an index of its own. This is the one changed behaviour, and it is internal: the count stays the same.

The three landing callers keep their own `_status_entries()` read, which they also use for other things (`_amend_record()`'s dirty list). Each reads git once, as now, so no read comes after a step that changed what it reads.

**The nine pairs.** Each pair's two sides, read in full:

| Pair | The two sides | Outcome |
|---|---|---|
| `_terms` | same body; the factory first finds the main checkout from any root | merge (R8) |
| `resolved_files` | same rule; landing reads `conflicts.md` from the folder | merge (R7) |
| `shown_items` | same rule, unwrapping included; landing reads `decision.md` | merge (R6) |
| `capped_park` | same arithmetic; parking takes the config, the module the minutes | merge (R5) |
| `landing` | the factory's binding of `landing.py` against a reader of in-flight landings | apart |
| `_whole` | autopilot's is above 0; the module's is any whole number, negatives included | apart |
| `gate_kind` | how a landing was gated (`train`, `none`, a kind) against a gate file's kind from its name | apart |
| `look_mark` | the words a filed look's entry opens with against a ledger look line's state word | apart |
| `REPLY_RE` | a builder or reviewer reply's path, patch rounds included, split into parts, against a review or landing reviewer's reply for the board | apart |

A merged pair keeps one definition, in `run_records.py`. Where the factory side read a file or found the main checkout, that step stays in a thin wrapper under a new name (R6, R7, R8). Where it differed only in an argument, callers call the module directly (R5). A wrapper's new name keeps `KEPT_APART` meaning what it says: one name for two different things.

The wrappers keep their strict UTF-8 reads, so a file that won't decode behaves as it does today. `run_records._terms()` keeps its own strict read, and stays in `test_run_records_reads_file_or_empty_through_one_helper`'s `kept_apart`: a terms file that won't decode gives no terms rather than mangled regexes. Reaching a private name of the module (`run_records._terms`) has precedent: `_marked()`, `_login()`, `_through_links()` and `machine_pool`'s `_whole()`. `test_every_bound_record_name_exists` covers it.

The sharpened reasons in `KEPT_APART` (R9):
- `landing`: "a name shared by chance: the factory's binds `landing.py`; the module's says whether a landing is in flight in a change folder"
- `_whole`: "autopilot's is a whole number above 0, its bounds' test; the module's any whole number, 0 and below too, each caller bounding it"
- `gate_kind`: "landing's says how a change's landing was gated, `train`, `none` or its passing attempt's kind (484 R11); the module's which gate a `build/` file records, from its name"
- `look_mark`: "landing's is the words a look's filed entry opens with; the module's a ledger look line's state word, from its box and answer"
- `REPLY_RE`: "evidence's matches a builder report's or a reviewer's reply's path, a patch round's included, and splits it; the module's only a round or landing reviewer's reply, for the board's note"

The comment above the dict becomes: "each pair differs in meaning; a pair that differed only in what it was given was merged".

**Boundaries.**
- **Always:** each caller's results stay as they are, apart from the gate's git command named above.
- **Ask first:** before widening the landing's exemption, or before folding any other untracked-path listing (see the questions).
- **Never:** rename a reader that `sdlc.py`, the board or close call (`run_records.landing()` and the rest). Never add a subprocess or an import to `run_records.py`. Never edit `autopilot.py`: its pair stays apart, and only its reason in the test changes.

## Contracts touched

- **`run_records.py` is pure and the one parser of a run's records** (AGENTS.md, *Modules loaded by path*). Its code doesn't change, only docstrings and one comment. The merges move parsing towards it: after this change, four fewer record parsers live in a factory script.
- **Modules loaded by path, bound to `factory.py`'s names.** `landing.py` already reaches `factory.<name>`. `factory.py` reaches `landing.untracked_outside` and `landing._status_entries` as it already reaches `landing._unlanded`. `test_the_line_between_landing_and_its_modules_holds` doesn't flag a name `factory.py` reaches.
- **A function lives in `landing.py` when it is the landing's, or only code there calls it** (`tests/test_modules.py`). The reader decides what the landing stages and refuses, so it is the landing's, like `_unlanded()`, which the round snapshot also calls. R4 adds it to `LANDING_NAMES`.
- **`[review] sensitive` names `landing.py`.** Keeping the reader there means any later edit to an exemption gets the deep review. This change edits `landing.py`, so it gets one too.
- **The scripts run on Windows** (`tests/test_windows.py`). No new subprocess. Paths are compared as POSIX, as `_all_untracked_outside()` already does (`as_posix()` against `git status -z`).
- **Pinned copies are pinned by tests** (AGENTS.md, *The factory*). A merged pair's pin test goes, because there is nothing left to pin. `test_the_landings_resolutions_are_the_ones_sdlc_reads` stays, because `sdlc.py`'s `conflicts_resolved()` is still a separate reader of the same file.

No invariant needs to change.

## Alternatives rejected

- **One exemption for both callers.** Leaving out every change folder at the landing would drop a stray in another change's folder from `_ship_args()`'s refusal. It would sit in the worktree until close stops on it. Leaving out only the change's own folder at the gate would count other changes' records, block reuses for nothing, and disagree with `SDLC_CHANGED`. Each caller's exemption is right for its own question.
- **The reader in `factory.py`.** That is the other place `landing.py` reaches without a pinned copy. But then what the landing stages would be decided outside `[review] sensitive`, and a one-line edit there would escape the deep review.
- **A pure filter over a list of paths, each caller keeping its own git listing.** The gate's `ls-files` would stay. The exemptions would be shared, but there would still be two sources of the list. One source makes "the gate counts what the landing lists" true by construction, for the price of one `git status`.
- **Keeping each merged name as a same-name wrapper, and teaching `test_no_record_reader_is_defined_twice` to tell a wrapper from a copy.** That would mean an AST rule for "delegates", which is fragile. A new name is simpler, and keeps `KEPT_APART` meaning "one name, two things".
- **Renaming the five that mean different things, to empty `KEPT_APART`.** For example, `run_records.landing()` → `landing_in_flight()`. The board, `status` and close call it, and the intent asks to keep these apart, not to rename them.
- **Merging `_whole` as `run_records._whole(v) and v > 0`.** It is one line, it means something different, and merging gains nothing.
- **One change per pair, as the seed proposed.** Each of the four merges is a rename plus a call, and three of them touch `landing.py`. One change gets one deep review of it. The five left apart differ in meaning, so no per-pair seed is left to file.
- **The subtraction: deleting `_untracked_outside()` and nothing else.** That is in this change (R4). But on its own it leaves the gate's copy, which is the one that drifts.

## Verification

- `./check.sh` passes: ruff, format, the full suite, `claude plugin validate --strict`.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_land.py tests/test_factory_gate.py tests/test_modules.py tests/test_factory_park.py tests/test_factory_decisions.py tests/test_train.py` passes, the two new tests included (R1, R2).
- `checks.md` `## The copied readers are gone` exits 0 when this finds nothing:

  `grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|^def (capped_park|shown_items|resolved_files|_terms)\(' plugins/factory/scripts`
- `checks.md` `## No doc names a removed reader` exits 0 when this finds nothing:

  `grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|parking\.capped_park|landing\.(shown_items|resolved_files)\(|factory\.py.s `?_terms' AGENTS.md README.md docs plugins scripts`

  The `factory.py`'s `_terms` form is the one `run_records.py`'s docstring uses today.
- Nothing here is a person's check. No paid run, no deploy and no manual pass is needed.

