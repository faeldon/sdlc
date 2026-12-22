VERDICT: PASS

## Notes

**End-to-end path.** The spec's Verification section gives a person this path on real GitHub. I ran the closest offline version: the change's `sdlc.py`, run with `uv run --script` in a fresh scratch repo with a bare remote and the tests' fake `gh`. It had `land = "pr"`, one version file and a changelog. All runs below are new ones from this session.

- **Before proposing:** `release --check` gave `state: null` and `asks: true`. The question named `sdlc-release`, the pull request into `main` and what a later run does unasked, and said no tag is made yet.
- **Proposal:** run with `--approved`, it opened pull request #1000 with auto-merge on and said no tag was made. `main` stayed where it was locally and on the remote, and `status --porcelain` printed nothing.
- **While waiting:** `status` showed the release line with its URL and next command. A bare `release` reported `proposed` and did nothing.
- **Rebase merge:** `--check` asked nothing. The next run fast-forwarded `main`, tagged the merged commit `v0.5.0`, pushed the tag and deleted `sdlc-release`. No `sdlc-release.json` was left in `.git`, and `publish --check` had no refusals.
- **Squash merge:** the run was refused (exit 1) with the exact `git tag -a` command. After I ran that command, the next `release` finished without making a second tag.

**checks.md**, read and not run. I expect *The docs say release lands this way* to pass:

- I found no leftover "A release still pushes the base branch" sentence in `docs/REFERENCE.md`.
- `sdlc-release` appears under *Releases*, and "A release goes the same way" under *Landing through a pull request*.
- `AGENTS.md`'s push rule, as loaded in this session, names all five functions.
- `docs/CONTRIBUTING.md` has the `RELEASE_LIFECYCLE` row.

**Not covered.**

- I didn't run against real GitHub, branch protection or GitHub's own squash subject. The spec leaves those to a person, and the squash subject here came from my own merge script.
- I didn't run release units, late changes, `prepare` or a closed pull request by hand. For the suite I rely on the round-1 gate record, which passed with `Scope: round`.
- The docs command was first refused for lack of machine slots (exit 75), then ran on the second try.

**Scratch setup.** Everything is in one temporary directory:

- `setup.py` built the repo, the remote and the fake `gh` from this worktree's test helpers.
- `run.sh` sets the fake `gh` environment and calls this worktree's `scripts/sdlc.py`.
- `merge.py` merges the pull request the way GitHub would.
- `more.py` landed the second change, `002-more`, before the squash run.

## Evidence

```
$ grep -nE '^##+ (Releases|Landing through)|sdlc-release|A release goes the same way|A release still pushes' docs/REFERENCE.md; awk '/^## Releases/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; awk '/^### Landing through a pull request/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; grep -nE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md
$ grep -nE 'still|pushes the base' docs/REFERENCE.md | grep -niE 'push|releas'
$ sh <tmp>/tmp.YEGrHYOD4c/run.sh release --check
$ sh <tmp>/tmp.YEGrHYOD4c/run.sh release --approved c408d74fff557baa
$ git -C <tmp>/tmp.YEGrHYOD4c/repo status --porcelain; git -C <tmp>/tmp.YEGrHYOD4c/repo log --oneline -1; git -C <tmp>/tmp.YEGrHYOD4c/github.com/o/r.git for-each-ref
$ sh <tmp>/tmp.YEGrHYOD4c/run.sh status
$ sh <tmp>/tmp.YEGrHYOD4c/run.sh release
$ python3 <tmp>/tmp.YEGrHYOD4c/merge.py <tmp>/tmp.YEGrHYOD4c rebase
$ git -C <tmp>/tmp.YEGrHYOD4c/repo status --porcelain; git -C <tmp>/tmp.YEGrHYOD4c/repo log --decorate --oneline -2; git -C <tmp>/tmp.YEGrHYOD4c/github.com/o/r.git for-each-ref; ls <tmp>/tmp.YEGrHYOD4c/repo/.git
$ sh <tmp>/tmp.YEGrHYOD4c/run.sh publish --check
$ python3 <tmp>/tmp.YEGrHYOD4c/more.py <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request <tmp>/tmp.YEGrHYOD4c && git -C <tmp>/tmp.YEGrHYOD4c/repo log --oneline -3
$ python3 <tmp>/tmp.YEGrHYOD4c/merge.py <tmp>/tmp.YEGrHYOD4c squash
$ git -C <tmp>/tmp.YEGrHYOD4c/repo tag -a v0.5.1 -m v0.5.1 -m '- 002 More (patch) #2' bdd02325c982af7385b60e1671418d398997e0fc
$ git -C <tmp>/tmp.YEGrHYOD4c/github.com/o/r.git for-each-ref; git -C <tmp>/tmp.YEGrHYOD4c/repo log --decorate --oneline -2; git -C <tmp>/tmp.YEGrHYOD4c/repo status --porcelain
```
