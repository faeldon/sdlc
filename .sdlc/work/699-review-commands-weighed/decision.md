DECISION: READY

**Why:** The change is documentation only. It sets four overlap markers in `docs/FEATURES.md` to `keep` and adds the change's own `evaluation.md`, `notes.md` and `checks.md`. No code or skill changed. Both round-1 reviews are PASS with no open Critical, High or Medium findings, and the gate is green. The `/sdlc-factory:build` keep is the weakest verdict. The evaluation says so and says what would settle it. `decisions.md` doesn't exist, so no decision is open.

**Open items**
- None. The code reviewer's one nit is about `evaluation.md` wording: the two agents have different triggers. It is minor.

**Decisions to confirm**
- None.

**Acceptance checks that could fail in a train**
- **`## The four weighed overlaps are marked keep`:** It should not compare against `"$SDLC_BASE"`. It asserts a state the change sets, and a diff against the base wouldn't say that. Its first `grep -qF` is the fragile part. It matches the whole `/sdlc:ship` clause, including `command:ship (unevaluated), command:steward (unevaluated)`. A stacked change that evaluates either of those would fail this check though this change is right. The `FEATURES.md` entries are single lines, so a rewrap is not the risk here. Narrow that first grep to `` `command:code-review` (keep) `` on the `/sdlc:ship` line, or keep the clause but drop the two neighbours. I can't edit, so the person or builder does it before a train.
- **`## The evaluation gives a keep verdict on each overlap`:** Leave it as it is. It already greps the whole file with `grep -qzE` and `[[:space:]]+`, so a rewrap can't break it. It reads only this change's own `evaluation.md`, so a stacked change can't affect it. A `"$SDLC_BASE"` comparison would add nothing.

- SHOWN: the first marker check ties the `/sdlc:ship` clause to the `unevaluated` state of `command:ship` and `command:steward` — a stacked change that evaluates either would fail the check though this change is right.
- SHOWN: the `/sdlc-factory:build` keep rests on one run per case, and `/code-review` found a known bug that the factory's code reviewer missed — the evaluation calls it a lead, not a verdict.
- SHOWN: the built-ins' text came from the 2.1.352 binary, and `/simplify`'s purpose is stated as unknown — read the evaluation's limits section.

**For the person at ship**
- Look first at the four marker lines in `docs/FEATURES.md` (lines 98, 120, 165 and 167) and at `evaluation.md`.
- No published interface is touched. The overlap marker's grammar is used as it stands.

- IMPACT: none — only docs and a feature-map marker changed, and nothing anyone receives is different.

**Undone items**
- UNDONE: [bug] `/sdlc:review-pr` pre-approves `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py review-pr *)`, which covers `--post`, and `--render` prints the key for each verdict (`pull_review._rendered()`). So only the skill's own question stands between text planted in a pull request and an approval posted under the person's login. 537's spec accepted that; leaving `--post` out of the rule would let Claude Code's own prompt guard it. → seed: Leave `--post` out of `/sdlc:review-pr`'s pre-approved Bash rule. It doesn't start `pre-existing:`, so it can't be filed as a bug.
- UNDONE: [bug] `cmd_tell()`, `cmd_answer()` and `cmd_decisions()` in `factory.py` each read and rewrite `decisions.md` with no lock. `cmd_answer()`'s and `cmd_decisions()`'s docstrings say another writer of the same ledger needs one first, which only autopilot's loop keeps; `cmd_tell()` runs mid-run, at `stage: build`, beside the supervisor's `decisions`, and its docstring says nothing of a lock. → seed: Lock the `decisions.md` read-and-rewrite in `cmd_tell()`, `cmd_answer()` and `cmd_decisions()`. It spans several commands and needs a design choice about the lock.
- UNDONE: [nit] `panel_reading()` loads the base branch's `factory.toml` a second time (`base_config()`) for the `[light]` values `_base_panel()` already set into `cfg` in `load_config()`, so its floor always matches `light_reviewers(cfg)` and `REFUSED_UNFLOORED` can't be reached from its callers. → nit: plugins/factory/scripts/factory.py: `panel_reading()` reloads the base config for `[light]` values `cfg` already holds {factory S low}
- UNDONE: [nit] `train._bring_up_behind()` runs all of `landing._behind_base()`'s git reads (a merge base and a `diff --name-only` as well as the count) and uses only the count; and `_landing_hashes()` has `_tree_hashes()` read and hash every changed path, ignored gate output included, before `landing._unlanded()` drops the ignored ones. → nit: plugins/factory/scripts/train.py, plugins/factory/scripts/factory.py: `_bring_up_behind()` and `_landing_hashes()` do git reads and hashing they then discard {factory S low}
