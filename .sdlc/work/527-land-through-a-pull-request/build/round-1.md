The change is built except for part of R27, which needs test code this branch doesn't have, so I've raised one blocking decision below. The tree works and everything is uncommitted. I have no fully green run of the whole suite: the last had 7,918 passed and 1 failed, a skill 16 bytes over its size limit. I've fixed that since and rerun the suites it touches by name.

## Slices built

1. **The key (R1–R3).** `[git] land` is read from the base branch's commit, and local closes are unchanged.
2. **The tracker (R4–R6).** `propose()` and `proposal()`, with auto-merge by rebase through GitHub's GraphQL mutation.
3. **Proposing (R7–R14).** The refusals, the `Close` commit built without touching a checkout, the leased push, the PR, the record, and reruns from any stop.
4. **Waiting, refreshing and landing (R15–R22).** This includes `--unrecorded` and dropping a proposed change.
5. **The readers (R23–R26, part of R27).** `measured_at`, `_change_base()`, the retrospective, `status` and the board. For R27, only the lifecycle table and `proposal_state()`.
6. **The factory, `pr-check`, the skills and the docs (R28–R31).** R31 is checked in `checks.md`. A second section there checks that R2's five local suites are unedited.

## Tests, and each requirement's broken run

`tests/test_pull_request.py` is new, with 123 tests. I also added tests to `test_skills.py`, `test_land.py`, `test_train.py`, `test_autopilot.py` and `test_board.py`, and extended the pins in `test_modules.py`.

I made the breaks in a scratch copy of the repo rather than in place with Edit, so this tree was never broken. The copy is deleted. Every break below turned its test red:

- **R1:** `config` always printed the key; separately, unknown values were accepted, in `config` and in close.
- **R2:** the early return for `local` removed.
- **R3:** `land` read from the change's own branch; separately, the record ignored once the key went back.
- **R4:** a second `propose` always opened a PR; separately, `withdraw` ignored.
- **R5:** `gh pr merge --auto` used instead of the mutation.
- **R6:** the check for a tracker without the methods removed.
- **R7:** the change's folder left in the `Close` commit.
- **R8:** a wrong `commits=` count.
- **R9:** the text sent differed from the text shown; separately, no cut at GitHub's limit.
- **R10:** each refusal removed in turn: numbers (two ways), remote, rebase-merge, local commits, open deploy, and the local ones.
- **R11:** no renumbering; separately, references not following the new id.
- **R12:** the branch guard removed; separately, the lease replaced by `--force`.
- **R13:** the refusals ignored; separately, `--force`, which overwrote a commit that arrived in between.
- **R14:** the `Close` commit already made not reused; separately, a PR that went unrecorded not looked up. Both breaks survived at first, so I strengthened the tests.
- **R15:** auto-merge never retried; separately, waiting exits 1.
- **R16:** a moved base not noticed; separately, the author date lost.
- **R17:** the conflicting rebase not aborted.
- **R18:** the shape check skipped; separately, trees compared without the replay.
- **R19:** the branch not moved to its merged commit; separately, `landed` not recorded. The second survived at first, so I added a test.
- **R20:** the squash check removed; separately, `--unrecorded` allowed on a good merge.
- **R21:** every shipped change refused; a merged one allowed; a closed PR treated as waiting.
- **R22:** `--check` fetched; separately, a changed deploy not asked again.
- **R23:** spans ended at the landing.
- **R24:** the count back from `commits=` skipped.
- **R25:** the section shown with no such change; separately, the wait always 0.
- **R26:** `status` and the board given no proposal.
- **R27 (the reader):** a closed PR read as open.
- **R28:** each refusal removed in turn (landing, train, autopilot's preview and begin); separately, `git.land` taken out of `CLOSE_KEYS`.
- **R29:** an unmet prerequisite reported as met.
- **R30:** the skill skipping the question without the `asks: false` condition.
- **R31:** no broken run; `checks.md` proves it.

## Test runs

| Run | Result |
|---|---|
| `test_pull_request.py` | 122 passed, 1 skipped |
| The five local suites | 314 passed |
| Skills, maps, defaults and modules | 896 passed |
| The factory's PR-mode tests | 7 passed |
| The board's drawer tests | 11 passed, 1 expected failure |

## `plan.md` and `notes.md`

`plan.md` now covers what the spec doesn't name:
- two more optional tracker methods, `owns()` and `closing()`
- a `told` field in the record
- the refusal in `land --close`
- the kept ref after `--unrecorded`
- what is left of R27

`notes.md` has three open items:
- "fixes #12" in an intent's prose would close that issue when the PR merges.
- `/sdlc:setup` could offer `pr-check`.
- `pr-check` could advise on deleting merged branches.

## Decisions and findings

- DECISION: [blocking: scope] Bring this branch up to date with `main` so I can finish R27? Recommend yes: `tests/lifecycles.py`, `STAGE_LIFECYCLE` and the *Lifecycles* diagrams came with 523, which landed on `main` while I was building.
  - OPTION: bring the branch up to date, then resume me — R27 is finished as written; a trial merge of the 14 files both changed conflicted in two, `closing.py` and `train.py`
  - OPTION: change R27 to: `scripts/run_records.py` gains `PROPOSAL_LIFECYCLE` and `proposal_state()`, tested directly — this round can go to review now; the harness test, the diagram and the `shipped` to `dropped` move become a follow-up, and 523's checks may fail when this lands
  - WHY: I may not rebase or merge, and copying 523's files here would duplicate another change's work
- DECISION: [default: spec] Ask a new question when a proposed change is shipped again? Going ahead with asking.
  - OPTION: ask again — the person sees the new PR text before it is sent; one more question
  - OPTION: treat the first yes as covering it — fewer questions; new content goes out unseen
  - WHY: the first yes was given on different content
- DECISION: [default: spec] Keep two tracker methods the spec doesn't name, `owns()` and `closing()`? Going ahead with both, as optional.
  - OPTION: keep both — a PR can't close someone else's issue, and core never writes GitHub's keyword; a larger tracker interface
  - OPTION: drop `owns()` — one less GitHub read; a change with a number from elsewhere could close a stranger's issue
  - WHY: `Closes #N` acts on whatever issue has that number, and an existing test keeps the keyword out of core
- DECISION: [default: spec] Keep `refs/sdlc/proposed/NNN-slug` after `--unrecorded`? Going ahead with keeping it, and close reports it.
  - OPTION: keep it — the change's folder can still be recovered; one leftover ref
  - OPTION: remove it — nothing left behind; after a squash no commit here holds the folder
  - WHY: a squash merge drops the only commit that held the change's artifacts
- FINDING: 523 is on `main` and its tests check every `*_LIFECYCLE` table, so this change will probably fail the gate once it sits on `main`, until the rest of R27 is built.
- PERSON: run the eight-step trial on a scratch GitHub repo in the spec's Verification, the maintainer. No test here reaches GitHub itself, including whether it refuses auto-merge when nothing blocks the PR (R5).
- PERSON: run or skip the close and drop skills' paid cases (`sdlc.py run-cases`), the maintainer.

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_nothing_local.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_pull_request.py
$ uv run --group dev pytest -q tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py
$ uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -k "pr_mode"
$ uv run --group dev pytest -q tests/test_board.py -k drawer
$ uv run --quiet --script scripts/sdlc.py accept 527
$ ! git grep -n -i "one git push\|core has one push\|plugin's only push,\|like the one push" -- README.md AGENTS.md docs guide skills plugins scripts
$ git grep -n "git\.land" -- README.md AGENTS.md docs plugins scripts skills
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
```

R27 is finished, so all of R1 to R31 is now built on the up-to-date branch (`2e006de7`, which includes 523). The whole suite passes, and everything is uncommitted.

- BUILT: D1: on the branch you had brought up to date, I built the rest of R27: the `shipped` to `dropped` row, the proposal table's own test file, both diagrams, and the new functions' entries in 523's lists.

D5 no longer holds: 523's checks on every `*_LIFECYCLE` table now pass with this change in place.

## What was built
- **Stage table:** `STAGE_LIFECYCLE` now lets `drop` move a change from `shipped` to `dropped`. `drop` still refuses a shipped change with no unmerged pull request.
- **`tests/test_proposal_lifecycle.py` (new):**
  - It builds each state from a real proposal, a real bare remote and the fake `gh`.
  - It runs close on each state, shipped and dropped, and allows only the declared moves.
  - It checks that close takes `refreshes` and `finishes` from the table.
  - It holds an answer per state for each of the 11 functions that read one, and a scan fails on any function not listed.
- **`closing.py`:** in `_question()` and `_check_pr()`, the name `kind` became `step`, because 523's scan read it as a change's stage. Behaviour is unchanged.
- **523's own lists:** the new functions are entered in `tests/test_stage_lifecycle.py` and `tests/test_deploy_lifecycle.py`.
- **Docs:** `docs/PROCESS.md` has the new diagram and the changed stage diagram. `docs/CONTRIBUTING.md` says six tables, with a row for this one, and `AGENTS.md` names it.

The supervisor's two conflict resolutions, in `closing.py` and `train.py`, kept both sides correctly.

## Proof the R27 tests can fail
I made each break in a scratch copy, since deleted. Each turned its test red on its assertion:

| What I broke | Test that went red |
|---|---|
| Removed the `shipped` to `dropped` row | the stage table's `test_each_command_makes_its_declared_moves_and_no_other` |
| `proposal_state()` ignored that something had moved | `test_a_proposal_put_in_a_state_reads_as_it[stale]` |
| Removed the `stale` to `proposed` row | `test_close_makes_its_declared_moves_and_no_other` |
| Close used its own list instead of `refreshes`, then instead of `finishes` | `test_close_goes_on_by_the_table_s_guards`, both times |
| A drop withdrew a pull request already closed | `test_every_reader_says_what_its_cell_does[closed]` |
| Added a reader nobody listed | `test_no_reader_of_the_state_is_left_out` |
| Took one move out of the diagram | `test_every_table_is_drawn_in_the_process_doc` |

R1 to R26 and R28 to R31 were proved in round 1, and their code is unchanged apart from that rename.

## Tests run
- **Full check:** 8,068 passed, 109 skipped.
- **Lifecycle and pull request tests, by name:** 229 passed, 1 skipped.
- **Acceptance checks:** both passed.

## Plan and notes
- **`plan.md`:** its "Not built yet" paragraph now says what was built. `proposal_state()`'s direct tests moved from `tests/test_pull_request.py` to the new file.
- **`notes.md`:** unchanged, with three open follow-ups.

There are no new decisions. Two steps are still yours at the landing:

- PERSON: run the eight-step trial on a scratch GitHub repo in the spec's Verification, the maintainer. No test here reaches GitHub itself.
- PERSON: run or skip the close and drop skills' paid cases (`sdlc.py run-cases`), the maintainer.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 527
$ uv run --group dev pytest -q tests/test_proposal_lifecycle.py tests/test_lifecycles.py tests/test_stage_lifecycle.py tests/test_deploy_lifecycle.py tests/test_pull_request.py
$ uv run --quiet --script scripts/sdlc.py accept 527
$ ! git grep -n -i "five tables" -- docs README.md AGENTS.md plugins/factory/README.md
$ git grep -n "PROPOSAL_LIFECYCLE" -- docs AGENTS.md scripts
```
