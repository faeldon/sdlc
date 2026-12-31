VERDICT: PASS

## Notes

I found nothing Critical or High. This change adds one write on GitHub: `allow-auto-merge` turns on the repo's *Allow auto-merge* setting. That write is narrow, guarded in the script, and backed by GitHub's own check of the account's rights.

**Where untrusted input comes in (STRIDE):**
- **Text GitHub sends back** (rules, protection, the account's role, repo settings) is now read by `merge_requirements()`, `_pr_defaults()` and `cmd_allow_auto_merge()`.
  - Review counts go through `_count()`, which rejects booleans and anything that isn't a whole number.
  - A role counts only if it is one of `sdlc.ROLES`.
  - The branch name goes into the API path through `quote(base, safe="")`.
  - None of it reaches a shell: `_gh()` passes a list of arguments, with no `shell=True`.
  - Output is JSON on stdout. I found no way to tamper with it or inject anything.
- **The checkout's config** is read by `direct_unchosen()`, with no git and no network, like `land_unchosen()`.
  - Close and `pr-check` still read `direct` from the base branch (`direct_reading()`), so a change's own branch can't widen who may land directly.
  - `"none"` returns nothing offered before any role is read.
- **Who may take the new action:**
  - `allow-auto-merge` refuses unless the tracker is GitHub's, GitHub can be read, and the account is an admin. Even then, GitHub's answer to the write decides.
  - It is in neither `READ_ONLY` nor `ALLOW_RULES`. Only setup's `allowed-tools` holds its rule.
  - `test_only_setup_turns_auto_merge_on` checks that no other skill or side file, the hook, close, the landing modules, `updates.py` or the factory's scripts names the command or the tracker method.
- **Is turning auto-merge on a real exposure?** No. The setting only lets a pull request merge once GitHub's own requirements pass. It bypasses no required check or review, and anyone with write access can already merge by hand. Setup adds or loosens no ruleset or protection.
- **Read-only paths:** `pr-check` (with or without `--setup`) still makes only GET and GraphQL calls. `test_pr_check_makes_no_call_that_writes` checks the call log, on a protected branch where every read runs.

**Medium / Low:**
- **Low: the repo isn't named in the yes.** `{owner}/{repo}` is filled in by `gh` from the checkout's remotes. With several remotes (a fork with an `upstream` remote, say), `gh` may pick a repo the person didn't expect, and the yes's preview doesn't name it. The role read and the read-back go to the same repo, so the account must still be an admin there. Every tracker call already works this way, so this is not new to this change. A fix would be to have `pr_defaults` carry the resolved `owner/repo` and name it in the clause.
- **Info: the yes is enforced in prose only.** "Run it only when the chosen yes carried the clause" is held by the skill's instructions, and the `allowed-tools` rule lets the command run without a prompt during setup's turn. This is tolerable here: the script's admin check limits the harm, the setting is one checkbox to undo, and the spec states the limit (R9, *Contracts touched*).
- **Info: `pr-check` now makes more calls.** Plain `pr-check` now makes extra GET requests on every run (D3). That costs a few seconds and exposes nothing. It is worth knowing for `land-check` and `train --begin`.

- NIT: skills/setup/drafts.md:282: the auto-merge clause's preview names "the whole repo" but not which repo `gh` resolved; name the `owner/repo` so the yes covers a named target {robustness S med}

**What's done well:**
- The write is its own command, outside `pr-check`, so the read-only paths stay read-only.
- Core still never calls `gh` itself.
- The command reads the setting back after the write and exits 1 unless it is on (D2), so a write that didn't take never counts as success.
- `"none"` short-circuits before any role is read.

**What I checked and ran:**
- Read the intent, spec, `decisions.md`, the gate record (PASS, `Scope: round`), and the diff of `scripts/` and `skills/`, plus `tests/fake_gh.py` and `tests/test_skills.py`.
- Grepped for leftover callers of the removed `required_checks()` (none) and for any caller of `allow-auto-merge` / `allow_auto_merge(` outside setup (none).
- Ran, in the foreground with one worker: `tests/test_skills.py::test_only_setup_turns_auto_merge_on` plus the `pr-check` and auto-merge tests in `tests/test_pull_request.py`. All 25 passed.
