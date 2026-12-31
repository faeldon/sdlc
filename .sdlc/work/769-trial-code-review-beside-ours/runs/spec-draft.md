---
id: 769
slug: trial-code-review-beside-ours
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 769 — Trial /code-review beside our code reviewer on Opus, and measure which to keep · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Unless another file is named, every test below is in `tests/test_trial.py`. Each one uses a fake `claude`, as the factory's tests already do, so none of them is a paid run. The fixtures for `/code-review`'s replies come from the five replies the backtest kept. They sit in the main checkout's ignored `.sdlc/reports/code-review-replies/`: `two-findings.md`, `nothing-found.md`, `second-look-unfinished.md`, `second-look-added.md` and `with-security-count.md`. The builder copies them into `tests/fixtures/code-review/` and neutralises any change number or name in their failure scenarios, so that `tests/test_nothing_local.py` passes on them. This trial needs no reply recorded first and no paid run before the build.

R1. `[trial]` in `.sdlc/factory.toml` has one key: `code-review = true|false`. It is read only from the base branch's file (`_base_factory()`), so a change's own file can't turn the trial on. A value that isn't a boolean gives a warning and leaves the trial off. When this checkout sets it differently from the base, `config` warns that the setting applies once it lands, as `_base_panel()` warns for `reviewers`. `test_the_trial_is_read_from_the_base_branch_alone` fails if a change's own `[trial]` takes a round in, or if the warning is missing.

R2. With `[trial]` unset or false, nothing the factory prints or writes changes:
- `config`, `start`, `verdicts` and `agent` print no `trial` key;
- no `runs/trial.md`, `runs/trial-reply.md` or `runs/trial.diff` is written;
- `max_runs`, `models_at`, `efforts_at` and every session's argv are as today;
- `run_digest()` equals the digest of the same run with no `[trial]` table.

`test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes` compares each of these against a run with no `[trial]` table.

R3. A change is taken in or left out once, in the vouched record `runs/trial.md`, which holds `TAKEN: <identity>` or `LEFT: <why>`.
- **Who writes it:** whichever comes first of `verdicts --record` naming round 1's `review` and an `agent --task review` call for round 1. That call writes it, under the records ledger's lock, before it starts a session. Neither writes it again.
- **When a change is taken:** only when all of these hold: the trial is on; the change's round 1 is reviewed at the full depth; the run isn't autopilot's (`autopilot_running()`); counted changes plus taken-but-unsettled ones are fewer than `TRIAL_CHANGES` (30); and the trial's spend (R14) is under `TRIAL_SPEND` ($150).
- **Why it is left:** otherwise the why is `light`, `autopilot`, `ended: 30 counted` or `ended: $150 spent`.
- **What never writes it or is never taken:** a plain `verdicts` writes nothing. A round numbered above 1 is never taken, and that includes a restart's or an upgrade's first round. A change past round 1 when the trial turns on gets no record.

Every later reading follows the record and never decides again. `test_a_change_is_taken_in_once_and_left_out_for_each_reason` covers each why, both writers racing, and a restart's round.

R4. In a taken round, our code reviewer and the round's arbiter start on `opus` at `medium` effort (`TRIAL_MODELS`, `TRIAL_EFFORT`), whatever `[models]` and `[effort]` say. That includes the arbiter's mend or reask in that round, which resumes or starts from that row.
- **What keeps today's model and effort:** every other reviewer, every later round, every landing round and every patch round, as `run_model()` and `effort_for()` give them.
- **At `start`, while the trial is on and not ended:** the build question names the trial (round 1 may also run `/code-review`, with ours and the arbiter on Opus there); `max_runs` is two higher, for one `/code-review` and its one retry; and `run_digest()` hashes a `trial` field, added only then, as `round_check` is.
- **Once the trial has ended:** `start` is as today.

`test_a_trial_round_moves_only_ours_and_the_arbiter_to_opus` fails if round 2, a landing round, a patch round or another reviewer changes model.

R5. Neither trial reviewer is given the other's findings.
- **Order:** in a taken round, `verdicts` names `code-review` in `missing` only once `reviews/round-1/code.md` is filed, and only while the trial record isn't settled (R9, R10). The round isn't `complete`, and so goes to no arbiter, until the record is settled.
- **Prompts:** our code reviewer's prompt doesn't name the trial.
- **The scratch:** the scratch `/code-review` runs in (R6) holds none of the change folder's `reviews/` and none of the trial's files.

`test_neither_trial_reviewer_is_given_the_other` checks four things: `code-review` isn't in `missing` before `code.md` exists; the round isn't complete while the record is unsettled; the scratch holds no `reviews/`; and our reviewer's prompt holds no `code-review`.

R6. `agent <NNN> --task review --role code-review` runs `/code-review` the way the backtest ran it. It starts one session through `_claude()`:
- `claude -p "/code-review medium"`;
- `--model opus` and `--effort medium`;
- `--permission-mode`, the base branch's `mode`;
- `--permission-prompts none`, `--setting-sources project` and `--strict-mcp-config`;
- `--disallowedTools` naming `Edit`, `Write`, `NotebookEdit`, `Bash(git commit:*)`, `Bash(git push:*)` and `Bash(gh:*)`;
- the stream flags every session has.

The session's working directory is a scratch. Its config and machine share are read from the change's worktree.
- **How the scratch is made:** a `git clone --local --no-checkout` under the system temp dir, with `origin` removed. It is detached at the change's `HEAD`, with the base branch as a local branch at its tip. The change's uncommitted work, as `worktree_tree()` holds it, is laid on as uncommitted changes, without the change folder's `reviews/` and the trial's files.
- **How it is held and removed:** the session holds its weight for its whole life (`agent_hold(..., whole=True)`), so no `command-run` wrapper reads the scratch as a checkout. The scratch is removed when the call ends, on Windows too.
- **What must not change:** `git worktree list` and the host's index.
- **When the role is refused:** for any task but `review`, or for a round that isn't taken and unsettled.

`test_code_review_runs_in_a_scratch_that_leaves_nothing_behind` checks the argv, the working directory, the scratch's contents, its removal, the worktree list and each refusal.

R7. A write by `/code-review` where it runs is a failed attempt, never a stop. The scratch's `HEAD` and `worktree_tree()` are compared before and after the session, and any difference fails the attempt (R9). The change's own worktree is watched as every session of a role that may not edit is watched (`session_moves()`, 747), and `HEAD` by the loop's existing check. A move there is the existing stop, with its `runs/moved.<session>.md` and its UNDO lines. The trial adds no other stop. `test_a_code_review_that_writes_fails_and_one_that_reaches_the_change_stops` covers the scratch case and the worktree case.

R8. `trial.read_code_review()` turns a reply into one-line findings, `path:line: text`. The text joins an item's lines, its `Fix:` and its `Failure scenario:` included. The item's leading `Security` or `Ungraded` tag is stripped from the text, and a security tag is kept apart for the record.
- **Where the count line may be:** anywhere before the first item, since one recorded reply opens with a sentence first.
- **Zero findings:** only the whole reply `No important findings.` gives zero.
- **Failed attempts, never zero findings:**
  - a reply opening `Second look didn't finish`, or whose count says `ungraded`;
  - a count that doesn't equal the items read;
  - an item with no `path:line`;
  - a reply with no count line;
  - any other shape.

`test_each_recorded_code_review_reply_reads_and_an_unreadable_one_fails` has one case per fixture, one case with ten or more items (their indent is four spaces), and garbled replies.

R9. A failed attempt is retried once, in the same `agent` call. The attempt fails on any of these: a non-zero exit, a timeout, an unreadable reply (R8) or a changed scratch (R7). After a second failure, the record holds `FAILED: <why>` for each attempt, then `UNCOUNTED`. A person's `stop` of the session gives `UNCOUNTED: stopped by the person`, with no retry and no `runs/stopped-by-person.md`. Either way, the round goes on without `/code-review`, and `agent` exits 0 with `trial` naming why. No mend, reask or stop follows. The round's arbiter still runs on Opus, since the record said `TAKEN`, but it marks nothing (R12). `test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change` covers each way it can fail.

R10. A readable reply is filed:
- in `runs/trial-reply.md`, through the same passes every reply goes through (`_placeholders()`, `_own_folder()`, `_host_redacted()`), with the scratch's path replaced as the worktree's is;
- in the record, as `FILED`, with the reply's findings as `FINDING:` lines (the security flag kept), `VERSION:` (the running `claude`'s, `_claude_version()`) and `HEAD:` (the round's commit);
- as `runs/trial.diff`: round 1's code from that `HEAD` as `worktree_tree()` holds it, landable paths alone, so that the code each finding was raised on can be rebuilt from history.

Every cost row of a taken round's code reviewer, `/code-review` and arbiter, their mends and reasks included, carries `"trial": <identity>`. `/code-review`'s row has role `code-review`. `test_a_read_code_review_is_filed_with_its_version_head_and_diff` checks each.

R11. In a taken round, `read_rounds()` adds the record's findings to `code`'s changes.
- **Pooling:** a text identical to one of ours is listed once, with both as sources. `code`'s verdict reads `CHANGES` when any finding exists. The round's `code` changes are sorted by their `path:line` lead, then by text, so a `C<n>` id says nothing of who raised it.
- **The arbiter's prompt:** it lists every change as `code`.
- **The arbiter's session:** it starts with `--disallowedTools` naming `Read`, `Grep` and `Glob` on `reviews/round-1/code.md`, `runs/trial.md` and `runs/trial-reply.md`.

`test_the_arbiter_is_not_told_who_raised_what` fails if the prompt holds `code-review` or `trial`, if the order follows the source, or if a deny rule is missing.

R12. In a taken round whose record is `FILED`, every `code` answer carries a mark straight after its id:
- `- KEPT: code: C<n>: important: …`;
- `- DROPPED: code: C<n>: minor|false|spec: … — why`;
- `- DROPPED: code: C<n>: same C<k>: … — why`, where `C<k>` is a `code` id that is not itself joined to another.

`spec` means true, but against the spec or a recorded answer. Marks are read in `run_records.py` (`trial_marks()`). With the round's trial reading given, `read_verified()` adds each missing or wrong mark to its problems, so the arbiter's existing mend takes it, and the mend's words show the mark shape. A wrong mark includes `KEPT` with any mark but `important`, and a `same` chain. Other roles' answers, and every round that isn't taken or filed, read as today, marked or not. `test_each_mark_reads_and_a_wrong_one_is_mended` covers each mark, each refusal and a round that isn't a trial round.

R13. Each mark has one effect:
- `important` goes to rework, as `KEPT` does today;
- `carry` writes each `minor` and `spec` drop of a taken round to `notes.md` once, a `spec` one worded as true but against the spec, with the arbiter's why;
- `false` and `same` are only dropped.

All of them stay readable at the landing as dropped changes are today, and `findings.md` files them as today. `test_minor_and_spec_findings_reach_notes_and_never_rework` checks `carry`, the rework prompt and the landing's dropped list.

R14. The count and the spend are read from records, never kept by hand.
- **Counted:** a change counts once its taken round's arbiter answer reads with every mark.
- **Where records are read:** landed changes at their own commit, the `Close` commit's parent (`closes()`, as `autopilot.landed_usd()` reads it), taken as committed. Open changes in their worktrees (`_all_checkouts()`), each record only while the ledger vouches for it.
- **What never counts:** a change at `stage: dropped`.
- **The spend:** read through `run_records.parse_costs()`, the sum of the cost rows tagged with the current identity, across landed and open changes, counted, failed and in flight. Once a dropped change's folder is gone, its spend can't be read; the report says how many such changes it can't read.
- **The end:** once 30 changes count, or the spend reaches $150, every later take-in leaves the change `ended` (R3).

`test_the_trial_ends_by_itself_at_30_counted_or_150_dollars` covers both limits, in-flight changes holding places, and a dropped change.

R15. The trial's identity is the hash of `TRIAL_CHANGES`, `TRIAL_SPEND`, `TRIAL_KEEP_AT` (5), `TRIAL_SAMPLE` (40), `TRIAL_DISAGREE` (8 of 40), `TRIAL_MODELS`, `TRIAL_EFFORT` and `/code-review`'s invocation (R6). A record or cost row with another identity is never counted or summed, and the report shows such records as earlier trials. A change in the `claude` version restarts nothing (R16 shows it). `test_changing_the_rule_or_a_model_starts_the_count_again` checks this.

R16. `factory.py trial` reads and writes nothing. For `code` and `code-review` it prints:
- the important problems each alone found, and those both found, where identical text or a `same` join makes a finding both reviewers' (`spec` drops are never false);
- each reviewer's `false`, `minor` and `spec` marks;
- each reviewer's sessions' cost and wall time;
- the rework each reviewer caused: its findings sent to the builder, and its share of round 1's rework sessions' cost, split by kept finding, with one both found split in half.

It also prints:
- the counted changes out of 30, and the spend out of $150;
- the left and failed changes, by why;
- each `claude` version seen, with the first change it ran on;
- the counts of earlier identities;
- the bugs filed so far against counted changes, from `Sdlc-Fixes` and the register as `escapes` reads them, never part of the result.

It prints as text, and as JSON with `--json`. `test_the_report_counts_each_reviewer_from_history_and_open_folders` builds the report from a scratch repo's landed and open changes. `trial` is in `HELP_ORDER`.

R17. The report gives a result only once 30 changes count. It keeps each reviewer that alone found at least 5 important problems (`keep both`, `keep code`, `keep code-review`). If neither reviewer did, it keeps the cheaper one by mean cost per counted change. A trial that ended on spend prints `stopped short: no result`, and a trial still running prints no result. Every result is printed with two reminders: it needs the blind sample (R18) judged first, and more than 8 of 40 disagreements with the arbiter mean it can't be used yet. `test_the_result_follows_the_rule_and_a_short_trial_gives_none` covers each branch and the reminder.

R18. `factory.py trial --sample` prints a sample of up to 40 `code` findings of counted rounds, half kept and half dropped where there are enough. The draw uses a seed taken from the identity, so it is the same each time.
- **What each finding shows:** an id (`S1`…), the change, its commit, the `HEAD` and `runs/trial.diff` to rebuild round 1's code from, and the round's other `code` findings, so joins can be judged.
- **What it never shows:** who raised a finding, or how it was marked.

`--sample` runs nothing and writes nothing. `test_the_sample_is_blind_and_stable` fails if a sampled entry holds a source or a mark, or if two runs differ.

R19. The result is only printed: no code reads it to change a reviewer, a model, `reviewers` or `[light]`. The `checks.md` section *Nothing acts on the trial's result* runs `git grep` to show that the result function is called only from the `trial` command.

R20. This repo turns the trial on. `.sdlc/factory.toml` has `[trial]` with `code-review = true`, and a comment saying how the trial ends and that the person decides what stays. The header comment's list of tables that differ from the defaults names `[trial]`. The `checks.md` section *The trial is on here* holds this.

R21. The docs say what is now true:
- **The factory README:** a bullet in *Rounds that converge* for the trial (who runs, in what order, on what, how it ends, what it writes), the commented key in *Configuration*, and `trial.py` in *Mechanism*;
- **`docs/CONTRIBUTING.md`:** a row for `trial.py` in *Layout*;
- **`docs/FEATURES.md`:** whatever entries `tests/test_feature_map.py` needs for the `trial` command and the key; the `/sdlc-factory:build` entry also says that, with the trial on, round 1 runs `/code-review` too. Its overlap stays `command:code-review (keep)` until the person decides.

`tests/test_modules.py` holds `trial.py`'s binding to `factory.py`'s names, and the place of each function. The `checks.md` section *The trial's docs* runs `git grep` on each doc line.

## Design

**Assumptions, checked in the code.**
- **Reviewers, changes and ids:** a round's reviewers come from `_rounds_at_depth()`, its changes from `read_rounds()`, and the arbiter's ids from `asked_changes()`, which the prompt and `read_verified()` both number from. `_resolve()` reads an answer by its id first and ignores what follows the id, so a mark after the id resolves as today.
- **Models:** a reviewer's model is `model_for()`'s, the same at both depths. That is why Opus at round 1 alone needs code. The arbiter is on `sonnet` (`FIXED_MODELS`). `[effort]` defaults both the code reviewer and the arbiter to `medium`.
- **The run bound:** `max_runs()` is a bound shown before the yes, never enforced.
- **Session calls:** `_claude(argv, cwd)` uses `cwd` both for the machine's config and as the session's directory, so it gains a separate session directory. No other session passes one.
- **Watching sessions:** since 747, every session of a role that may not edit is watched by `worktree_reading()` and `session_moves()`, and a move is a stop only the person clears. `worktree_tree()` writes a tree object through a temporary index and touches nothing. The loop already stops on a moved `HEAD`.
- **Since 752:** `parse_costs()` is the one parser of `costs.jsonl`'s totals, and `cost_rows()` still parses the file on its own. The trial reads through `parse_costs()`; `cost_rows()` is left as it is, for idea 2026-12-31-13.
- **History:** `closes()` gives each landed change's own commit, and this repo lands by rebase merge, which keeps `Close` on the first-parent line.
- **The build skill:** it already runs `agent --task review --role <role>` for every role in `missing` and reads `verdicts` again once they reply, so a `code-review` role there needs no skill edit. The harness snapshot lists `code-review` among the session's commands (`tests/test_harness.py`).
- **What the backtest's replies show:** the invocation, the shapes in R8, and that `/code-review` used only `Bash` and `Read`. So `child_env()` turning workflows off, and denying the edit tools and `gh`, takes nothing it uses.
- **Not checked, because only a paid run shows it:** whether this `claude` still accepts each flag in R6. It goes in Verification.

**The module.** `plugins/factory/scripts/trial.py` is loaded by path and bound to `factory.py`'s names, as `parking.py` and `holding.py` are. It holds:
- the constants and the identity;
- the take-in decision;
- the scratch and the before-and-after comparison;
- `read_code_review()`;
- the pooling;
- the report, the result and the sample.

`factory.py` gains only hooks, each a single call into `trial.py`:
- `run_state.loop_state()`'s review reading, for `missing` and `complete`;
- `cmd_verdicts` and `cmd_agent`, for the take-in;
- `cmd_agent`, for the role's session, the trial's models, the arbiter's prompt part and its deny rules;
- `run_model()` and `started_as()`, for the trial's models;
- `read_rounds()`, for pooling;
- `read_verified()`, for marks;
- `cmd_carry`, for `minor` and `spec`;
- `max_runs()`, `_run_fields()`, `run_digest()` and the build question;
- the `trial` command.

The record's readers (`read_trial()`, `trial_marks()`) are in `scripts/run_records.py`, the one reader of a run's records. Taking the trial out later is a change that deletes `trial.py`, its hooks, its two readers, the arbiter's prompt part and agent section, and the key.

**The files.** The trial writes three files, each under `runs/`, so that no `round-*.md` reader meets them:
- `runs/trial.md`, vouched: `TAKEN:` or `LEFT:`, then `FAILED:` lines and `UNCOUNTED`, or `FILED`, `VERSION:`, `HEAD:` and the `FINDING:` lines;
- `runs/trial-reply.md`, the reply as filed;
- `runs/trial.diff`.

They are committed with the change, so the count outlasts each folder and reads the same on any clone.

**Why pool under `code`.** If the trial's findings are added to `code`'s changes for that one round, every reader downstream sees a round of today's shape: rework, carry, `findings.md`, the approver, the landing, `tune`, the board and the retrospective. And the arbiter is blind without being told anything new. Sorting the pooled list keeps the ids from giving the source away. Stripping the tags (R8) removes the one fixed marker in the text. The deny rules keep the arbiter's file tools out of the three files that name the source.

This blindness comes from what the arbiter is given and what its file tools may open. It is not a wall against a shell, and `/code-review`'s writing style can still be recognised. The report states both, as the README is honest about the ledger. The cost is that in trial rounds, `/code-review`'s findings read as `code`'s everywhere but the trial report: in `tune`'s per-role counts and the retrospective's review figures. Its spend splits there by model as what it was. Its findings can't be filed `By: code-review`: that name isn't in `AGENT_ROLES`, so sdlc's trailer would count them as ship's own review, the failure this repo's review names first for findings.

**Order.** Our code reviewer runs with the round's other reviewers. `/code-review` runs after `code.md` is filed, in parallel with any reviewer still running. That costs one `/code-review`'s wall time on each of 30 changes. In return, neither sees the other, and no reply is held outside the folder.

**The scratch.** It is a local clone, not a linked worktree, so nothing shows in `git worktree list` and nothing is written to the host's checkouts or index. With `origin` gone, a push has nowhere to go, and `--local` rather than `--shared` leaves no alternates file naming the host's path. Every git call gets `git_env()`, and every subprocess follows the Windows rules (`encoding="utf-8"`, `newline="\n"`, `as_posix()`). The removal clears read-only pack files before `rmtree`.

**Take-in and the count.** The decision is made once, before the round's first reviewer, so the models of the code reviewer and the arbiter follow a record, never a count read twice. Landed records are read as committed: they passed review and the person's landing. The ledger is per clone, so a machine handover would otherwise reset the count. Open ones count only while vouched. A change taken but unsettled holds a place until it counts, fails, or is dropped.

**The arbiter's marks.** A new `## trial` part in `prompts/arbitrate.md`, sent only in a taken round whose record is `FILED`, gives the mark shape. So does a section *In a trial round* in `agents/arbiter.md`. Problems with the marks go through the arbiter's existing mend.

**Boundaries.**
- **Always:** it decides each change in or out by its record, it leaves a failed `/code-review` behind without stopping the change, and it shows the trial in the build question before the yes.
- **Asks first:** nothing new. The yes to the build covers the trial's sessions, as the question names them.
- **Never:** it never acts on the result. It never runs under autopilot, in a light round, a later round, a landing round or a patch round. It never files a finding under any name but `code`. It never writes outside the change's folder and its own scratch. It never ships a judge.

## Contracts touched

- **Every `claude` session goes through `_claude()`.** `/code-review` does, reached from `agent`, so the docstring's list of callers stays true. `_claude()` gains a session directory apart from the config root, and nothing else changes.
- **Agents that judge have no Write; only the builder and the resolver edit.** `/code-review` is Claude Code's and has no agent file. Its edit tools, `git commit`, `git push` and `gh` are denied, a write in the scratch fails only that attempt (R7), and a move in the change's worktree is the 747 stop like any reviewer's. It isn't told of `checks.md`, so no agent but the builder runs it.
- **A record is a verdict only while the ledger vouches for it.** The take-in record decides models and sessions, so it is vouched. The report counts landed records as committed history and open ones only while vouched. That is this rule read for measurement across clones, named here rather than slipped in.
- **Settings are read from the base branch.** `[trial]` comes from `_base_factory()` (R1). The rule's numbers are constants hashed into the identity, so no setting can move them mid-trial.
- **A run's records are read in `run_records.py` alone.** `read_trial()` and `trial_marks()` live there, and the trial's spend is read through `parse_costs()`.
- **Modules loaded by path.** `trial.py` is bound to `factory.py`'s names, with its row in CONTRIBUTING.md's *Layout* and in `tests/test_modules.py`.
- **The run a yes approves.** `RUN_KEYS` is unchanged. `trial` enters the digest only while the trial would take a change, so every digest from before still reads (R2, R4).
- **No host's name leaves its repo; nothing about a project.** The trial's files stay in the change's folder and pass through the same reply passes. The fixtures are neutralised and read by `tests/test_nothing_local.py`. The landing's leak scan covers `runs/trial.diff` like any folder file, so a term in round 1's code that rework removed is a red landing gate, for `defuse`.
- **A reader of what an agent writes, built for one shape** (REVIEW.md). R8 is built from the five recorded replies and the shapes the backtest's 35 showed. Every other shape is a failed attempt, never a guess.
- **Autopilot.** Untouched: its runs are never taken (R3). Its single WAIT priced runs without the trial, and nothing here shows that pricing it in unasked is safe.
- **Skills.** No skill changes. `code-review` is a new `--role` value that the existing `review` line runs, and `trial` is in no skill's `allowed-tools`.

None of these needs to change.

## Alternatives rejected

- **`code-review` as another reviewer in `REVIEWERS`.** It would reach sdlc's `AGENT_ROLES`, `findings.md`'s `By:`, the board, `tune` and the retrospective, each of which would need to know a role meant to be temporary, and removing it would touch them all again. Pooling under `code` makes the arbiter blind with no new instruction and keeps the trial in one module.
- **Both reviewers in parallel, with `/code-review`'s reply held in the git common dir until the arbiter runs.** That saves minutes per change, at the price of new state in the common dir, a step to move it in, and a reading of the common dir to tell whether a round is complete.
- **`/code-review` in the change's own worktree, compared before and after.** A write would land in the change's tree and need a restore or a stop. In a scratch, a write fails only that attempt.
- **Restoring the change's worktree by the UNDO lines and going on, when it moved during `/code-review`.** That changes 747's rule that only the person restores what moved, and the move could be another session's. See the questions.
- **A `trial-judge` agent, `--judge` and a paid path in the plugin.** The judge runs once in the trial's life, and the backtest was judged from an ordinary session. `--sample` and the committed diff are all such a session needs, and this leaves less temporary code to take out.
- **A reader of the blind judge's marks (`--judged <file>`).** The intent asks for the sample and the reminder, and leaves the judging, and the comparison, to the session that judges.
- **An evidence record for `/code-review`.** It cites no commands, and the trial measures its findings, not its method.
- **The thresholds as `[trial]` keys.** The intent fixes the rule before the first change. Keys would invite moving it mid-trial. Constants hashed into the identity make any move restart the count.
- **A ledger of the trial's counts.** History already holds every taken change's records, so a second store would only drift from it.
- **Storing round 1's tree under a ref, or as the tree id alone.** A ref is local to one clone, and an unreferenced tree is pruned in two weeks. The diff in the folder lands with the change.
- **Marks in every round, or on the other reviewers' findings.** The intent's recommendation is round 1, and these two reviewers alone, where the code is fresh and the two can be compared.
- **The subtraction: remove our code reviewer now, on the backtest.** The intent says why the backtest can't settle it: what ours caught had already been fixed, and each reviewer ran once.
- **`[models] code = "opus"`, running `/code-review` by hand, or a line in the arbiter's prompt.** The intent's *Adds or removes* says why each falls short.
- **Counting autopilot's runs.** See *Contracts touched*.

## Verification

- `./check.sh` is green, with `tests/test_trial.py` collected and passing, and no other test changed but those R2's comparison names.
- `uv run --group dev pytest tests/test_trial.py -q` passes, and each requirement's test fails when its code is reverted (the builder's *Prove it can fail*).
- `uv run --quiet --script plugins/factory/scripts/factory.py trial` on this repo, before any change is taken, prints `0 of 30 counted`, `$0.00 of $150`, and no result. `trial --sample` prints an empty sample.
- `sdlc.py accept` runs the three `checks.md` sections green.
- The person's, paid: after landing, watch the first taken change's round 1. The checks are that `claude` accepts R6's flags, `/code-review` runs after `code.md`, `runs/trial-reply.md` and `runs/trial.diff` appear, the arbiter's answers carry marks, and `trial` shows one counted change and its spend.
- The person's, paid: once the trial ends, run `trial --sample` and have the sample judged blind in one approved session, as the backtest was judged. Then compare its marks and joins with the arbiter's before using `trial`'s result.

