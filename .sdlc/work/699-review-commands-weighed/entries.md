# 699-review-commands-weighed — entries

## [2026-12-30-44] [idea] Leave `--post` out of `/sdlc:review-pr`'s pre-approved Bash rule. It doesn't start `pre-existing:`, so it can't be filed as a bug.

Left undone by 699-review-commands-weighed, carried forward when it landed: [bug] `/sdlc:review-pr` pre-approves `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py review-pr *)`, which covers `--post`, and `--render` prints the key for each verdict (`pull_review._rendered()`). So only the skill's own question stands between text planted in a pull request and an approval posted under the person's login. 537's spec accepted that; leaving `--post` out of the rule would let Claude Code's own prompt guard it.
See .sdlc/work/699-review-commands-weighed/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-45] [idea] Lock the `decisions.md` read-and-rewrite in `cmd_tell()`, `cmd_answer()` and `cmd_decisions()`. It spans several commands and needs a design choice about the lock.

Left undone by 699-review-commands-weighed, carried forward when it landed: [bug] `cmd_tell()`, `cmd_answer()` and `cmd_decisions()` in `factory.py` each read and rewrite `decisions.md` with no lock. `cmd_answer()`'s and `cmd_decisions()`'s docstrings say another writer of the same ledger needs one first, which only autopilot's loop keeps; `cmd_tell()` runs mid-run, at `stage: build`, beside the supervisor's `decisions`, and its docstring says nothing of a lock.
See .sdlc/work/699-review-commands-weighed/notes.md in its commit.
Raised 2026-12-30.

## [2026-12-30-46] [nit] `panel_reading()` reloads the base config for `[light]` values `cfg` already holds

Left undone by 699-review-commands-weighed, filed as a nit when it landed: [nit] `panel_reading()` loads the base branch's `factory.toml` a second time (`base_config()`) for the `[light]` values `_base_panel()` already set into `cfg` in `load_config()`, so its floor always matches `light_reviewers(cfg)` and `REFUSED_UNFLOORED` can't be reached from its callers.
See .sdlc/work/699-review-commands-weighed/notes.md in its commit.

Theme: factory
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 699-review-commands-weighed

## [2026-12-30-47] [nit] `_bring_up_behind()` and `_landing_hashes()` do git reads and hashing they then discard

Left undone by 699-review-commands-weighed, filed as a nit when it landed: [nit] `train._bring_up_behind()` runs all of `landing._behind_base()`'s git reads (a merge base and a `diff --name-only` as well as the count) and uses only the count; and `_landing_hashes()` has `_tree_hashes()` read and hash every changed path, ignored gate output included, before `landing._unlanded()` drops the ignored ones.
See .sdlc/work/699-review-commands-weighed/notes.md in its commit.

Theme: factory
Paths: plugins/factory/scripts/train.py, plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 699-review-commands-weighed
