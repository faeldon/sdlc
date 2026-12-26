# Setup — register

> What `/sdlc:setup register` reads in place of `drafts.md`: moving the register from its file,
> `.sdlc/work/inbox.md`, to GitHub issues. `SKILL.md` names this file in its Step 0 and holds the
> WAIT that approves the move.

The script does all of it: it files every entry under its own id, then makes one commit holding the
config's `[register] backend = "issues"` and the file's removal, or proposes that commit through a
pull request of its own where `git.land` is `pr`. Draft nothing and edit no file here.

## Before the question

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register --to github --check
```

It files nothing and commits nothing. Its JSON gives:

- `entries`, each with where it `goes` and its `action`: `file`, `filed` (a stopped run's),
  `update` or `retire`;
- `already`, what GitHub holds that the file doesn't, left alone;
- `notes`, the seeds whose design notes stay local;
- `config`, the diff it commits;
- `land`, and `state` where a pull request carries the move;
- `refusals`, `question`, `preview` and `approves`.

**With `refusals`, say each one with the way on it gives, ask nothing and stop.** A refusal says
why no move can be made from here: a tracker that isn't GitHub, a register already on issues, a
checkout that isn't clean or on the base branch, GitHub unreadable, an id GitHub holds with other
text, or an entry that wouldn't read back from its issue.

With `question` null, a yes already given covers the next step of a move in flight (`state`): run
it below with no `--approved`. Otherwise Step 4 is this question, in place of the one it words:
`question`, word for word, `(yes / no)` its answers, and `preview` the yes option's `preview`. Only a
yes moves anything; a no moves nothing.

## After the yes

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register --to github --approved <approves>
```

`<approves>` is the key printed beside the question the person said yes to. A run refused for a
key that no longer matches has changed what it would move: run the check again and ask again.
A run that stops part way (`filing stopped`) has committed nothing, and a rerun files nothing twice.

## Report

Say how many entries were filed and where, then the commit's `sha`, or, through a pull request, its
`state` and link and what moves it on (`then`). Name the seeds in `notes`: their notes stay in this
checkout, and `entries --notes` still reads them. Then stop: Steps 5 and 6 don't apply.
