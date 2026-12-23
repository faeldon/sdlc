VERDICT: CHANGES

- CHANGE: scripts/pull_review.py:509: `_moved()` checks only state, head and login before the post, so an approval can go to a diff nobody reviewed. The reviewed diff depends on the base as well as the head. A pull request's author can open it against a side branch that already holds bad commits, so `diff.patch` looks harmless. While the reviewers run or the person reads the draft, they retarget it to the protected branch, and the head doesn't change. `--post` then sends `APPROVE` under the person's login for commits the reviewers never saw. Auto-merge has the same gap: turned on after the reading, an approval may merge the pull request though the question never said so. I ran `_moved()` on a pull request read with base `stack` and auto-merge off, now at base `main` with auto-merge on, and it returned `None` (nothing moved). Fix: in `_moved()`, refuse when `now["base"] != got["base"]`, and when `now["auto_merge"]` is true and `got["auto_merge"]` isn't, each saying to read it again. Add `retargeted` and `auto-merge` cases to `test_a_pull_request_that_moved_is_refused`.

## Notes

**Rating.** I rate the finding High because it needs a teammate acting in bad faith and a window of minutes. The result would be an approval in the person's name, possibly followed by a merge.

**Medium, already approved in the spec, so not a change.** The session reads hostile files itself in Step 2, while holding `Write` and a `review-pr *` rule that covers `--post`, both without a prompt.
- `--render` gives that same session the approve key. If the pull request's text steered the session, only the skill's words would stand between it and a post.
- R21 and *Contracts touched* accept this, on the precedent of `/sdlc:bug`'s `upstream *`.
- An approval weighs more than a filed issue. If it is revisited, the fix is to leave `--post` out of the granted rules, so the harness asks once more.

**Low**
- NIT: scripts/pull_review.py:146: names are compared with `.lower()`, but a case-insensitive APFS disk also folds `ſ` to `s`. On this machine a file named `AGENTſ.md` opens as `AGENTS.md`, and `_inert()` left it unrenamed. Use `.casefold()` here and on line 145 {robustness S med}

**Info**
- Changed path names reach the session's JSON as the author wrote them. The module's docstring says so, and they choose nothing but the passes.
- `checkout-index` can run a smudge filter the person has configured, as any checkout does. LFS is skipped. I read this in the code and didn't test it.

**What is done well**
- The pull request's reference is matched strictly, and its number is the only part used in a path.
- The fetch names its refspecs, moves no tracking ref, runs no hook and never asks for a password.
- Symlinks are written as plain files, so a link to a private file can't be followed and quoted.
- The diff ignores external diff and textconv commands.
- The passes come from the local base branch's config, so a pull request can't lighten its own review.
- The key covers the repo, number, head, verdict, body and comments. The post is recorded before it is sent, and a stopped one is looked for only among the login's own reviews.
- The three reviewers keep `Read`, `Grep` and `Glob` alone.
- I saw no secret in the code I read, and the change adds no dependency.

**What I checked and ran**
- I read the intent, spec, decisions, `scripts/pull_review.py`, the skill, and the diff of the scripts, agents, `AGENTS.md`, the reference, `tests/conftest.py`, `tests/test_pull_request.py` and `tests/test_skills.py`. I listed the tests in `tests/test_pull_review.py` by name only.
- The gate record says PASS, exit 0, `Scope: round`. The part I read shows no test count.
- `uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_pull_review.py`: 83 passed.
- An inline Python check of `_moved()` and `_inert()` gave the two results above.
- Several commands first exited 75 for lack of slots. Each ran on its second try.
