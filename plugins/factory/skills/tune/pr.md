# Factory tune — through a pull request

> What `/sdlc-factory:tune` reads when `tune --commit --check`'s JSON says `land: "pr"`: the base
> branch's `[git] land` is `"pr"`, or a setup refresh is already proposed. Everything `SKILL.md`
> says holds but for what is here.

The base branch moves only on GitHub, so the commit goes through setup's own pull request, and
`/sdlc:setup` brings it into the base branch here once GitHub has merged it.

## Step 2

`<commit>` is the JSON's `commits`, word for word, in place of `commit it as "<subject>"`. With
`behind`, give the `git pull --ff-only` it names before asking: an edit drafted on an old file may
conflict. Keep the `approves` printed beside it.

## Step 3

After the `Edit`, run the commit with that key, never one from an earlier question or one nobody
answered:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tune --commit --approved <approves>
```

- Exit 0 with `state` `proposed`: the pull request is open and waiting, and the file here is as the
  base branch has it again.
- Exit 0 with `state` `merged`: it is in the base branch here, and nothing was committed.
- Exit 1: a step refused, with `done` saying what was. A rerun goes on from there.

## Step 4

Give `pr.url`, its approvals and checks, and `then` as printed, in place of the commit's `sha`.
With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and
merge*. Say the edit reaches every factory run once it has merged and `/sdlc:setup` has run again.
