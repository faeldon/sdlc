# Notes

> Improvements the comparison turned up in today's code, each an unticked line for the landing to
> file. Each was checked again against `main` at `4bb6f11d` before it was written.

## Seeds

- [x] [bug] `/sdlc:review-pr` pre-approves `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py review-pr *)`, which covers `--post`, and `--render` prints the key for each verdict (`pull_review._rendered()`). So only the skill's own question stands between text planted in a pull request and an approval posted under the person's login. 537's spec accepted that; leaving `--post` out of the rule would let Claude Code's own prompt guard it. → seed: 2026-12-30-44
- [x] [bug] `cmd_tell()`, `cmd_answer()` and `cmd_decisions()` in `factory.py` each read and rewrite `decisions.md` with no lock. `cmd_answer()`'s and `cmd_decisions()`'s docstrings say another writer of the same ledger needs one first, which only autopilot's loop keeps; `cmd_tell()` runs mid-run, at `stage: build`, beside the supervisor's `decisions`, and its docstring says nothing of a lock. → seed: 2026-12-30-45
- [x] [nit] `panel_reading()` loads the base branch's `factory.toml` a second time (`base_config()`) for the `[light]` values `_base_panel()` already set into `cfg` in `load_config()`, so its floor always matches `light_reviewers(cfg)` and `REFUSED_UNFLOORED` can't be reached from its callers. → nit: 2026-12-30-46
- [x] [nit] `train._bring_up_behind()` runs all of `landing._behind_base()`'s git reads (a merge base and a `diff --name-only` as well as the count) and uses only the count; and `_landing_hashes()` has `_tree_hashes()` read and hash every changed path, ignored gate output included, before `landing._unlanded()` drops the ignored ones. → nit: 2026-12-30-47
