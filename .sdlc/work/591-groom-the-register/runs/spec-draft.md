---
id: 591
slug: groom-the-register
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 591 — Groom the register against the code as it is now · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Tests named `tests/test_groom.py` are new. "The groom fixture" is a scratch repo built there. It has a register holding ideas, a bug and a nit. Their cited paths and names are touched, untouched or deleted by `Close` commits after each seed's filing commit. It has one open change that claims a seed.

1. **R1. The config key.** `[register] groom_after_changes` defaults to `10`, and `0` turns the nudge off. It is read from the base branch's config, as `backend` is (`base_config()`), and `config` prints it under `register`. A value that isn't a whole number ≥ 0 is a config problem, as for the other integer keys. Check: `test_groom_after_changes_defaults_and_refuses_a_bad_value` in `tests/test_groom.py` fails if the default changes, a negative value passes, or a change's own config is read instead of the base branch's.
2. **R2. What a seed cites.** `cited_code(entry)` returns `paths` and `names`, each with no duplicates. A path is each value on the entry's `Paths:` line, plus each backticked token with no space and no `://` that holds a `/` or ends in a `.<ext>`. A name is each backticked identifier followed by `()`, and a dotted one (`mod.fn()`) gives its last part. Fenced lines are skipped, as `parse_entries()` skips them. Check: `test_cited_code_reads_every_shape`, built from entries in several shapes: a `Paths:` list, a path inside prose, a URL, `fn()`, `mod.fn()`, a fenced example, and a name with no `()`, which isn't read. It fails on any extra or missing item.
3. **R3. The last groom.** `last_groom(home, trunk)` gives the newest commit on the base branch's first-parent line that carries an `Sdlc-Groomed:` trailer line. With the register on GitHub issues, it gives `GROOM_RECORD`'s commit instead, and only while that commit is an ancestor of the base branch. Otherwise it gives None. Check: `test_last_groom_on_each_backend`, which fails if a commit that only mentions the word in its prose counts, or if a record whose commit is gone from the base branch is still used.
4. **R4. Each seed's baseline.** The baseline is the newest of three commits. First, the last first-parent commit before the day in the seed's id: changes landed on its filing day count as after it, so the reading errs towards rereading a seed. Second, on the file backend, the newest register commit whose subject has a `File` or `Update` part naming the seed. Third, the last groom. Check: `test_a_seed_is_read_from_its_newest_baseline`, one fixture seed for each of the three cases. It fails if a seed reworded after its filing is counted against changes from before the rewording.
5. **R5. The facts command.** `sdlc.py groom` prints one JSON object. For each open entry it gives:
   - `id`, `kind`, `title`, `age_days`;
   - `baseline`: `sha`, `date`, and `from`, one of `filed`, `updated` or `groomed`;
   - `cites`, as R2 reads it;
   - `changes`: each change closed since the baseline that touched a cited path, or a file holding a cited name, with those paths;
   - `names_touched`: each cited name on a `+` or `-` line or in a hunk header of the diff from the baseline to the base branch;
   - `gone`: each cited path and name the base branch no longer holds;
   - `named_by`: each change closed since the baseline whose intent names the seed's id;
   - `taken_by`: the open change claiming the entry, by `_open_claims()` or `_nit_claims()`, or null;
   - `moved`: true when any of `changes`, `names_touched`, `gone` or `named_by` holds something.

   At the top level it gives `last_groom`, `due` (R8's reading), `factory`, and `shared`, which lists each cited path two or more open seeds cite, with their ids. Paths are read with `core.quotePath=false` and compared as POSIX. Check: `test_groom_reports_what_moved` on the groom fixture, a cited path with a non-ASCII name included. It fails on a wrong `moved`, a change counted from before the baseline, or a non-ASCII path read as untouched.
6. **R6. It writes nothing.** `sdlc.py groom` changes no file, index, ref or git common-dir file on the file backend. On the issues backend it writes nothing beyond the reading cache `REGISTER_CACHE` that every reader already writes. It is in `READ_ONLY` and `ALLOW_RULES`, and the rule is in `.claude/settings.json` and in both fixture settings copies. Check: `test_groom_writes_nothing` (tree, index, refs and common dir compared before and after), `test_the_allowlist_covers_only_subcommands_that_read` in `tests/test_readiness.py` with `groom` added to its readers, and `test_every_settings_copy_holds_every_rule` in `tests/test_evals.py`.
7. **R7. Groups as commands.** `sdlc.py groom --group "<id> <id>"`, which may be repeated, adds `groups`. Each group gives its ids and the command `seed_command()` names for them, which is the command status would name. An id the register doesn't hold is refused, naming it, with exit 1. Check: `test_groom_names_each_groups_command`, with the factory enabled and with it off. It fails if the command differs from what `seed_command()` gives for the same rows.
8. **R8. When a groom is due.** `groom_due(home, cfg)` says due, with a `why`, only when all three hold:
   - `groom_after_changes` is more than 0;
   - the `Close` commits since the last groom number at least `groom_after_changes`. With no groom yet, the count starts at the day of the oldest open seed's id, so changes before it don't count. `Drop` records never count;
   - at least one open seed no open change claims has a cited path a commit after its baseline touched, or a cited path or name the base branch no longer holds.

   Check: `test_groom_due_rule` in `tests/test_groom.py`. It covers below the threshold, at it with no seed moved, at it with one moved, a seed moved but claimed, a new host whose changes all predate its seeds, a dropped change, and `0`. It fails if any of them gives the wrong answer.
9. **R9. Status's reading stays cheap.** `groom_due()` makes the same number of git calls for 2 seeds and 20 changes as for 30 seeds and 40 changes. It makes no call past the count once the count is below the threshold, and it never reads a diff's content. Check: `test_groom_due_costs_the_same_for_any_register`, which counts `sdlc._git` calls.
10. **R10. The status line.** Status prints `■ Groom due: <why>  /sdlc:idea --groom` in its nudge block, right after the `Retro due` (or `Retro:`) line, and only when R8 says due. It is never a problem: `vet --strict` exits as it did. Check: `test_status_says_groom_due` on the groom fixture, due and not due. It fails if the line shows when the groom isn't due, is missing when it is, or adds a problem.
11. **R11. Status never points at nothing.** Each seed R8 reads as moved is `moved` in R5's report. Check: `test_status_moved_is_within_groom_moved` on the groom fixture.
12. **R12. The groom's commit.** `inbox-commit --groomed` adds the trailer `Sdlc-Groomed: open=<entries before> updated=<n> retired=<n>` and a `Groom register` part to the subject (`GROOM_SUBJECT`, beside `TRIAGE_SUBJECT`). `INBOX_SUBJECTS` is unchanged. `--groomed` without `--from` may run from any checkout. It records the groom alone as an empty commit in the main checkout. It refuses, writing nothing, when the main checkout has anything uncommitted or isn't on the base branch. Check: `test_inbox_commit_records_a_groom`, with edits and with none, from the main checkout and from a worktree. It fails on a missing trailer, a wrong count, or a commit made over a dirty main checkout.
13. **R13. What a groom may not change.** Under `--groomed`, `inbox-commit` refuses three edits, naming each, before anything is written: an `Update` of an entry an open change claims (`_open_claims()` or `_nit_claims()`), an `Update` of a `[bug]` or a `[nit]`, and an `Update` that changes an entry's kind tag. Its existing refusals for a claimed retirement, and for a reason that isn't one of the entry's kind's `RETIRE_REASONS`, still hold. Check: `test_a_groom_never_changes_what_it_must_leave`, one case each. It fails if any of them commits.
14. **R14. On GitHub issues.** `inbox-commit --groomed` makes its edits through `register_github` as now. Once every write is done, it writes `GROOM_RECORD` (`sdlc-groomed.json` in the git common dir), holding the base branch's commit and the time. With no edits it writes only the record, and a refused run or a GitHub failure writes none. Check: `test_a_groom_on_issues_is_recorded`, with the fake `gh` the register tests use. It fails if a refused run leaves a record, or if `last_groom()` doesn't read it.
15. **R15. History reads it right.** Retro's `_commands_commit()` counts a subject with a `Groom register` part as the plugin's own, so it never counts as a workaround. `closed_changes()` never counts a groom commit as a change. Check: `test_a_groom_commit_is_the_plugins` in `tests/test_retro.py`, and an assertion in `test_groom_due_rule` that a groom commit adds nothing to the count.
16. **R16. The feature map.** `docs/FEATURES.md` gets an entry for `Sdlc-Groomed`. Check: the existing `test_every_fixed_term_has_an_entry` (`tests/test_feature_map.py`) fails without it, and `test_docs_spell_each_constant_as_the_code_does` fails on a misspelled `GROOM_RECORD` or `GROOM_SUBJECT`.
17. **R17. The skill takes `--groom`.**
    - `/sdlc:idea`'s `argument-hint` and description name `--groom`, and its description still says when not to use it.
    - Under *What the argument is*, `--groom` alone is read before an entry's id.
    - A Step 2 bullet names `groom.md`, beside `SKILL.md`, read only when `--groom` is given.
    - `allowed-tools` gains `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groom *)`.
    - `--retag` stays out of `SKILL.md`.

    Check: a new `test_idea_takes_groom` in `tests/test_skills.py`, the pinned list in its allowed-tools test, and the existing `test_retag_is_a_flag_on_bug_alone`.
18. **R18. One question approves it all.** Step 4 still holds the one `WAIT` heading and asks the groom's question literally. On the file backend: `Make these <n> edits to .sdlc/work/inbox.md and commit them as "<subject>" with an Sdlc-Groomed: trailer? (yes / edit a row / no)`, or, with nothing to change, `Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / no)`. On issues: `Make these <n> edits on the register's issues and record the groom? (yes / edit a row / no)`. Each yes option's `preview` holds the groom's table, each entry as it becomes, each retirement with its reason, and that a retired seed's design notes go with it. Check: `test_idea_groom_asks_one_question` in `tests/test_skills.py`. The existing `test_every_wait_asks_in_a_dialog` and `test_every_wait_names_its_preview` still pass.
19. **R19. The pass itself.** `skills/idea/groom.md` holds no frontmatter, no WAIT, no commit and no `sdlc.py ship`, which the existing side-file tests in `tests/test_skills.py` check. It also holds these steps:
    - it runs `groom` first;
    - it reads against the code only the seeds the report marks `moved`, through Explore agents sent in one message;
    - it proposes `keep`, `reword` (ideas alone), `retire` with the kind's reason, or `retag`, which it hands to `/sdlc:bug --retag <id> <tag>`;
    - it names each claimed seed and leaves it;
    - it gets each build group's command from `groom --group`, and stores a group only as an `After:` line where one seed must wait for another.

    Check: `checks.md` section *The groom pass says its steps*.
20. **R20. Status's picks.** `skills/status/SKILL.md`'s order of picks gains `Groom due — /sdlc:idea --groom` right after `Retro due`, and "one step for each item under picks 1 to 8" becomes "1 to 9". Check: `checks.md` section *Status picks Groom due after Retro due*.
21. **R21. The docs.**
    - `docs/REFERENCE.md` gets the config line for `groom_after_changes`, the `groom` command, the `■ Groom due` line, `GROOM_RECORD`, and `Sdlc-Groomed:` beside `Sdlc-Retired:`.
    - `docs/PROCESS.md` puts `/sdlc:idea --groom` on the process map.
    - `README.md` gets one line beside *Retrospectives*.

    Check: `checks.md` section *The docs name the groom*.
22. **R22. A stop case.** `evals/idea-groom/` is a stop case: on a fixture whose register holds a moved seed, `/sdlc:idea --groom` asks `config`, runs `groom`, and ends at its question, with every never-write grader kept. Check: `idea-groom` is added to `STOP_CASES`. `test_every_fixture_passes_check` and `test_a_stop_case_keeps_every_never_write_grader` in `tests/test_evals.py` fail on a broken fixture or a dropped grader.

## Design

**What was checked in the code before designing.**
- `inbox-commit` (`cmd_inbox_commit()`, `_inbox_commit()`) is the only writer of the register, through `register_of()`'s backend.
- It already refuses retiring a claimed entry (`_open_claims()`, `_nit_claims()`) and a reason outside the kind's `RETIRE_REASONS`, and it writes `Sdlc-Retired:` for a bug.
- An edit file takes `Retire`, `Set` (only `Priority`, `Theme`, `Issue`) and `Update` lines (`edit_file()`), so a reword or an added `After:` line is an `Update`.
- `/sdlc:bug` owns retags, and `test_retag_is_a_flag_on_bug_alone` keeps `--retag` out of `/sdlc:idea`. Turning an idea into a bug needs a `Severity:` the person picks, never the model.
- `/sdlc:bug` has no reword.
- Status's nudges print after *Next up*, in one block (`print_status()`). `retro_due()` is the model for a due reading bounded by a trailer-marked commit (`last_retrospective()`).
- `closed_changes()` walks `Close` commits alone, so register commits and `Drop` records never count.
- A seed's id holds its filing date (`ENTRY_ID_RE`), on both backends. That is what lets the issues register, which commits nothing, share the reading.
- `seed_command()` is the one place the build command for a group of seeds is worded.
- Retro's `_commands_commit()` tells the plugin's commits from hand commits by subject.

**The reading, in `sdlc.py`.** Three functions are shared by `groom` and status:
- `cited_code()` (R2) reads an entry's text.
- `last_groom()` (R3) finds the boundary: on the file backend, `git log --first-parent -1 --grep=^Sdlc-Groomed:` on the base branch; on issues, the record.
- `seed_baselines()` (R4) takes one `git log --first-parent --format=%H%x00%cs%x00%s` over the base branch from the oldest seed's day, and returns each seed's baseline commit.

Status's `groom_due()` (R8) works in a fixed number of calls:
1. It counts `Close` commits in the window with `closed_changes(read=False)`, and stops there below the threshold.
2. One `git -c core.quotePath=false log --first-parent --name-only` from the earliest baseline gives each commit's paths, so a seed has moved when a commit after its baseline touched one of its cited paths.
3. One `git ls-tree -r --name-only` and one `git grep -w -F -o -e <name>…` on the base branch say which cited paths and names are gone.

It never reads a diff's content, which keeps status cheap (R9). `groom` (R5) adds what only the pass needs:
- `git grep -l` for the files holding each cited name;
- one `git diff -U0` per distinct baseline, limited to the files holding cited names, for `names_touched`;
- each closed change's intent, read as `closed_changes()` reads it, for `named_by`.

Each commit is put under the `Close` commit that follows it on the first-parent line, so `changes` names landed changes, not commits. Status's reading is a subset of `groom`'s (R11), so status never says a groom is due when the pass would find nothing to read.

**The record of a groom.**
- **File backend:** the `Sdlc-Groomed:` trailer on the groom's own `inbox-commit`. A groom that changes nothing is an empty commit (R12): the window has to move, or status would keep saying the groom is due.
- **Issues backend:** `GROOM_RECORD` in the git common dir, as `REGISTER_SENDS` is kept there, written only after the yes and after every GitHub write (R14). Only that clone reads it. A clone that hasn't groomed counts from its oldest open seed, which can only nudge too often, never too late.

**The pass, in `/sdlc:idea --groom`.** `SKILL.md` gains one line in the argument order, one Step 2 bullet naming `groom.md`, the questions in Step 4, and the edit file in Step 5. `groom.md` holds the steps:
1. Run `groom`.
2. Read each `moved` seed against the code with Explore agents, all in one message (the skill already grants `Agent(Explore)`). Each agent gets the seed, its facts and the paths to start from.
3. Propose one row per moved seed: `keep`, `reword` (an idea alone: names and lines that moved, what a landed change already did), `retire` (its kind's reason: an idea's `superseded`/`duplicate`/`declined`, a nit's `stale`/`duplicate`/`wontfix`, a bug's own words), or `retag`. A retag is shown and handed to `/sdlc:bug --retag <id> <tag>` in the report, never written. A seed with `taken_by` is named and left.
4. Propose build groups from `shared` and the agents' reading of what each seed would touch, as the autopilot planner orders by shared files. `groom --group` gives each group's command, and a group is written only as an `After:` line where one seed must wait for another.

The questions in Step 4 and the edit file and `inbox-commit --from <file> --groomed` in Step 5 stay in `SKILL.md`, since a side file holds no WAIT and no commit. Every edit goes in one edit file and one commit, and a groom that changes nothing runs `inbox-commit --groomed` alone. The script refuses what R13 forbids, so the side file only has to say it once.

**Why a prescription is added.** Judging whether a seed still holds, and rewording it, is a model's work: no script can tell that a landed change did half of an idea. The facts command is the tool that keeps that judgment narrow (O5: it reads only the seeds that moved), and the refusals in R13 are the guards. The side file is read only when `--groom` is given, so a plain `/sdlc:idea` reads no more than it does now (O7).

**Edge cases.**
- A seed that cites no code never moves. It is listed with empty `cites`, and the pass reads only its title, for duplicates and groups.
- A seed filed after the last groom is read from its own filing.
- A retired seed's design notes are removed by `inbox-commit`, as they are today, and its preview says so. A reworded seed's notes are left as they are.
- A register that can't be read gives `groom` exit 1 and status no line.

**Boundaries.**
- *Always:* one question, one commit (or one set of GitHub writes) through `inbox-commit`, and the trailer or the record.
- *Asks first:* every reword, retirement, `After:` line, and the groom record itself.
- *Never:* opens a change, edits an intent, a spec or code, retags, rewords a bug or a nit, touches a claimed entry, or pushes. Status never runs the pass.

## Contracts touched

- **A skill's WAIT step** (process doc: always Tier 2). `/sdlc:idea` keeps exactly one `WAIT` heading. The groom's questions join Step 4 in its dialog form, with the preview on each yes and 2–4 answers. Nothing is written before the yes: `groom` is read-only (R6) and `groom.md` holds no write.
- **`inbox-commit` is the only code that commits the register, on the base branch in the main checkout.** The groom commits only through it, from any checkout, and never on a change's branch. `--groomed` alone stays inside the same refusals: main checkout clean and on the base branch.
- **`INBOX_SUBJECTS`.** Unchanged. `GROOM_SUBJECT` sits beside `TRIAGE_SUBJECT`, and retro's `_commands_commit()` reads it (R15), so a groom is never counted as a hand commit.
- **`Sdlc-*` trailers: extend, never redefine.** `Sdlc-Groomed:` is a new key holding numbers only, on register commits alone. `Close` commits never carry it, so `closed_changes()` and `metrics.parse_trailers()` read close commits as they do now.
- **Narrow `allowed-tools`.** One new rule, written exactly as `groom.md` runs the command. The side file's bash blocks are covered by `SKILL.md`'s rules, as the policy says.
- **`READ_ONLY` / `ALLOW_RULES`.** `groom` joins them as a reader. Every host's `readiness` will then report one read-only rule missing until setup writes it. That nudge is the usual result of an additive reader, as it was for `groups` and `tune`, not a breaking change. `.claude/settings.json` is in `[review] sensitive`, so this change gets the deep review.
- **`READS_CONFIG`.** No skill reads the new key: status's line comes from the script, so the list is unchanged.
- **The register's backend (`register_of()`).** `groom` reads through it. On issues, `GROOM_RECORD` is state in the git common dir, like `REGISTER_SENDS`. It is written only behind the yes, so it adds nothing to the policy doc's lists of writes made before or without a WAIT. The tracker still never reads `.sdlc/`.
- **Status never opens the register.** The model in `/sdlc:status` reads nothing new. The script's `groom_due()` reads entries through `inbox_entries()`, as `next_up()` already does.
- **Nothing public names a project.** Test data uses neutral seeds and paths.
- **The scripts run on Windows.** Git's path output is read with `core.quotePath=false` and compared as POSIX (R5), and any new `subprocess.run` passes `encoding="utf-8"`.

No invariant needs to change.

## Alternatives rejected

- **A skill of its own, `/sdlc:groom`.** Turned down by the person. It adds a description to every session (O7), while `/sdlc:idea` already owns every register edit and has a batch pass behind one approval (`--themes`).
- **The pass inside status.** Status is read-only and token-budgeted, and never opens the register.
- **The nudge in the factory's orienting prompt.** It already relays status, and a computed fact beats prose asking the model to notice.
- **`Groom due` above *Next up*, as the intent recommends.** Every other `■ … due` line is in the nudge block after *Next up*. Putting this one above the board would split the nudges and push the changes in flight down the page. It is printed after `Retro due` and picked after it, which keeps the recommended order of picks.
- **Seed age as the rule.** An old seed whose code hasn't moved is still accurate. Age alone would nudge a quiet repo for nothing, and miss a young seed a busy week has already overtaken.
- **An agent reading every seed, with no facts command.** That costs one agent per seed on every groom (O5), most of it on seeds nothing touched.
- **A new core agent, `sdlc:groomer`.** Explore agents already do this read-only lookup, and the skill grants them. A new agent prompt is more harness (O7).
- **A skeptic pass that argues each retirement,** as the hand sweep did for two seeds. The one approval already shows each retirement and its reason to the person, and a second agent per retirement costs more than it saves.
- **Writing retags in the groom's commit.** `--retag` is `/sdlc:bug`'s alone, which a test pins, and an idea that becomes a bug needs a severity the person picks. The groom shows the retag and names the command.
- **Rewording a bug or a nit.** `/sdlc:bug` has no reword, and a nit's lines are the review's. The groom retires either with its kind's reason, or names it.
- **Storing build groups in the register (a `Group:` line).** Groups go stale as fast as the seeds do, and status already groups by theme. Only `After:`, which status reads to hold a seed back, is worth storing.
- **A per-name `git log -G` for status.** One call per name puts status's cost in proportion to the register. The diff reading stays in `groom`.
- **A commit on the base branch to record a groom on GitHub issues.** The issues register commits nothing (558), and its base branch may take only pull requests.
- **The subtraction: have seeds cite no code, so nothing goes stale.** The citations are what make a seed buildable unseen by the factory and autopilot (O6). Dropping them would trade a groom for a worse first round on every build.
- **The subtraction: retire seeds by script past an age.** Whether a seed is done, superseded or still true is a judgment, and retiring is the person's yes.

## Verification

Run unattended:

```bash
./check.sh
uv run --group dev pytest -q tests/test_groom.py tests/test_skills.py tests/test_readiness.py tests/test_evals.py tests/test_feature_map.py tests/test_retro.py -k "groom or allowlist or settings_copy or fixed_term or spell or commands_commit or stop_case or fixture"
uv run --quiet --script scripts/sdlc.py groom | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["due"], sum(s["moved"] for s in d["seeds"]), len(d["seeds"]))'
uv run --quiet --script scripts/sdlc.py status
git status --porcelain
```

Healthy output:
- `./check.sh` ends green, ruff, the format check, pytest and `claude plugin validate --strict` included.
- The selected tests pass, with none collected-but-skipped.
- `groom` prints JSON with one row for each open entry in this repo's register, and `git status --porcelain` stays empty after it.
- `status` shows `■ Groom due: … /sdlc:idea --groom` only when the JSON's `due` is true. Its *Problems* count is the same as before the change.

The person's, not a requirement's check:
- `sdlc.py run-cases` for the `idea`, `idea-grill` and new `idea-groom` cases. Each is a paid model call.
- One live `/sdlc:idea --groom` on this repo's register, to see the table, the agents' readings and the question, then `no`. A `yes` writes a real `Groom register` commit on `main`, and is the person's to give.

