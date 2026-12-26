---
id: 589
slug: register-moves-to-issues
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 589 — Move a repo's register to GitHub issues in one approved step · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every test named below is new, in `tests/test_register_move.py`. It runs against the fake `gh` and the bare remote that `tests/conftest.py` and the pull-request tests already use, so it stays offline and inside the gate, unless another file is named.

1. **R1. The check writes nothing.** `sdlc.py register --to github --check` writes nothing but `REGISTER_CACHE`. That cache is state like the main lock, already one of the writes allowed without a WAIT. The command prints JSON with these fields:
   - `entries`: each entry in the base branch's register, with its `id`, `kind`, `title`, where it goes (`own issue` or `Nits: <theme>`) and its `action`. The action is `file`, `filed` (already on GitHub word for word, from a stopped run), `update` or `retire` (R12).
   - `already`: the entries GitHub holds that the file doesn't. They stay as they are.
   - `notes`: the seeds with design notes kept locally.
   - `config`: the diff of `.sdlc/config.toml`.
   - `land`, `subject`, `refusals`, `question`, `preview` and `approves`, the key a yes covers.

   `test_the_check_lists_every_entry_and_writes_nothing` fails if the fake GitHub records any write, if `git status` shows a change, or if an entry of any kind is missing from `entries`.
2. **R2. The preview warns that issues are public.** The preview names the repo the issues go on (its `owner/name`). It says that each entry's text becomes an issue comment there, readable by anyone who can see the repo, which is everyone if the repo is public. It also says that the local design notes stay local and nothing posts them. Past 40 lines it is cut with `_preview_cut()`, naming the `--check` output as the place holding the rest. `test_the_preview_says_where_entries_go_and_who_reads_them` checks each of these.
3. **R3. A refused move writes nothing, and every refusal comes before the first issue is filed.** No issue is filed, no commit is made and no checkout path changes. The refusals are:
   - the base branch's `archive.target` isn't `github`;
   - the base branch already says `backend = "issues"` and no move is in flight;
   - the main checkout has uncommitted changes;
   - the main checkout isn't on the base branch;
   - the command was run from a change's worktree;
   - GitHub can't be read;
   - GitHub holds an entry's id with other text, and no earlier run of this move filed it;
   - an entry wouldn't read back from its comment through `register_github.view()` (past `ENTRY_CAP` with its marker, or with a fence left open). This refusal names the entry.

   Each case is one parameter of `test_a_refused_move_writes_nothing`, which asserts no write call on the fake GitHub, an unchanged `HEAD` and a clean `git status`.
4. **R4. One yes covers only what it named.** The run writes only with `--approved <key>`, where the key equals what `--check` gives for the same entries, texts, config edit and land mode. Any other key is refused before any write and says to ask again. `test_a_key_from_another_register_is_refused` changes one entry on the base branch between the check and the run.
5. **R5. A local move files everything and commits once.** With the key and `[git] land` local, all of this happens under one `_main_lock()` hold, from the fresh GitHub read to the commit:
   - Each entry is filed through `register_github.write()` under its own dated id. An idea or a bug gets its own issue, its body marked `<!-- sdlc:seed:<id> -->`. A nit goes on its theme's `Nits: <theme>` issue, which is opened if there is none.
   - Then there is one commit on the base branch, subject `Move the register to GitHub issues`, holding exactly two paths: `.sdlc/config.toml` with `[register] backend = "issues"`, and the removed register file.

   `test_a_move_files_every_entry_and_commits_once` checks the following and fails on any of them:
   - `git show --name-status HEAD` lists any other path;
   - `tomllib` reads any key but `register.backend` changed;
   - a second commit appears;
   - `retired_entries()` reads the commit as retiring any moved id.
6. **R6. The register reads the same after the move.** `entries`, now reading issues, prints the same ids, kinds, titles and key lines (`parse_entries()`' `fields`) that the file held, in id order. Each `After:` naming a moved idea or bug sets its "blocked by" link. `test_entries_after_a_move_read_as_the_file_did` moves a register holding an idea, a bug and two nits of one theme.
7. **R7. References to entries still resolve.** An entry named on an open change's `idea:` or `fixes:` line is still claimed by that change after the move (`_open_claims()`, `status`'s Next up). `next-entry` never gives an id a moved entry holds, for any day. Checked by `test_a_claimed_entry_stays_claimed_after_a_move` and `test_next_entry_never_reuses_a_moved_id`.
8. **R8. No moved entry is renamed.** Suppose GitHub holds a moved id under a second comment once filing is done. The move stops there with a refusal naming both comments, and commits nothing. It never takes R9's rename in `write()`, which would break every reference to that id. Checked by `test_a_move_never_renames_an_entry`.
9. **R9. A stopped move finishes on a rerun.** A move stopped by a failed GitHub write exits 1 with no commit, and the base branch's file is still the register. A rerun with the same key files nothing twice: every id is held by exactly one entry marker on the fake GitHub. The rerun then makes R5's commit. A rerun from a clone with no `REGISTER_SENDS` reads an entry already on GitHub word for word as `filed`, not as a clash. Checked by `test_a_stopped_move_finishes_on_a_rerun_filing_nothing_twice` and `test_a_rerun_from_another_clone_files_nothing_twice`.
10. **R10. The config edit changes one line and nothing else.** It replaces the `backend =` line under an existing `[register]` table, or adds that line to the table, or appends `[register]` with `backend = "issues"` when there is no table. Every other byte is kept, comments and line endings included. The edit is refused if the result wouldn't parse to the same config with only `register.backend` changed. `test_the_config_edit_keeps_every_other_byte` covers all three shapes and is marked `portable`.
11. **R11. With no entries, there is nothing to file.** When the base branch has no register file, or one holding no entry, no issue is filed. The commit sets the key and removes the empty file when it is tracked. Checked by `test_a_move_with_no_entries_only_sets_the_key`.
12. **R12. Through a pull request.** With `[git] land = "pr"` on the base branch, the commit is proposed through `closing._record_pr()` as a record of kind `register`:
    - Its branch is `sdlc-register-<hex7>`. `RECORD_STEPS`, `RECORD_BRANCH_RE` and `run_records.RECORD_LIFECYCLES` each gain `register`.
    - The local base branch is left alone until the pull request merges. Then a rerun fast-forwards it and forgets the record, making no commit.
    - While the move is in flight, `status` shows it as `record_said()` words it.

    While the move is proposed, the register on the remote's base branch may gain, change or lose an entry. In that case:
    - The rerun's key differs (R4), so the question is asked again.
    - After the yes, the rerun files the new entries and updates the changed ones.
    - It retires on GitHub each entry it filed that the base branch's file has since lost. The retirement comment names that commit, and the issue is closed as not planned.
    - It then makes the commit again from the newer base, not by a three-way merge, so no register edit conflicts with it.

    Checked by `test_a_move_is_proposed_on_its_own_branch`, `test_a_merged_move_finishes_with_no_commit` and `test_a_proposed_move_follows_the_register_on_its_base`. `tests/test_record_lifecycle.py` checks the new table.
13. **R13. No leftover warning after a move.** After a move, `status` and `vet` name no leftover register. When the key was set by hand and the file left behind, the leftover line says how many entries it holds and the way on: set `[register] backend` back to `"file"` on the base branch, then run `/sdlc:setup register`. It never names the seed id. Checked by `test_no_leftover_is_named_after_a_move`, and by `test_a_leftover_file_is_named` in `tests/test_register_github.py`, changed to assert the way on in place of `2026-12-24-21`.
14. **R14. Design notes stay local and stay readable.** The move posts no design note. On issues, `entries --notes <id>` (`seed_notes()`) reads the seed's notes from its issue, or the locally filed file when the issue holds none. That way a moved seed's notes still reach `/sdlc:spec`, `take-notes` and the factory's seed path. `test_local_notes_stay_and_are_read_after_a_move` fails on any fake-GitHub call whose body holds `<!-- sdlc:notes:`, or when the notes stop printing.
15. **R15. Setup asks the question.** `/sdlc:setup register` runs `register --to github --check`, asks its `question` in setup's one WAIT with its `preview` on the yes option, and runs `register --to github --approved <key>` only after a yes. Setup's `allowed-tools` gains the rule `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register *)`. The command is in neither `READ_ONLY` nor `ALLOW_RULES`. Checked by the `checks.md` section *Setup asks the move's question*, which greps `skills/setup/` for both commands and the argument. `tests/test_skills.py` already fails on a command without a rule, a rule nothing uses, or a second WAIT.
16. **R16. The docs say how a register moves.** `docs/REFERENCE.md`'s *The register on GitHub issues* names `/sdlc:setup register`, the move's one commit, its pull-request path and that the notes stay local. `AGENTS.md`'s *Only the named steps push* names a register move's own branch beside a retrospective's and a setup refresh's. Its *The register* paragraph names the move's commit as the one that removes the register file. Checked by the `checks.md` section *The docs name the move*.

## Design

### What I took as given, checked in the code

- **Filing under an existing id already works.** `register_github.plan()` runs `register_file.plan_text()` on the rendered GitHub register. `write()` posts each id in `plan["file"]` under that same id (`_Run.post()`), so a move needs no new filing code. The intent says the issues backend files "under new ids"; that is true only of `inbox-commit`, whose skills take ids from `next-entry`.
- **Reaching GitHub doesn't depend on the backend setting.** `register_github._tracker()` raises only on `backend_problem()`, which is None for `backend = "file"`. So the move can file while the base branch still says `file`, and nothing reads those issues until the commit lands, since `register_of()` reads the base branch's config.
- **`next_entry_ids()` already counts the moved ids.** It walks `git log --all -p` over every register path, so the moved ids stay counted after the file is gone. On issues it also counts every marker GitHub holds. R7 pins this; no code changes.
- **The main lock is reentrant** (`_main_lock()`), so the move can hold it across `register_github.write()` and `closing._record_pr()`, both of which take it again.
- **Close needs nothing new after a move.** It retires a moved entry on issues through `_retire()`, closing as completed with `taken` set. A change's held `entries.md` is filed by close through whichever backend the base branch names.

### The command

`sdlc.py register --to github [--check] [--approved KEY]`, in `scripts/sdlc.py`. `--to` takes `github` alone. Its steps:

1. Resolve and refuse (R3) before taking the lock.
2. Read the register file from the base it will commit on. That is the local base branch in local mode, and the remote's base branch, as `_record_pr()` fetches it, in pr mode.
3. Read GitHub fresh (`register_github.fresh()`).
4. Build the edit set:
   - an entry not on GitHub → `file`;
   - an entry on GitHub word for word → `filed`, a no-op;
   - an entry on GitHub with other text that this move filed → `update`. Its `REGISTER_SENDS` key `move:<id>` says it filed it; any other entry on GitHub with other text is a clash (R3);
   - pr mode only: an id this move filed that the file no longer holds → `retire`.
5. Check that each `file` and `update` comment reads back through `view()` (R3).
6. Compute the key: a digest of the edits, their texts, the config text after the edit, the land mode and the subject.

With `--check` it stops there and prints R1's JSON.

Without `--check`, it compares the key (R4). It then runs `register_github.plan(..., landing=True)`, so a word-for-word entry is `skipped` on any clone, and then `write()`. `write()` gets a `keep_ids` flag under which `_renames()` returns a refusal instead of renaming (R8). Then comes the commit:

- **Local mode:** the command writes the config edit (R10), runs `git rm` on the register path, then commits those two paths alone, by literal pathspec, as `_setup_commit()` does. It holds the lock the whole time. On a refused commit it puts both paths back.
- **pr mode:** the command writes the same two paths in the checkout and hands over to `closing._RecordPr(home, cfg, "register", …)` with `paths` set to both. That makes the commit off the checkout, puts the files back, pushes `sdlc-register-<hex7>` and opens the pull request, exactly as for a setup refresh.
  - `_remake_record()` gets a `register` branch. It builds the tree from the newer tip: the tip's config with the same one-line edit, and the register path removed. This replaces `_replayed()`, whose three-way merge would conflict on any register edit.
  - Before making or remaking that commit, the command has already brought GitHub in line with that tip's file (step 4). GitHub itself refuses to merge a commit removing a file the base branch has since changed, so the merged commit's parent always holds the register that was synced.
  - `_record_text()` and `_record_uncounted()` get the register's wording.

The commit's subject, `Move the register to GitHub issues`, has no `File`, `Retire` or `Update` part, so `retired_entries()` and `INBOX_SUBJECTS`' readers don't take it as a register edit (R5).

### Other pieces

- **`leftover_register()`** keeps its rule (entries left in the base branch's file while on issues) and changes only its words (R13).
- **`seed_notes()`** gains the fallback to the local filed file on issues (R14). `notes_to_return()` is unchanged.
- **`register_github.py`** gains only `keep_ids` and the `move:<id>` record. Its docstring says both.
- **`register_file.py`** is read (`read(home, at)`) and not changed.
- **`skills/setup/`:**
  - `SKILL.md`'s Step 0 sends the argument `register` to a new side file, `register.md`. That file holds the check, the call after the yes and what to report. It holds no WAIT, as side files must.
  - Step 4 says that with `register`, the question is the check's `question`, `(yes / no)`, its preview is the check's `preview`, and with `refusals` there is no question.
  - The description and `argument-hint` name `register`.

### Edge cases

- **An open change building a seed:** the seed is filed like any other (resolved below), and close retires it on issues.
- **GitHub already holding entries the file doesn't**, from an earlier spell on issues: they are listed as `already` and left alone. Their ids can't clash, since `next_entry_ids()` counted GitHub's markers only while on issues, and the file's ids were counted from history.
- **An entry with an `Issue:` line** (intake) is moved with that line. `recorded_issues()` reads it as before. Folding a seed's holder into the issue it records is 2026-12-24-19's job.
- **A move abandoned after a stop** leaves the issues filed so far. Nothing reads them while the base branch says `file`. The report says so, and that a rerun finishes the move.

### Boundaries

- **Always:** every refusal comes before the first write. The command holds the lock from the fresh read to the commit, or to the handover in pr mode. It files under the entry's own id. It commits exactly two paths.
- **Asks first:** every run that writes needs the key of a question the person answered yes to, and a register that changed since asks again.
- **Never:**
  - posts a design note;
  - renames an entry;
  - pushes the base branch;
  - touches a change folder, an `entries.md` or a filed notes file;
  - rewrites history;
  - moves a register back from issues to the file;
  - changes what the retrospective reads of the register's past (2026-12-24-20).

## Contracts touched

- **Only the named steps push.** `_push_change()` keeps its callers. `_push_record()` and `_drop_record_branch()` now also push and delete a register move's own branch, because `RECORD_BRANCH_RE` widens to `sdlc-(?:retro-…|setup|register)-[0-9a-f]{7}`. **This is a policy edit:** `AGENTS.md` says those two act for "a retrospective's or a setup refresh's own branch alone", and that text changes with R16. The leases, never the base branch, and only behind the question that named them all hold as before.
- **`inbox-commit` is the only code that commits the register alone.** It still is. The move's commit holds the register file's removal together with the config, which is deliberate: the file and the setting never disagree on the base branch. **This is a policy edit:** `AGENTS.md`'s *The register* names the move as the one commit that removes the file (R16). `setup_writable()` still excludes every path under `work_rel()`. The move commits through its own command, never `setup-commit`.
- **Writes before a WAIT.** None is added. `--check` writes only `REGISTER_CACHE`, which is already one of the five state writes. Every issue is filed after the yes.
- **Trackers.** Core never calls `gh`. The move reaches GitHub only through `register_github` → `tracker()`, and the tracker gets dicts and reads nothing under `.sdlc/`.
- **Mechanism vs. policy, and `register_of()`.** The backend is still read from the base branch alone, so no change can switch its own. The move lands the switch on the base branch itself. The script now writes one line of `.sdlc/config.toml`, which it has never done before. The edit is exact and checked by parsing (R10), and the preview shows it, so a skill never hand-edits a key the script then trusts.
- **Narrow `allowed-tools`, one WAIT a writing skill.** Setup gains one `Bash(...)` rule, written as the side file runs it. Setup keeps exactly one WAIT heading. `register` stays out of `READ_ONLY` and `ALLOW_RULES`, since it files issues and commits.
- **`stamp_shipped`, frontmatter, `RETIRED_KEYS`, `setup.json` drift.** None is touched. No key is renamed or given a new meaning, and nothing in `defaults/` or `templates/` changes, so `sdlc.py record` isn't needed.
- **The scripts run on Windows.** The config edit and the `git rm` use `write_text(…, newline="\n")` with UTF-8, and git paths are compared `as_posix()`. R10's test is `portable`. The rest lean on the fake `gh`, as `tests/test_register_github.py` does.
- **Tiers and review depth.** This change alters how the register, a file the plugin writes, is removed, so it is Tier 2 whatever its size. It touches `scripts/closing.py`, `scripts/register_github.py` and `scripts/register_file.py`'s callers, so ship's deep review applies.

## Alternatives rejected

- **Moving through `inbox-commit`, one entry at a time.** Every entry would take a new id from `next-entry`, breaking every `After:`, `Groups:`, `idea:`, `fixes:` and `entries.md` reference. The file's removal and the config would also land in two commits that can disagree.
- **Committing first and filing after, or in pr mode filing only once the pull request merged.** Between the base branch saying `issues` and the filing, every reader would miss the entries. A close retiring a moved entry in that gap finds nothing on GitHub (`_retire()` returns quietly), and the filing then brings the entry back to life. Filing first leaves unread copies on GitHub at worst, and a rerun finishes the move.
- **The subtraction: no move at all, the issues backend reading the leftover file too.** That would be two registers forever. Every write would have to pick one, and `next_entry_ids()` and the retirements would follow both. Deleting the file in one approved commit is simpler underneath.
- **Moving a leftover file while the base branch already says `issues`.** The intent refuses that case. Setting the key back to `"file"` and running the move covers it with no second path in the code (R13). See the questions.
- **Remaking a proposed move by three-way merge, as setup's is.** Any register edit landing on the base branch would conflict with the removal and stall the move. Rebuilding from the tip can't conflict, because the sync has already brought GitHub level with that tip.
- **Refusing `inbox-commit` and close while a move is proposed.** Close must never be blocked by a pending configuration change. The rerun's sync covers edits made in that window instead.
- **Renaming a clashing id, as `write()`'s R9 does for a teammate's filing.** A renamed moved entry breaks the references the move exists to keep. Refusing costs one stop in a case that can't arise while the base branch says `file`.
- **Posting design notes with their entries, as a new entry's are.** The intent's constraint forbids posting a note unasked, and issues on a public repo are public. Reading the local file as a fallback keeps the notes in use with nothing posted.
- **Reading the repo's visibility from GitHub to word the warning.** A new tracker call for one sentence. Saying "everyone, if it is public" is true either way.
- **A skill of its own, or `/sdlc:idea`.** A new skill adds a description to every session and a WAIT to `AGENTS.md`'s list. `/sdlc:idea`'s job and its "not for" line are about filing one seed. See the questions for setup.

## Verification

- `./check.sh` is green: ruff, the format check, pytest and `claude plugin validate --strict`. In pytest, `tests/test_register_move.py`'s tests pass and `tests/test_register_github.py`, `tests/test_record_lifecycle.py`, `tests/test_skills.py`, `tests/test_modules.py` and `tests/test_feature_map.py` stay green. A collected count of zero is a failure.
- `uv run --group dev pytest tests/test_register_move.py tests/test_register_github.py tests/test_record_lifecycle.py -q -n auto --dist worksteal` shows every test passing and none skipped.
- `uv run --group dev pytest -q -m portable` passes, R10's test included.
- `uv run --script scripts/factory.py accept` runs the change's `checks.md` sections *Setup asks the move's question* and *The docs name the move*, each exiting 0 (it is ship's rerun of the same sections).
- `uv run --quiet --script scripts/sdlc.py vet` on this repo reports no new problem, since this repo's register stays a file.
- **The person's checks:**
  - One move against a real GitHub repo of their own, scratch and private: `/sdlc:setup register` there. Confirm that the issues read as R5 says, that `entries` then matches the old file, and that `status` names no leftover. It files real issues, so it is never a requirement's check.
  - The same with `[git] land = "pr"` through to the merge.
  - The setup skill's cases (`sdlc.py run-cases`), if a case is added for `register`, since each run is paid.

