VERDICT: PASS

## Notes

**What I checked, starting from the trust boundaries.**

- **`--repo`, from the session to a GitHub API path.** The value is chosen by the model in setup's Step 5 and lands in `gh api -X PATCH repos/<repo>`. `GITHUB_REPO_RE` (`scripts/sdlc.py:16819`) is checked with `fullmatch` before any `gh` call. It only allows the characters `[A-Za-z0-9-]` in the owner and `[A-Za-z0-9._-]` in the name, and refuses a name of `.` or `..`.
  - No `/`, `?`, `#`, `%`, `{` or space can get through. So no traversal to another endpoint, no query string, and no `{owner}` placeholder that `gh` would fill in.
  - The value is one argv element and no shell is involved, so a name starting with `-` can't become a flag.
  - The new parametrized test proves no call is made for `a/b/c`, `../x`, `x`, an empty value, `x/..` and `x/y z`.
- **Tampering or spoofing of the write's target.** The old PATCH sent `repos/{owner}/{repo}`, which `gh` fills in fresh on every call. The new one sends the name the yes approved. Before any write, `cmd_allow_auto_merge` checks that name against `nameWithOwner` from the same settings query `gh` just ran, ignoring case. It refuses before the already-on check, so a mismatch can't come back as `changed: false`.
  - The write can only go to a repo that both the person's yes and `gh`'s current resolution name.
  - A model can't redirect it by passing another repo: that is refused whenever `gh` resolves something else.
- **GitHub's reply as untrusted input.** `nameWithOwner` is kept only when it is a non-empty string, and otherwise becomes None. A None name means no clause is offered (R3) and the write is refused, so a malformed reply can't turn into an offer or a write.
- **Elevation and destructive scope.** No new `allowed-tools` rule. The existing `allow-auto-merge *` rule covers `--repo`, and `SKILL.md` is untouched. The admin check, the GitHub-tracker-only check and the one-setting scope are unchanged. The write is still behind setup's one yes, and the preview now names the repo and says git can't undo it.
- **Writing with no commit (R8).** This widens when the write may run, from "after `setup-commit`" to "whenever the chosen yes carried the offer". The person approved that write by name, and it doesn't depend on the local commit, so it adds nothing they didn't agree to.
- **Secrets and dependencies.** No secrets in the code, tests or artifacts. The fake uses the neutral `acme/reopen-drafts`. No new dependency, and no new subprocess path.
- **Gate.** `build/round-1.gate.md` is green: `./check.sh --round --remote`, scope round, exit 0. I didn't run the gate.

**Low, not this change's subject but in its diff.** `scripts/trackers/github.py:788`: the diff takes `AttributeError` out of the `except` in `pull()`, which `/sdlc:review-pr` uses. The base commit `a56b3822` has it, and the intent, spec and build record don't mention removing it.

Without it, a malformed `gh pr view` reply, such as a string `author` or a non-string `state`, crashes the command with a traceback instead of returning `{why}`. That's a robustness regression, not an exploitable one: GitHub's own replies have those shapes. It looks like a stray edit.

- NIT: [correctness] scripts/trackers/github.py:788: the diff drops `AttributeError` from `pull()`'s `except` with no requirement asking for it, so a malformed reply (say a string `author`) raises instead of returning `{why}`; put it back {robustness S med}

**Done well.**
- The spec rejected re-deriving the name from `git remote -v`, which would have duplicated `gh`'s resolution rules and could have named one repo while writing to another. It reads the name from `gh`'s own query instead.
- The mismatch check runs before the already-on check.
- The name is validated before any network call, with the edge cases tested.
