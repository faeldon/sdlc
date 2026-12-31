# Setup — through a pull request

A refresh lands this way where the base branch's `[git] land` is `"pr"`: `setup-commit --check`'s JSON
says `land: "pr"`. The base branch moves only on GitHub, so the commit goes on a branch of its own
with a pull request, and a later run of setup brings it into the base branch here once GitHub has
merged it. A repo's first setup has no config on the base branch yet, so it always commits there.
Everything `SKILL.md` says holds but for what is here.

## Step 0

`readiness`'s `proposal`, when it isn't null, is a refresh already proposed: its `subject`, its `url`
and what it waits on (`said`). **It is all this run does**, whatever `complete` says: what it changed
isn't in the checkout until it has merged, so a draft made now would propose the same edits again.
Ask the script where it stands, naming no path:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit --check
```

It writes and fetches nothing. `state` is `proposed` (waiting), `stale` (the base branch moved, or a
push didn't finish), `merged`, `closed`, or `null` (it stopped before its pull request opened), and
`pr` is the pull request: `url`, `approvals`, `checks`, whether `auto_merge` is on and `why` it isn't.
Say any refusal, with the way on it gives, and stop.

With `state` `closed`, or `land` no longer `pr`, that one is over: go on with setup, and Step 4 names
where its text stays. Otherwise take it one step further, report as Step 6 says here, and stop:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit
```

An earlier yes covers that step while `asks` is `false`. With `asks` `true`, first ask its `question`,
word for word, in the dialog Step 4 describes, its `preview` on the yes; after a yes, run it with
`--approved` and the `approves` printed beside that question.

## Step 4

`<commit>` is the JSON's `commits`, word for word, in place of `commit them as "<subject>"`. Its yes
covers this run and the later ones that bring the same refresh in. With `behind`, give the
`git pull --ff-only` it names before asking: a refresh drafted on old files may conflict.

## Step 5

The files leave the checkout once they are proposed, so prove them first and commit last:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py record --created <paths created> && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet ; \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit --approved <approves> <paths written>
```

Never pass an `approves` from an earlier question, or one nobody answered. A yes that carried the
auto-merge clause turns the setting on at once, after the commit, as `SKILL.md`'s Step 5 says,
while the config's `direct` line waits on the pull request like the rest.

- Exit 0 with `state` `proposed`: the pull request is open and waiting, and the files here are as the
  base branch has them again. `refs/sdlc/proposed/` keeps the commit.
- Exit 0 with `state` `merged`: it is in the base branch here, and nothing was committed.
- Exit 1: a step refused, with `done` saying what was. A rerun goes on from there, and opens no
  second pull request.

## Step 6

For a refresh that waits, give `pr.url`, its approvals and checks, and `then` as printed, in place of
the commit's `sha`. With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with
*Rebase and merge*, never squash or a merge commit. Say that the files come back here when it has
merged and `/sdlc:setup` has run again, and that `drift` and `readiness` read as before until then.
With `left`, name the files edited since, left as they are.

For one just finished, say the base branch here holds it. With `uncounted`, say what the next
retrospective will read it as. With `branch_left` or `proposal_left`, say what is still there and why.
