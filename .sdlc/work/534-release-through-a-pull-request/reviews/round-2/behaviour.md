VERDICT: PASS

## Notes

**End-to-end path.** The spec's Verification section gives a person this path on real GitHub. I ran the closest offline version against the reworked code: the worktree's `sdlc.py` in a fresh scratch repo with a bare remote and the tests' fake `gh`, with `land = "pr"`, one version file and a changelog.

- **Before proposing:** `release --check` gave `asks: true`, and the question named `sdlc-release`, the pull request into `main` and what a later run does unasked.
- **Uncommitted changelog:** an untracked `CHANGELOG.md` was refused by name and left on the disk.
- **Proposal:** it opened pull request #1000 and said no tag was made. `main` did not move and `status --porcelain` printed nothing.
- **Status while waiting:** it showed the release with its URL and next command, and no release-due line.
- **Base moved by a register commit:** `--check` gave `stale` with `asks: false`. The next run remade the commit on the new base and kept the same pull request.
- **Rebase merge:** the next run fast-forwarded `main`, tagged the merged commit `v0.5.0`, pushed the tag and deleted `sdlc-release`. No `sdlc-release.json` was left, and `publish --check` had no refusals.
- **Squash merge:** the run was refused with the exact `git tag -a` command. After I ran it, the next run finished and `main` held the tag.

**Kept changes.** All four are made: the `--unit` test and the three "base doesn't hold the commit" cases exist and pass, and both doc sentences are in place. The added base-branch test passes too.

**checks.md**, read and not run. I expect *The docs say release lands this way* to pass:

- The old sentence "A release still pushes the base branch" is gone from `docs/REFERENCE.md`.
- `sdlc-release` is under *Releases* and "A release goes the same way" is under *Landing through a pull request*, with no heading cutting either section short.
- The push rule in `AGENTS.md`, as loaded in this session, names all five functions.
- `docs/CONTRIBUTING.md` has the `RELEASE_LIFECYCLE` row.

**Suite.** For the rest of the suite I rely on the round-2 gate record, a pass with `Scope: round`.

**Not covered.** I did not run against real GitHub or branch protection. The squash subject here came from the scratch merge script. I did not run release units, late changes, `prepare` or a closed pull request by hand.

**Scratch setup.** The helper scripts are copies of the ones round 1 left in its own temporary directory, which I read before running. `run.sh` had its directory name replaced to point at this round's scratch directory.

## Evidence

```
$ python3 "$TMPDIR"/tmp.O3Q4vVQO4o/setup.py "$PWD" "$TMPDIR"/tmp.O3Q4vVQO4o && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check
$ echo "# mine" > "$TMPDIR"/tmp.O3Q4vVQO4o/repo/CHANGELOG.md; sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check | grep -A4 '"refusals"'; rm "$TMPDIR"/tmp.O3Q4vVQO4o/repo/CHANGELOG.md
$ sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --approved e6f2af955d49f4b5 | grep -vE '^      |^    [{}]' 
$ git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo status --porcelain; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo log --oneline -1; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/github.com/o/r.git for-each-ref
$ sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh status
$ git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo commit -q --allow-empty -m "File 2026-12-01-1" && git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo push -q origin main && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check | grep -E '"(state|asks|refusals)"'; sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -E '"(state|asks|refusals|then)"|^    "'; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/github.com/o/r.git log --oneline -3 sdlc-release
$ python3 "$TMPDIR"/tmp.O3Q4vVQO4o/merge.py "$TMPDIR"/tmp.O3Q4vVQO4o rebase && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release --check | grep -E '"(state|asks)"' && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -E '"(state|refusals|then|tag)"|^    "'
$ git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo status --porcelain; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo log --decorate --oneline -2; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/github.com/o/r.git for-each-ref; ls "$TMPDIR"/tmp.O3Q4vVQO4o/repo/.git
$ sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh publish --check | grep -E '"refusals"'; python3 "$TMPDIR"/tmp.O3Q4vVQO4o/setup.py "$PWD" "$TMPDIR"/tmp.O3Q4vVQO4o more >/dev/null 2>&1; echo $?
$ cp "$TMPDIR"/tmp.YEGrHYOD4c/more.py "$TMPDIR"/tmp.O3Q4vVQO4o/ && python3 "$TMPDIR"/tmp.O3Q4vVQO4o/more.py "$PWD" "$TMPDIR"/tmp.O3Q4vVQO4o && git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo log --oneline -3
$ sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -E '"(state|refusals|then)"'; python3 "$TMPDIR"/tmp.O3Q4vVQO4o/merge.py "$TMPDIR"/tmp.O3Q4vVQO4o squash && sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -A4 '"refusals"'
$ git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo fetch -q origin; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo tag -a v0.5.1 -m v0.5.1 -m '- 002 More (patch) #2' da6c1cad7c4ffe2f04fe4105c30f5006b043ebcf; sh "$TMPDIR"/tmp.O3Q4vVQO4o/run.sh release | grep -E '"(state|refusals|then)"'; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/github.com/o/r.git for-each-ref; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo log --decorate --oneline -2; git -C "$TMPDIR"/tmp.O3Q4vVQO4o/repo status --porcelain
$ uv run --group dev pytest tests/test_release_pull_request.py::test_another_unit_is_asked_again tests/test_release_pull_request.py::test_no_tag_names_a_commit_the_base_doesn_t_hold tests/test_release_pull_request.py::test_another_base_branch_is_asked_again -q
$ awk 'NR>1783 && NR<1933 && /^##* /{print NR": "$0} NR>350 && NR<407 && /^##* /{print NR": "$0}' docs/REFERENCE.md
```
