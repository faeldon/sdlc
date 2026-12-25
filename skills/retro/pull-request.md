# Retro — through a pull request

`retro-commit --check`'s JSON names this way with `land: "pr"`. The base branch moves only on GitHub,
so a retrospective takes more than one run: the first proposes its commit on a branch of its own, and
a later one brings it into the base branch here once GitHub has merged it. Merged, it starts the next
window at the commit its `Sdlc-Counted` line names, so what landed while it waited is counted next
time; an open one bounds no window. Everything `SKILL.md` says holds but for what is here.

## Step 0

Read `retro-commit --check`'s JSON before any figure is counted. It writes and fetches nothing.

**A refusal stops here.** Say it, with the way on it gives: a repo that can't rebase-merge, a remote or
GitHub that can't be read, commits only the local base branch has, another retrospective that landed
while this one waited, or a commit somebody else pushed to its branch.

**With `commits`, nothing is in flight.** Go on with the counts, once these are said:

- `behind`: the base branch here is behind the remote's. Offer the `git pull --ff-only` it names and
  a fresh start, so the figures count what landed there. Going on is fine too: the commit is made
  again on the remote's tip.
- `others`: teammates' retrospectives still open, each with its `number`, `url` and `title`. One
  counts much the same window, so whether to wait for it is the human's to say. `others_unread` says
  why they couldn't be listed.
- `state` `closed`: the one before was closed without merging. `commits` names where its text stays.

**With neither, one is in flight, and it is all this run does.** `state` is where it stands:
`proposed` (waiting), `stale` (the base branch moved, or a push didn't finish), `merged`, or `null`
(it stopped before its pull request opened). `pr` is the pull request: `url`, `approvals`, `checks`,
whether `auto_merge` is on and `why` it isn't. Show those, what `skipped` lists, and `others`, then
take it one step further and stop, with no counts and no drafts:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit
```

An earlier yes covers that step while `asks` is `false`. With `asks` `true`, first ask its `question`,
word for word, in the dialog Step 5 describes, its `preview` on the yes, and no rating; after a yes,
run it with the `approves` printed beside that question, as Step 6 does here.

## Step 5

Run `retro-commit --check` again once the draft is final, and put its `commits`, word for word, in
place of `commit both as "Retrospective <today>"` (or `commit all three as…`) in the question. Its yes
covers this run and the later ones that bring the same retrospective in.

## Step 6

Write the files as `SKILL.md` says, then give the run the `approves` printed with that `commits`,
and the edit file `SKILL.md` wrote, leaving `--from` out when it wrote none:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit --from <file> --approved <approves>
```

Never pass one from an earlier question, or one nobody answered. The commit and its report are made
off the checkout, so the files written here go back as the base branch has them until it has merged:
that is no loss, since `refs/sdlc/proposed/` keeps the commit.

- Exit 0 with `state` `proposed`: the pull request is open and waiting.
- Exit 0 with `state` `merged`: it is in the base branch here, and nothing was committed.
- Exit 1: a step refused, with `done` saying what was. A rerun goes on from there, and opens no
  second pull request.

## Step 7

For one that waits, give `pr.url`, its approvals and checks, and `then` as printed. With `auto_merge`
`false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*, never squash or a
merge commit. The seeds and the re-rank are in the register here only after that merge, so name no
new id as one to open yet. Say each of these when the report has it: `left`, the files edited since
and left as they are; `renumbered`, each new entry whose id was taken meanwhile, the old id and the
new; `rerank_gone`, the entries that left before their lines could be set.

For one just finished, say the base branch here holds it, and that the next `/sdlc:retro` starts from
it. With `uncounted`, say plainly what won't be counted, and why. With `branch_left` or
`proposal_left`, say what is still there. With `kept`, name the ref that holds a closed one's text.
