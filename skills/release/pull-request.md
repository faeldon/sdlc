# Release — through a pull request

`release --check`'s JSON names this way with `land: "pr"`. The base branch moves only on GitHub, so a
release takes more than one run: the first proposes it, a later one tags it once GitHub has merged
it, and any between say how it stands or bring it up to date. Everything `SKILL.md` says holds but
for what is here.

## Step 0

`in_flight` in `unreleased`'s output is the release already proposed: its `subject`, its `url` and
what it waits on (`said`). Go on to Step 1 whatever else is there. Once it has merged, the version
files name a version whose tag isn't made yet, so `missing` is set: that tag is release's to make,
never one to suggest by hand.

## Step 1

With no version or unit named by the human, `--check` keeps the ones the release was proposed with.
`state` is where it stands: `null` (nothing proposed yet), `proposed`, `stale` (the base branch
moved, the release is another, or a run stopped part way), `merged` or `closed`. `pr` is the pull
request: `number` and `url`, `approvals`, `checks`, whether `auto_merge` is on and `why` it isn't.
`question`, `preview` and `asks` are Step 2's, and `approves` Step 3's. `--check` writes and fetches
nothing, so it can't yet name a change that landed on the remote after the release was proposed: the
run finds it, stops, and the next `--check` asks.

Show the state, the pull request's `url` when it has one, its approvals and checks, and the steps
`skipped` lists. While the release is proposed or made again, show its plan as `SKILL.md` says, with
the tag as one made only after the merge. A push here is the tag's alone, never the base branch's.

A refusal is said and stopped on as any other is. These have a way on of their own:

- **Commits only the local base branch has.** No pull request carries them. The refusal lists them:
  they reach the remote or are set aside first.
- **The local base branch is behind.** Give the `git pull --ff-only` it names, then start again: the
  plan the human sees must be of what the remote holds.
- **A commit on `sdlc-release` that release didn't push.** Somebody else's work: the refusal lists
  it. The human decides, and nothing overwrites it.
- **A file nobody committed.** A changelog or version file that is only on the disk, or one that was
  untracked before the release and `after_bump` staged: it is the human's, and stays where it is.
  They commit it, move it away, or narrow what the command stages.
- **Merged by squash, with a merge commit, or with another commit in it.** Nothing was tagged. The
  refusal gives the exact `git tag -a` command for the merged commit. It is the human's to run, once
  they agree that commit is the release; then release again does the rest.

## Step 2

The script's `question` covers this run and the ones after it for the same release: once it is
answered yes, making the commit again on a base branch that moved and finishing the release ask
nothing more. `asks` is `true` again when what it named has changed: a change landed since, the
human named another version or unit, the pull request was closed, or a change landed too late for
the release's changelog.

`cases` is never in the question: say where the skills' cases stand just above it.

## Step 3

After a yes, give the run the `approves` printed with that question, beside the flags of the
`--check` that printed it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py release --approved <approves>
```

With `asks` `false` there is no `approves`: run release as `SKILL.md` says. Never pass one from an
earlier question, or one nobody answered. A run that refuses because the release isn't the one the
last yes named goes back to Step 1, which asks.

- Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and
  nothing is released: no tag was made.
- Exit 0 with `state` `merged`: the merged commit is tagged, and the release is made.
- Exit 1: a step refused, with `done` saying what was. A rerun goes on from there, and opens no
  second pull request or tag. The files are put back when a command or the commit failed, and a new
  file `after_bump` staged is removed, so the rerun makes it again.

## Step 4

For a release that is waiting, report its `url`, its approvals and checks, and `then` as printed.
With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*,
never squash or a merge commit. Say that the tag is made by the next run of release after the merge,
and that `/sdlc:status` shows the release until then.

For one that is finished, report as `SKILL.md` says, but that GitHub moved the base branch and only
the tag was pushed. There is no `undo`: a release that turns out wrong is followed by a new one. With
`prepared_stale`, say that what `prepare` built is of other files than the tag's, so it has to be
built again before `/sdlc:publish` uploads it. With `branch_left` or `proposal_left`, say what is
still there and why.
