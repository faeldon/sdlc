---
id: 537
slug: review-a-teammates-pull-request
kind: plan
created: 2026-12-22
updated: 2026-12-22
---

# 537 — The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes · plan

> The builder's plan, written after reading the code; updated when the build departs from it.

## Files to change

**Code**

- `scripts/pull_review.py` (new): the mechanism, bound to `sdlc.py`'s names as `upstream.py` is.
  Read, render, post, clear, and the record.
- `scripts/sdlc.py`: the module's loader and the `review-pr` command. `_docs_applies()` takes an
  optional list of the tree's files. The half of `_context_report()` that works on changed rows
  becomes `_context_of()`.
- `scripts/trackers/github.py`: `pull()`, `review()`, `reviewed()`, and the one `git fetch`.
- `scripts/retro.py`: `SKILL_RUNS` gets the new skill, as `outside`.
- `skills/review-pr/SKILL.md` (new).
- `agents/reviewer.md`, `agents/security.md`, `agents/docs.md`: a short section each.
- `skills/close/SKILL.md`: one sentence, which said the plugin never approves a pull request.

**Reused as they are:** `_git()`, `_git_env()`, `_config_at()`, `_docs_list_at()`, `risk_paths()`,
`_remove_workspace()`, `PASS_SAID`, `closing._main_lock()`, the tracker's `login()` and
`upstream_unavailable()`.

**Tests**

- `tests/conftest.py`: the fake `gh` lists and takes reviews.
- `tests/test_pull_review.py` (new); `tests/test_pull_request.py` (the never-merges test).
- The lists in `tests/test_modules.py`, `test_windows.py`, `test_sdlc.py`, `test_work_folder.py`
  and `test_skills.py`.

**Docs:** `AGENTS.md`, `docs/REFERENCE.md`, `README.md`, `docs/CONTRIBUTING.md`,
`docs/FEATURES.md`, `docs/PROCESS.md`; `checks.md` in the change folder.

**Where this departs from the spec's design**

- `_base_tree()` is left alone, with no shared helper. `landing.py` holds a copy that
  `tests/test_windows.py` pins to it, so sharing one would edit the factory's landing for nothing.
  The module makes its own tree with `_git_env()`: the same `read-tree` and `checkout-index`.
- `pull()` is called twice when reading: once with no refs, so a refused pull request is never
  fetched and its number is known, then with the two refs core names.

**Beyond the spec's list, after round 1's review**

- `--post` also refuses a pull request pointed at another base, or with auto-merge turned on, since
  it was read (D2). R19 names three changes; these two change what was reviewed or asked too.
- `Where:` also takes a range, and a stale doc line is told by its number, never its text.

## Work order

1. **Read.** The tracker's `pull()`, the workspace, the refusals, the tree and the command
   (R1, R3 to R6, R10's reading half). The module joins the test lists here (R24).
2. **Choose the reviewers.** `_docs_applies()`'s file list, `_context_of()`, `passes` and `context`
   (R8, R9).
3. **Render.** The draft's parser, the diff's lines, the payload, the keys, the question
   (R10 to R15).
4. **Post.** `review()`, `reviewed()`, the record, `--post`, `--clear`, `posted` (R2, R7, R16 to
   R20).
5. **The skill and the agents** (R21 to R23, R25).
6. **The docs and `checks.md`** (R25, R26).

## Tests

In `tests/test_pull_review.py` unless another file is named.

| Requirement | Proof |
|---|---|
| R1 | the JSON, `pull.md`, `diff.patch` and `tree/` against a pushed branch; a base that moved on |
| R2 | `test_the_plugin_never_names_a_merge_or_a_review` in `tests/test_pull_request.py` |
| R3, R4 | one parametrized refusal test; own pull request against a teammate's `NNN-slug` branch |
| R5 | status, `HEAD`, index, worktrees and every ref compared around read, render and post |
| R6 | a symlink out of the repo, nested instruction files in any case, a `.claude/` folder |
| R7 | post, `--clear` and a second read |
| R8 | four combinations; a pull request that empties `sensitive` and `[docs]` |
| R9 | the existing tests of `_passes_report()`, `_docs_applies()` and `context` |
| R10 | the same diff under a plain and a hostile text |
| R11 to R15 | what the fake `gh` is sent, or the refusal, for each kind of draft |
| R16 to R20 | the fake's recorded calls and reviews around each post; R19 with a new base and auto-merge turned on too |
| R21, R23 | `tests/test_skills.py` |
| R22 | the existing agent tests in `tests/test_skills.py` |
| R24 | `test_modules.py`, `test_windows.py`, `test_sdlc.py`, `test_work_folder.py` |
| R25, R26 | `checks.md`, sections *Agents* and *Docs*; `tests/test_feature_map.py` |

## Rollback

`git revert` covers the code, the skill and the docs. It doesn't cover:

- **A posted review.** GitHub never deletes one. A review that requested changes or approved can be
  dismissed on the pull request's page; a comment stays.
- **What is in the git common dir:** `sdlc-review/` and `sdlc-reviews.json`. Nothing else reads
  either. `rm -r "$(git rev-parse --git-common-dir)"/sdlc-review*` removes both.
