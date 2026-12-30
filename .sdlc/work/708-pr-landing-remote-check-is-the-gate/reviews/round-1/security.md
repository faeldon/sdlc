VERDICT: PASS

## Notes

No Critical or High findings. The change lowers what runs locally only where the base branch has opted in. It fails closed wherever GitHub's answer is missing or can't be read. And it adds no new write to GitHub and no new push path.

**Trust boundaries and STRIDE**

1. **Where the mode comes from.** `landing.gate_checks()`, `closing._say_pr_gate()` and `cmd_pr_check()` all read `pr_checks` from the base branch's committed config, never from the change's worktree. The mode is recomputed on every reading and never stored in the train's state. A direct train (`way: direct`) and `land = "local"` both turn it off. A config that won't parse gives `[]`, which means the full gate, and `_base_land()` then refuses it. A change can't lighten its own gate this way (tampering and elevation of privilege are closed).
2. **What GitHub says about a pull request** (`statusCheckRollup`, the rules endpoints). This is treated as untrusted:
   - `pr_gate()` gives `unknown` when the head isn't the `pushed` sha, the state can't be read, or `check_runs` isn't a dict.
   - Any word outside `PR_CHECK_STATES` is coerced to `unknown`.
   - Only a full set of `passing` checks gives `passed`, and `missing` or `unknown` never does.
   - A check run and a commit status with the same name are combined, and a single failure is enough for `failing`. So a commit status someone posts as success can't hide a real failing or pending run.
   - A merge while any check isn't passing (an admin bypass, or a rule that changed) is stopped and never finished (R7).
3. **The `required_checks()` reads.** They are GETs only, through `gh api` with an argument list. The branch name is percent-encoded (`quote(base, safe="")`), so it can't inject into the path. An unreadable ruleset or protection gives `unknown`, and `pr_refusals()` refuses that like `unmet`. When GitHub can't be read, `cmd_pr_check` passes `unread` along, which also gives `unknown`.
4. **Text written into the gate record** (`_pr_red_attempt`). Check names in the red lines come from the base's `pr_checks` (the keys of `shown["pr_checks"]`), not from names GitHub returns, so a hostile workflow can't add record lines. The attempt is vouched before it is written (`factory._vouch`), so a hand-written `Scope: pr` attempt still reads as forged.
5. **Leak scan before every push.** Under the mode, the `leaks` branch still comes before the new scan-only pass in `_gate_step` (factory.py ~8245). A leak is red with nothing run, as before. A re-proposal needs a new covering tip PASS, so the leak scan runs again before close pushes again.
6. **Destructive operations.** R10 is stricter than before: `ejecting()`, `--eject` and `--stop` never reset the branch of a change whose pull request is open (`reproposes`). Nothing new is merged, approved, or changed on GitHub.

**Medium**

- **The gate now runs a workflow the change itself can edit.** `plugins/factory/scripts/landing.py`, `gate_checks()`, together with `[git] pr_checks`.
  - For `pull_request` events, GitHub runs the workflow from the PR's merge ref. So a change, including a builder's model output, that edits `.github/workflows/*.yml` can rename, skip or empty the job behind a named check. `if: false` gives `SKIPPED`, which `PR_PASSED` and GitHub's required-check rule both count as passing.
  - That job would still report `passing`. The ruleset is satisfied unless it pins the check's source app (`integration_id`), and `ruled_checks()` doesn't look at that field.
  - This is the same kind of exposure as today's local gate, which runs the change's own `./check.sh`. It is visible in the diff, and the review panel sees it, so it doesn't block this change.
  - **Fix:** in REFERENCE.md's *The pull request's checks as the gate*, advise hosts to:
    - list `.github/workflows/` in `[review] sensitive` (or `[autopilot] guards`), so a change that edits its own gate is reviewed in full and never approves itself;
    - pin each required check to GitHub Actions in the ruleset.
  - A later change could have `pr_gated()` fall back to the full local gate when the stack touches the workflow paths.
- **The ruleset is only read when the landing starts.** `pr_refusals()` reads `required checks` at `land-check` and `train --begin`, not at each `wait`. If someone removes the rule mid-train, auto-merge can merge a red change onto the remote base. R7 then stops the train instead of finishing it, but the code is already on the base. The person controls the ruleset, so this is Low to Medium. **Fix:** document it, or re-read `required_checks()` in `_pr_waiting` before reporting `waiting` (it is GET-only and cheap).

**Low**

- `required_checks()` reads `"not enabled" not in said` as "classic protection has no required checks". Any other error that happens to contain that phrase would also be read as whole. This is unlikely, and the effect is limited to classic protection. Matching the 404 more tightly would be more robust.
- In `pr_gate()`, `answer.get("head")` is safe only because the earlier checks short-circuit on a falsy `answer`. It is correct but fragile.

- NIT: docs/REFERENCE.md:576: the `pr_checks` section should tell a host to pin each required check's source in the ruleset and to list `.github/workflows/` as `[review] sensitive`, since the PR's own workflow runs the gate {docs S med}

**Done well:** every GitHub reading fails closed, and `pr_gate()` is pure and tested as portable. The mode is read from the base branch, never stored. The stricter rule (never reset an open pull request's branch) is right. The new red record goes through the same vouching as every other gate record. A shared `_listed_tip()` fixes R14's `ls-remote` prefix bug in both callers.

**What I read and ran:**
- `intent.md`, `spec.md`, `decisions.md` (D1 is a wording default with no security impact) and `build/round-1.gate.md`. The gate was PASS: `./check.sh --round --remote`, `Scope: round`.
- The full diff of:
  - core: `scripts/trackers/github.py`, `scripts/closing.py`, `scripts/sdlc.py`, `scripts/run_records.py`;
  - factory: `plugins/factory/scripts/{factory,landing,train}.py`;
  - docs: REFERENCE.md.
- `_read()` (it returns stderr text, never None), `checks_state()`, and `pr_refusals()` / `_pr_reading()`.
- The `required checks` refusal tests in `tests/test_land_pr.py`, the leak-branch order in `_gate_step`, and this repo's `.sdlc/config.toml` (`check = "./check.sh"`).

I ran no tests and not the gate.
