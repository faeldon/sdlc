---
id: 550
slug: evidence-citations-by-what-ran
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 550 — The evidence check matches a citation by what ran, not by how it is worded · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Tests are in `tests/test_evidence_record.py` unless another file is named. "The builder's rule" means the builder's and the resolver's: a cited run must have exited 0, or non-zero for a `! ` citation.

**What counts as run**

R1. A citation counts as run when a call that started is that command, holds it as one of its commands, or holds it as several commands in a row with the same separators between them. Whitespace and an echoed exit are set aside, as today. `test_a_citation_within_a_call_counts_as_run` fails if `pytest -q | tail -3` is refused against the call `cd /opt/x && pytest -q | tail -3`, or if `pytest` passes against `echo pytest` or `pytest -q`.

R2. A citation led by `cd <dir>`, whatever the directory, is judged as the rest of it when no call ran it as written. Where the session's directory was is never read. `test_a_leading_cd_is_dropped` fails if `cd <dir> && X` is refused against a bare run of `X`, for `<dir>` the checkout, another folder, a scratch folder and `..`, or if a call made earlier in the session, moving or not, changes the answer.

R3. A run that matches as written is judged before any looser reading. `test_a_run_as_written_is_judged_first` fails if a red `cd <a> && X`, cited as such, is cleared by a later green `cd <b> && X`.

R4. A citation that joins commands by `&&`, `;` or a newline, and that no call ran as written, is read as its commands. It counts as run only when every one of them ran, and each is judged by its own run. `test_a_cited_chain_is_read_as_its_commands` fails if a `;` chain run as separate calls is refused, if a chain passes the builder's rule with one command red, or if a chain with one command never run is taken. A chain holding `||`, and a chain of two or more commands led by `! `, are still not split.

R5. A command standing at a command's place inside a call the script can't split (a substitution, a subshell, a background job, a `|&`, a here-string or an empty command) counts as run, with no exit told for it. The behaviour check's citation passes when the call has an exit. Under the builder's rule it stops as `part-run`, naming the call. `test_a_command_inside_an_unsplit_call` fails if either result changes, or if text that is only an argument (`echo $(date) pytest`) or a line of a heredoc's body counts as run.

R6. A run of backslashes reads as one backslash, in a citation and in a call alike, in place of the second "undoubled" reading. `test_backslashes_match_however_escaped` fails if `find . -exec ls {} \\;` is refused against a run of `find . -exec ls {} \;`.

**The guard, kept**

R7. Each of these still stops the change, and a test for each fails if it passes:
- a reply with no `## Evidence`, or one that cites nothing;
- no record, or a record whose latest run couldn't be written;
- a record the script didn't write;
- a citation no call ran by any reading in R1 to R6;
- a citation whose run has no exit;
- under the builder's rule, a run that exited non-zero, or zero for a `! ` citation;
- under the builder's rule, a command whose exit its call doesn't tell (behind a pipe, before a `;`, or in a failed `&&` chain).

R8. These judgements keep their results, and their present tests stay, edited only where R1 to R6 change a match: the `! ` citation, a hook's refusal, a run the harness refused before it started, `set -o pipefail`, redaction, the one-way `<path-to-clone>` match, the bare change number, and a file read cited as run (`read-cited`).

R9. A `$ ` line that a call printed is set aside as copied output only after every reading in R1 to R6 has found no run. `test_a_printed_line_hides_no_run` fails if a red `X` cited as `cd <dir> && X` passes because a call printed that line.

R10. A never-ran finding keeps its keys (`cited`, `shape`, `named`) and its six shape names, in `NEVER_RAN_SHAPES` order. `test_a_never_ran_finding_agrees_with_its_problem`, `test_the_shapes_are_the_factory_s` and `tests/test_retro.py` fail if either changes.

**The records**

R11. The evidence record's text doesn't change, its `Replaced:` line included. `test_the_record_round_trips` here and `test_a_mending_session_records_what_it_replaced` in `tests/test_factory_agent.py` fail if it does.

R12. Replaying history shows no new false stop. The `checks.md` section *The committed records replay* runs every committed `build/*.evidence.md` and its reply through the base's judge and through this one. It fails on either of these:
- a citation the base's judge took and this one refuses;
- a citation refused as never ran whose command, leading `cd` dropped, starts a recorded call or follows a separator in one.

It prints every citation only the new judge takes. For each line of every committed `runs/never-ran.jsonl`, it prints whether the citation would now pass.

**What goes**

R13. The home, inside, scratch, undoubling, copied-reply and lines-after-a-heredoc rules are gone, with the tests that pinned only them. The `checks.md` section *The wording rules are gone* fails while `evidence.py` defines `_home_walk`, `_home_run`, `_home_cd`, `_inside`, `_scratch`, `_undoubled`, `_copied`, `CITED_COPIED` or `CWD_RESET`, or while it is fewer than 200 lines shorter than at `"$SDLC_BASE"`.

R14. `copied` stays a cause name the retrospective reads from older changes, though no new stop is given it. `tests/test_retro.py` fails if a recorded `copied` is counted as `other`. `test_each_mend_cause_comes_from_its_own_stop` in `tests/test_factory_agent.py` covers every cause but `copied` and `other`.

R15. The builder's, the behaviour reviewer's and the resolver's prompts ask for citations in the words given in Design, and nothing more about how to run or word one. The `checks.md` section *The prompts are shorter* fails unless the three together hold at least 600 fewer words than at `"$SDLC_BASE"`. It also fails while any of them, or `mend.md`, says `substitution`, `Markdown` or `response of its own`.

R16. The docs say what the check now does. The `checks.md` section *The docs match* fails while the factory README lists a `cd` home, a scratch directory or a copied reply among the rules, or while `docs/REFERENCE.md` doesn't say that `copied` comes only from earlier changes.

## Design

**One lookup in place of the directory walk.** `_judged()` stays the one judge, and `evidence_problems()` and `never_ran_findings()` stay its two readers, so `verdicts`, the landing and patch rounds need no change. For each citation it tries these readings in order and stops at the first that finds a run:

1. *As written* (R1). This is today's `_expected_run()`, with `_part_run()` widened from one part to several in a row. The latest run whose exit is told wins, as now.
2. *As its commands* (R2, R4). A leading `cd` is dropped, then the rest is split at `&&`, `;` and newlines. A pipeline stays one unit, and each unit is looked up as in 1. This replaces `_home_cd()` and widens `_and_chain()`. A `cd` that isn't leading is a command like any other and must have run.
3. *Inside a call kept whole* (R5). `_unsplit_run()` now also checks that the match stands at a command's place: the call's start, or after a separator, `(`, `$(` or a backtick, and ending where a command ends. A match that starts in a heredoc's body is none. A call kept whole for an open quote or an unreadable heredoc never matches, because the script can't tell body from command there.
4. *Refused, printed, or never ran.* These keep today's words and order, after the readings above.

**Exits.** `_part_exit()`, `_piped()`, `_pipefail()` and `_flipped()` don't change. Several commands in a row take the exit `_part_exit()` gives the last of them. A command found by reading 3 has no exit told, so the existing "ran only as part of" refusal covers it.

**Backslashes.** `_command_key()` folds each run of backslashes to one as its last step. The judge then needs no second pass.

**Heredocs.** `_still_open()` and `_split()` still read a multi-line command. The citation ends at the heredoc's closing line, and the lines after it are output. Such a citation is the first commands of the call that ran it, so R1 matches it.

**Copied replies.** The rule only changed a refusal's words: a copied citation that no run holds is already "never ran". `_copied()`, `CITED_COPIED`, its line in `factory.py`'s `MEND_MARKERS`, and `record_runs()`, which nothing else calls, all go. `citations_digest()` and `replaced_digest()` stay, because `agent` still writes the `Replaced:` line (R11).

**The prompts.** The builder's and the resolver's say:

> **End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a green run. The script reads each exit from your session; behind a pipe or before a `;` it can't. A check whose success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.

The behaviour reviewer's says:

> **End with `## Evidence`:** cite each command your verdict rests on, as `$ <command>`. One that failed is your evidence for a CHANGE, never a stop; one you never ran is a stop.

- The builder's and the resolver's short examples stay.
- The behaviour prompt keeps its one line, by the gate record, that a file read with Read is no command.
- The *Your shell* paragraph is pinned as one text across eight agents, so its citing words are cut in all eight. Its PowerShell facts stay.
- `mend.md`'s `evidence` part becomes "Run each command named again, then reply again, the whole reply, ending with ## Evidence", and the expected texts in `tests/prompts/` follow.
- `patch.md`, `resolve.md` and `train-resolve.md` only say "ending with ## Evidence", so they need no edit.
- The tests that pin the old wording, in `tests/test_evidence_record.py`, `tests/test_factory_depth.py` and `tests/test_skills.py`, are cut to what R15 keeps.

**The replay.** `replay.py` sits in this change's folder, so it reaches history with the folder and never joins the suite. It finds each record in the commit that removed its folder, reads the record and its reply from that commit's parent, and loads the base's judge from `git show "$SDLC_BASE":plugins/factory/scripts/evidence.py`. It files the pairs in a scratch folder and leaves the tree as it was. For `never-ran.jsonl`, it judges against the runs before the mend. Its `checks.md` section sets its own `Timeout:`.

**What the looser match gives up.** These are accepted, since the record beside the reply still shows each call as it ran:
- A citation can name a directory the command didn't run in. If `X` was red in the worktree and later green elsewhere, `cd <worktree> && X` passes when no call ran it as written.
- Two commands that differ only in how many backslashes stand together read as one.
- A builder that cites a heredoc and the lines after it as one command is judged on the part through the heredoc. If its exit isn't told, the stop asks for a run on its own.

## Contracts touched

- **`AGENTS.md`, the factory: a gate, build or accept record is a verdict only while the ledger vouches for it.** Unchanged. The judge still refuses a record that isn't there or isn't vouched for (R7), and the record's text is the same (R11).
- **`AGENTS.md`, modules loaded by path.** `evidence.py` still runs no process and reaches only the five `factory.py` names in `EVIDENCE_REACHES`. `EVIDENCE_NAMES` in `tests/test_modules.py` loses the removed names and gains any new one. `test_the_evidence_marks_are_the_factorys` keeps only its `<path-to-clone>` half. The one `KEPT_APART` entry for `evidence.py`, `REPLY_RE`, isn't touched.
- **`AGENTS.md`, run records are parsed in `run_records.py` alone.** Unchanged. `NEVER_RAN_SHAPES` and `MEND_CAUSE_NAMES` keep every name.
- **`AGENTS.md`, no agent but the builder runs `checks.md`.** Unchanged. The behaviour prompt's section on it isn't edited.
- **`.sdlc/PRODUCT.md`, *Principles*.** This applies "The saddle, not the steering" and "Delete before adding". The guard stays and the wording rules go.
- **`.sdlc/REVIEW.md`, "A reader of what an agent writes, built for one shape".** R12 runs the new reader over every real reply in history, and the tests for R1 to R6 each use several shapes.
- **`.sdlc/REVIEW.md`, "A new rule blind to a kind already there".** R14 keeps the older `copied` lines readable.

No invariant needs to change.

## Alternatives rejected

- **Remove the check altogether.** It is the largest subtraction, but it drops the guard that a claim rests on a command that ran and its exit, which M36 keeps.
- **Match any substring at word boundaries.** It is the simplest rule, but `pytest` would match inside `echo pytest`, so an agent could cite a run it never made. Matching whole commands avoids that, and the splitter already exists.
- **Keep the directory walk and add the next shape.** That was the answer to each stop from 337 to 544, and spurious stops still rose.
- **Compare the cited directory with the call's own `cd`, without tracking.** It would catch a wrong directory, but it is a wording rule again, and `cd` spellings caused several of the earlier stops.
- **Drop the backslash rule with nothing in its place.** Markdown's escaping would then stop a command that ran, once the prompts no longer ask for a fenced block.
- **Drop the ANSI-C reading (477).** The harness records `$'\u00a0'` as the character itself, so the citation and the call differ though the command is the same. The intent doesn't list it for removal.
- **Drop the `read-cited` words (278).** They only word a refusal, but they keep that cause out of the never-run count, which the next retrospective compares.
- **Replay history in the suite.** CI's checkout may not hold full history, every later run would pay for it, and only a deliberate revert could break it.
- **Stop writing the `Replaced:` line.** Nothing would read it after this change, but the intent says the record doesn't change.

## Verification

Run without a person:

- `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py tests/test_retro.py`: all pass.
- `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict` all pass.
- The four `checks.md` sections named in R12, R13, R15 and R16, which the landing runs: each exits 0. A healthy replay ends with 0 citations newly refused and 0 refused though they ran.

The behaviour check's end-to-end path: file a reply citing `cd <dir> && X` for a session that ran only `X`, and see `evidence_problems()` return nothing. Then cite a command the session never ran, and see it named.

For the person:

- Read the replay's list of citations only the new judge takes, and confirm each is a command that ran.
- At the next retrospective, compare spurious stops per change (0.81 now), never-run mends (23 now), escapes and rework. If escapes, rework or stops rise, the rules come back, as M36 says.

**Boundaries**

- *Always:* judge against the vouched record, and stop on a command no call ran.
- *Ask first:* any reading beyond R1 to R6, and any change to the record's text.
- *Never:* read a red run, or a run whose exit isn't told, as a pass under the builder's rule. Never edit a committed record.

