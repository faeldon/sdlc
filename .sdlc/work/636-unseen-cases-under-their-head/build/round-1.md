I fixed the nit about results shown under another head. A cases result now counts as seen only if the last landing question showed it under the change's own `Skills' cases` heading. For the docs, I made a different call from the intent: they name `cmd_seed_spec()`, not a `seed-spec` command, because no such command exists. I ran every cited command again, unpiped, and all exited 0. The full gate (`factory.py check 636`) passed on the remote mirror (run 52112003693). The run the script refused was my deliberate broken run from the proof step.

## What changed

**Slice 1: `unseen_cases()` reads only its own heading** (`plugins/factory/scripts/landing.py`)
- Before, a result counted as seen if its line appeared anywhere in the change's recorded block. That included the approver's `Shown at landing` notes, findings and nits, so the same words written by an agent counted as seen.
- Now it splits the recorded block with `block_items()` and keeps only items under the `Skills' cases` heading. It then compares each result line, minus its leading `  - `, against those items.
- With no record, or no entry for the change, every result is still unseen.
- The docstring now says this.
- New test in `tests/test_land.py`, `test_a_cases_result_is_seen_only_under_its_own_head` (marked `portable`). The same `skipped: declined at landing` line is:
  - unseen when it sits under `Shown at landing:`
  - seen when it sits under `Skills' cases (…)`
  - unseen with no record or an empty entry.
- **Red first:** against the old code it failed on its first assertion (`assert [] == ['skipped: declined at landing']`).

**Slice 2: the three docs**
- `AGENTS.md` (*The factory*), the factory README (*Mechanism*, `agent`'s line) and `landing.py`'s module docstring now say:
  - `agent` is still the one place the factory runs a `claude` session;
  - that includes a seed's spec draft (`cmd_seed_spec()`) and autopilot's sessions (`cmd_autopilot_agent()`);
  - each runs through `_claude()`.
- Rewording AGENTS.md pushed the rest of its paragraph over the line length, so I rewrapped it to the end of the paragraph. The words are unchanged.

## Proof that the test can fail
- **R1 (Outcome 1, a result is seen only under `Skills' cases`):** I changed `seen` to `{item for head, item in items}`, which drops the heading filter. The new test then failed on `assert unseen(elsewhere) == [result]` (`assert [] == […]`). I restored the line with Edit and the test passed again (1 passed).
- **R2 (Outcome 2, the docs):** prose only, with no test. A reviewer checks it by reading the diff.

## Tests run
- The new test on its own: 1 passed.
- The new test plus the four existing tests about unseen results and the land blocks (`tests/test_land.py`, `tests/test_train.py`), with `tests/test_modules.py` and `tests/test_nothing_local.py`: 226 passed.
- `ruff check` on the two Python files: clean.
- Full gate: passed on the remote mirror. It warned that the mirror's Actions budget runs out today, before the month resets; raising it by $163 would cover the rest of the month.

## Doc restatements
`git grep` across `docs`, `README.md`, `plugins` and `AGENTS.md` found three places that say where the factory runs `claude`. All three are updated. No `plan.md`, nothing left in `notes.md`.

## Decisions and findings

- FINDING: There is no `seed-spec` command. `factory.py agent --task spec <seed id>` reaches `cmd_seed_spec()` (in `cli_agent`), and autopilot's tasks reach `cmd_autopilot_agent()` the same way. Both call `_claude()`, so "agent is the one place" was already true as a command; what the docs left out is the two functions behind it. The intent missed the autopilot one.
- DECISION: [default: spec] Name the functions behind `agent` rather than a command called `seed-spec`? Going ahead with the functions unless told otherwise.
  - OPTION: keep `agent` as the one place and name `cmd_seed_spec()` and `cmd_autopilot_agent()` beneath it, each through `_claude()` — accurate, and covers autopilot too; goes slightly past "nothing else changes"
  - OPTION: write `agent` and `seed-spec`, as the intent asks — matches the intent's words; names a command that doesn't exist and still leaves out autopilot
  - WHY: there is no `seed-spec` subcommand; both sessions are reached through `agent`

- UNTESTABLE: R2: the doc wording has no test the repo can run; a reviewer checks it by reading.
- SKIP REVIEW: behaviour: the one code change is the filter in `unseen_cases()`, which the new test covers both ways, and the rest of the diff is doc prose that changes nothing a user runs

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head
$ uv run --group dev pytest -q -n 1 tests/test_land.py::test_a_cases_result_is_seen_only_under_its_own_head tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal "tests/test_train.py::test_begin_leaves_out_a_change_whose_cases_result_the_question_never_showed" tests/test_train.py::test_begin_refuses_a_batch_whose_every_change_has_an_unseen_cases_result tests/test_modules.py tests/test_nothing_local.py
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 636
```
