VERDICT: CHANGES

- CHANGE: tests/remote_gate.py:325-338: The helper never checks that the mirror is private. The whole case for a push with no question in front of it rests on that (spec, *Contracts touched*: "It goes only to that private mirror"), and so does the rule that run records never reach a public repo. `attempt()` accepts any `<owner>/<name>` in `git config gate.mirror`. If that names a public repo, every round pushes to it a commit of the worktree as it stands: the uncommitted change folder, with its `runs/*.sessions`, `costs.jsonl` and the agents' drafts, plus any untracked file that isn't ignored. This repo's public `origin` counts, since the shape check accepts it and the person's `gh` login can push there. It also dispatches a run whose logs are public. Deleting the ref afterwards doesn't undo it: anyone fetching `refs/gates/*` during the run gets the commit, and GitHub keeps the objects reachable by sha. Three ways it happens: a typo, a mirror later made public, or a builder session (which has `Bash`) running `git config gate.mirror`. Fix: once the mirror is read and before `scratch_commit()`, ask `gh api repos/{mirror} --jq .private` and raise `Fallback("the gate mirror is not a private repo")` unless it prints `true`. Add a test: the stand-in `gh` answers `false`, and the run exits 75 with the bare mirror receiving nothing (the R3 test's shape). Also have *The round gate off this machine*, step 3, say the mirror must be private and that the gate refuses one that isn't.

- DECISION: [default: policy] Add `tests/remote_gate.py` to `[review] sensitive`? Assuming yes.
  - OPTION: yes — it is the only code in the repo that pushes with the person's `gh` credential and nothing asking first, and its exit is what the round gate reports. A later change that points its push somewhere else, or makes `shard` always pass, gets the deep review, as edits to `check.sh` and the workflows already do. Cost: one more path that triggers the deep review.
  - OPTION: no — the landing's full local `./check.sh` still judges what lands. Cost: changes to the push and credential code get only the ordinary review.
  - WHY: the config's own reason for listing `check.sh` and `.github/workflows/` ("the gates themselves") covers this helper too, and it adds a credentialed push those paths don't have.

## Notes

**Trust boundaries reviewed (STRIDE):**
- the `git config gate.mirror` value;
- the person's `gh` credential, handed to `git push` through `credential.helper=!gh auth git-credential`, with other helpers cleared first;
- the scratch commit's content leaving the machine;
- the dispatch inputs reaching a runner's shell;
- runner logs and `gh` output coming back into a gate record, which is committed and later public;
- code from the scratch commit running on the runner with the workflow's token.

**Medium / Low / Info:**
- Low: `gate.yml` uses `setup-uv` with `enable-cache: true`. The job runs on `main`'s ref and executes the scratch commit's code before the post step saves the cache, so a round's code could seed a poisoned uv cache that later gate runs on the mirror restore. The public repo carries `gate.yml` too, so a writer who dispatches it on a fork's sha could do the same there. The token only reads and the job gets no secrets, and only writers can dispatch. If this is unwanted, turn the cache off for `gate.yml` or give it its own `cache-suffix`, so it never shares keys with `check.yml`.
- Low: the scratch commit takes every untracked file that isn't ignored. This repo's `.gitignore` doesn't list `.claude/settings.local.json` or `.env`-style files, so those go to the mirror unless a global excludes file catches them. A private mirror bounds the exposure; once the CHANGE above is made, this is only a hygiene point. Worth a line in the setup docs.
- Info: the mirror's shape check allows a name like `..`, which reaches the API as `repos/<owner>/../contents/...`. The value is the person's own, so this can't be exploited; a name made only of dots could still be refused.
- NIT: tests/remote_gate.py:377: Telling a missing workflow from another `gh api` failure by searching stderr for "404" or "Not Found" depends on `gh`'s wording. Either branch falls back, so only the message is at stake {robustness S low}

**Done well:**
- The workflow passes its inputs only through `env:` (no `${{ inputs.` in a `run:`), and its token is `contents: read`.
- It references no secrets, uses `persist-credentials: false`, and pins its actions by commit.
- The scratch ref is outside `refs/heads/`, so no `push` workflow fires.
- The push names an explicit URL, never a configured remote.
- Pushes go only under `refs/gates/<login>/`. The sweep is held to the caller's own login, with no further slash in the ref name and a readable stale stamp.
- Every line printed passes through the redactor, case-insensitively, which covers URLs and the runner's checkout path.
- Each external call is time-limited. `GIT_TERMINAL_PROMPT=0` and `GH_PROMPT_DISABLED=1` mean nothing waits for input.
- Every fault, a bug in the helper included, falls back to the local gate rather than reporting green.
- `check.sh` refuses any argument mix other than the four forms.

**What I read and ran:**
- Read: `intent.md`, `spec.md`, the diffs of `check.sh` and `.sdlc/config.toml`, the new `gate.yml`, `tests/remote_gate.py` in full, the CONTRIBUTING section, `[review] sensitive`, the factory builder's tool list (it has `Bash`), and `build/round-1.gate.md` (PASS, `Scope: round`).
- I found no `decisions.md` in the change folder.
- I couldn't run `git check-ignore` to see whether a global excludes file covers `.claude/settings.local.json`: two tries both exited 75 when no machine slot came free. Only the second Low note depends on it, and it is worded as unchecked.
