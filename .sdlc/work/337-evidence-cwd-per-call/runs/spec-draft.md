---
id: 337
slug: evidence-cwd-per-call
kind: spec
created: 2026-12-11
updated: 2026-12-11
---

# 337 — The evidence check knows where each call ran, and a reask that ran nothing is named · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

The assumptions this list rests on, each checked in the code on the base branch:

- Only `plugins/factory/scripts/evidence.py` reads an evidence record. `read_evidence_record()` has one caller, `evidence_problems()`, and neither `scripts/factory_records.py` nor any other core file parses `*.evidence.md`.
- `read_evidence_record()` skips every line of a `## Run` before its first `### Call`, because `call is None` there. So a new line in a run's header leaves older readers' output unchanged.
- `cmd_agent()` writes a mend's or reask's reply over the earlier one (`append` is False), and the earlier text is gone once that write happens. So the factory can't later tell whether a reply matches the one it replaced unless something keeps a fact about the earlier reply first.
- The behaviour check's mend runs as a fresh session (`verdict_mend()`), and so does every reask (`cmd_agent()`, 264 R5). A builder's mend resumes the same session, so its run in the record carries the same `Session:` id as the build's.
- `_home_calls()` treats any `cd` that names something other than the session's own checkout as leaving home until a `CWD_RESET` line brings it back. A `cd` into a folder inside the checkout counts as leaving too, which is what refused 327's citations.

R1. A call whose every `cd`, `pushd` or `popd` stays inside the session's own checkout does not move the calls after it. Inside means: a path under the checkout as the record writes it, or a relative path with no `..` component and no leading `/`, `~`, `-` or `$`, taken while the session is at home. So when `cd <own>/.sdlc/work/<name> && cat intent.md` is followed by a bare `X`, a citation `cd <own> && X` is judged as run. This holds for a main-checkout session and for a worktree session. The check is a new test in `tests/test_evidence_record.py`, which fails on the base branch with `CITED_NEVER_RAN`.

R2. The call that moved inside the checkout still did not run at home. A citation `cd <own> && cat intent.md`, where only `cd <own>/.sdlc/work/<name> && cat intent.md` ran, is still refused as never ran. The check is the same test, which fails if `_home_calls()` starts counting the moving call itself.

R3. These moves still take the session away from home, so a home-led citation of a later bare call is refused as never ran:
- a path with a `..` component;
- `~`, `-`, a `$` expansion, or a bare `cd` or `popd`;
- the main checkout, from a worktree session;
- a path under `.claude/worktrees/`, from the main checkout;
- a relative move made while the session is already away.

The check is a test that loops over each shape and fails if any one is accepted.

R4. Read again with this change, 327's committed behaviour record and reply judge as run every citation whose command, after its leading `cd <own> && `, ran bare at the checkout. Both files come from commit `c8015fc5`, the record from `build/round-1.behaviour.evidence.md` and the reply from `reviews/round-1/behaviour.md`, and are copied under `tests/fixtures/` exactly as they were committed (already redacted, with `<path-to-clone>` placeholders). The check is a test that re-vouches the fixtures in a scratch change and calls `evidence_problems()`. It fails if any such citation comes back as `CITED_NEVER_RAN`.

R5. The existing cd-home tests and the rest of `tests/test_evidence_record.py` still pass: `test_a_cd_home_after_a_trip_elsewhere` (322 R6) and the 305 tests. The check is the gate, which runs them. A trip outside the checkout with no reset line still keeps the session away.

R6. When a `mend`, `reask`, `land-mend` or `land-reask` session writes over an earlier reply that has an `## Evidence` section, `agent` adds one line to the new run's header, after `Task:`: `Replaced: <digest>`. The digest comes from `citations_digest()`, computed on the earlier reply's citations before the overwrite. A first reply gets no such line. Neither does a reply that replaces one with no `## Evidence`. The checks are a test in `tests/test_factory_agent.py` (using a stand-in for `_claude()`) that asserts the line on a reask and its absence on a first review, and a test asserting that `read_evidence_record()` returns the same calls for a record with and without the line.

R7. A reply is named as copied when all three of these hold:
- its latest run's `Replaced:` digest equals the digest of the reply's own citations;
- no call in a run of the latest run's session ran any of its citations (whole, as a part, or as the rest of a `cd` home);
- at least one citation would otherwise be refused as never ran.

Each such citation's problem is then `<where>: `<command>`: ` followed by `CITED_COPIED`. That wording says the session ran none of what it cites, that the reply repeats the one it replaced, and to run each command in this session and cite those runs. It never contains `CITED_NEVER_RAN`'s words. The check is a test built from 327's reask shape (a fresh session that ran one `cd … && cat`). It fails if the problem holds `CITED_NEVER_RAN` or lacks `CITED_COPIED`.

R8. A reply is not named as copied in any of these cases:
- the session ran any cited command itself (an honest reply, the same twice);
- the reply's citations differ from the ones it replaced;
- the record holds no `Replaced:` line (every record written before this change);
- the runs with the citations belong to the latest run's own session (a resumed builder mend).

In each case the reply is judged exactly as it is today. The check is a test with one case per bullet, each asserting today's words.

R9. Being named as copied never excuses a citation. Every citation that would be refused as never ran is still a problem, in the copied words. Problems about no exit, a red run, a part run, a refused run or a file read are the same as before. The check is a test of a copied reply that mixes never-ran, no-exit and red citations, which fails if any problem is dropped or reworded.

R10. `copied` is a new mend cause. It goes into `MEND_CAUSE_NAMES` just before `other`, in `factory.py` and in `scripts/factory_records.py`'s copy. `MEND_MARKERS` maps `evidence.CITED_COPIED` to it, placed before `CITED_NEVER_RAN`. The checks are the parametrized `test_each_mend_cause_comes_from_its_own_stop`, which needs a `copied` branch in `_stop()` built from the real `evidence_problems()`, and `tests/test_modules.py`, which pins the copy and the module's names (`EVIDENCE_NAMES` gains each new name).

R11. These docs say what the change made true:
- the evidence module's docstring gains a paragraph on in-checkout moves under *A `cd` home* and a new *A copied reply* paragraph;
- `plugins/factory/README.md`'s list of rules (*Shown, not said*) names a move inside the checkout and a copied reply;
- `docs/REFERENCE.md`'s `by_cause` sentence names a copied reply.

The check is `grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py`, which must print a line from each file.

## Design

**Where a call ran (`_home_calls()`).** The rule today: a `## Run` starts at home, and a call is a home call when the session was home before it and every move it makes names the checkout itself. That part stays. What changes is the state after a call. Each move is classed by a new `_stays_home(arg, own, at_home)`:
- naming the checkout is home, as today;
- a path under the checkout stays inside;
- a relative path stays inside only while the session is at home, and only with no `..`, no leading `/`, `~`, `-` or `$`, and no backtick;
- a move into `.claude/worktrees/` from the main checkout leaves, because that is another checkout;
- anything `shlex` can't split leaves;
- everything else leaves.

After the call:
- a `CWD_RESET` line naming the checkout brings the session home, as today;
- otherwise, if the call made moves, the session is home when every move named the checkout or stayed inside;
- otherwise nothing changes.

The rule follows the real records, not an assumption. 313's round-3 record shows a trip outside the checkout coming back with the harness's reset line. 327's record shows a move into `.sdlc/work/327-…` not carrying: its Call 10, `uv run --quiet --group dev pytest -q tests/test_round_tests.py`, found `tests/` and passed 30 tests, which it could only do from the root. No record shows a move outside the checkout returning without the reset line, so 322's conservative rule stays: such a move keeps the session away. Before the build is final, the builder surveys every evidence record in this repo's history (see Verification). If any record shows an in-checkout move carrying into a later call, R1's rule is wrong, and the builder escalates with a blocking decision instead of landing it.

**What the record keeps for a copied reply.** In `cmd_agent()`, for the mending tasks (`mend`, `reask`, `land-mend`, `land-reask`), the script reads the target before `target.write_text()`. If the target holds an `## Evidence`, the script computes `evidence.citations_digest(cited_commands(text))`: the first 16 hex characters of a sha256 over the sorted, distinct `_command_key()`s, newline-joined. That runs on text already written through `_placeholders()`, so its keys are the same ones the judge will compute. The digest goes to `_record_evidence()` → `write_evidence_record()` → `evidence_run_text()`, which writes `Replaced: <digest>` after `Task:`. Keys are redacted before hashing, so the digest exposes nothing. The record is still vouched as a whole before it is written. A new reader, `record_runs(text)`, returns each run's `{run, session, task, replaced}`, including a run with no calls. `read_evidence_record()` is unchanged.

**The judgement (`evidence_problems()`, still the one judge).** After the current loop builds its problems, the script works out whether the reply counts as copied:
- the latest run's `replaced` equals the reply's own digest;
- the reply cites at least one command;
- no cited key (or its home rest) has a run, whole or as a part, among calls whose run belongs to the latest run's `session`. This reuses `_expected_run()` on that subset, and `_home_calls()` on it for a cd-led citation.

When the reply counts as copied, each problem that would read `CITED_NEVER_RAN` reads `CITED_COPIED` instead. Its `; it ran …` hint and its `READ_NOT_RUN` suffix are dropped, because the copied words already say what to do. No other problem changes. A copied reply whose citations all ran in some run has no never-ran problem, so nothing is renamed and it passes as it does today. Whether that should change is an open question for the person, and this spec doesn't change it.

**The mend cause.** `mend_causes()` already reads a stop's problems before the session runs. A mend that returned a copied reply therefore gives the reask's line the `copied` cause, and the `hand` stop after a copied reask shows the copied words in `runs/stopped.md`'s `- PROBLEM:` lines. The retrospective counts `copied` apart from `never-run` from then on. Records from before the change are never re-tagged.

**The 41 stops.** The builder reads the window's `runs/mend-causes` and evidence records from history (git reads only). It sorts the 41 `never-run` stops into: this cwd cause, a copied mend or reask, and the rest, each with its shape. The counts go in the change's notes in `plan.md`. That note is the person's to read, not a requirement.

### Boundaries

- **Always:** judge a citation against the session's own record. Keep a trip outside the checkout with no reset line as away. Keep every refusal of a command no call ran, a red run, and a run with no exit.
- **Ask first:** any change that loosens how a move outside the checkout is read, or that makes a copied reply a refusal when its citations ran.
- **Never:** rewrite a committed record. Read a reply's own `exit:` lines. Touch the agents' prompts. Re-tag past `mend-causes`.

## Contracts touched

- **`evidence_problems()` alone judges** (AGENTS.md, *The factory*). The copied judgement lives inside it. `agent` records a fact (the digest of what it overwrote) and judges nothing.
- **The record's vouched format.** One optional header line, `Replaced:`, is added, and the spec has to add it: once the reply is overwritten, nothing else holds the earlier citations. The only reader is in `evidence.py`. `read_evidence_record()` already skips header lines, so older records and older readers read the same. The `EVIDENCE_NOTE` text doesn't change. Records already written are never rewritten.
- **305/322's `cd` home rule** (the evidence module's docstring is its contract). **This loosens it, on purpose:** a move into a folder inside the checkout no longer keeps the session away. The real records (313, 327) are the reason. A move outside the checkout is read exactly as before. If the person wants a move inside the checkout read as away too, that is a choice against 327's evidence, and the person makes it here, not the builder.
- **Strictness** (intent Constraints). Nothing that is refused today is accepted, except a home-led citation of a call that followed a move inside the checkout. The copied rename keeps every refusal.
- **Core's copies of the factory's records are pinned** (`scripts/factory_records.py`, `tests/test_modules.py`). `MEND_CAUSE_NAMES` changes in both copies in the same change.
- **Loaded by path, bound to `factory`.** `evidence.py` still runs no process and reaches only the `factory` names it does today. `hashlib` is a standard module, imported at the top, and works on every platform.
- **Nothing local** (`tests/test_nothing_local.py`). The fixtures are this repo's own committed, redacted record and reply. The builder runs the test on them, terms file included.
- **REVIEW.md, *A transcript's shape assumed* and *A reader of what an agent writes, built for one shape*.** The new tests start from a real record and reply (327), and cover several shapes of move and of reply.

## Alternatives rejected

- **Accept any citation led by a `cd` into the checkout, judging only the rest** (the seed's own wording). That drops the location check 305 and 322 added: a command run after a trip to a scratch folder would satisfy a home-led citation, and `test_a_cd_home_after_a_trip_elsewhere` (b) would fail.
- **Assume no `cd` ever carries, so every call starts at home.** 327 supports this only for moves inside the checkout. For moves outside, no record shows it, and the harness's reset line in 313 suggests the opposite. It would also break 322's tests.
- **Set the harness's setting that returns each call to the project folder in `agent`'s environment.** Whether that holds for `PowerShell` and on every supported version can't be checked without a paid run. It wouldn't fix any record already written, 327 included. And it gives `child_env()` a new duty. It may be worth its own change once a paid run confirms it.
- **Record each call's working directory** by wrapping commands or adding a hook. The stream carries no working directory, and a wrapper changes the very commands agents cite.
- **Keep the replaced reply as a file beside the new one.** That adds a committed file a reply, which the landing and the docs would have to account for. A 16-character digest in the vouched record is enough to tell "the same citations".
- **Decide "copied" from the record alone (citations another session ran).** A copied reply whose earlier reply also cited never-run commands matches no earlier run, so that rule would never fire in the case the intent describes.
- **Make a copied reply a refusal even when its citations ran.** That would add stops, against O3. It is left to the person (see the questions).
- **Change the reask or behaviour prompts to forbid copying.** The intent doesn't ask for it. The copied words already reach the next session through `evidence_mend()`.

## Verification

- `uv run --group dev pytest -q -n auto tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py`: all pass, R1–R10's new tests included.
- Before the fix, the builder runs the 327 test (R4) and the in-checkout test (R1) on the base branch's `evidence.py`, by writing the tests first. Both fail with `the session never ran it`. That red run is cited in round 1's `## Evidence`.
- `./check.sh` passes: ruff, the formatter, the full pytest run, and `claude plugin validate --strict`.
- `grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py` prints a line from each file.
- The survey (builder; git reads only, free): `git log --all --format=%H --diff-filter=A -- '.sdlc/work/*/build/*.evidence.md'`, then reading each record for a `cd` inside the checkout followed by a bare call. The notes say how many such pairs there are and whether any shows the move carrying (for example, a later relative path that only resolves in the subfolder). If any does, the builder escalates instead of landing (Design).
- The 41 stops (builder; git reads only): the counts by cause, as Design says, in `plan.md`'s notes. Healthy output is a table of the three groups that sums to 41.
- The person's: a diff read confirming that no existing test in `tests/test_evidence_record.py` was edited (R5's "unchanged"). After landing, optionally, the next factory build's behaviour check, a paid run, confirms that a reviewer moving into its change's folder is no longer stopped.

