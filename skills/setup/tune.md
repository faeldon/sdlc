# Setup — tune

> What `/sdlc:setup tune` reads in place of `drafts.md`. `SKILL.md` names this file in its Step 0
> and holds the WAIT that approves everything drafted below.

**The goal: changes done faster, without weakening review.** The figures are this repo's own.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py tune
```

When the shell saves long output to a file, `Read` that file whole.

- **A figure** has its `value` and the `n` it was taken over, `of` attempts, changes, landings or
  rows. One marked `unmeasured` says why: it is unknown, never zero, and never guessed at. An empty
  `figures` only means this version has none for that key.
- **`guards_review`**: changing this key can change what a review or a gate checks.
- **`note`**: a fact the values alone don't show.

## What to propose

Read the task files and tests to see what a key would need here, and the register (`config`'s
`work.register`) for a seed already there: name it, never file it twice. What each key does is in
`${CLAUDE_PLUGIN_ROOT}/docs/REFERENCE.md`. Each proposal cites its figure and `n`, and is one of:

1. **A config edit that works on its own**, shown as a diff of `.sdlc/config.toml`.
2. **A seed for a change to this repo's code**, which setup never makes itself. The seed carries
   any config key that needs that code. **A key naming a command the base branch doesn't have yet
   goes only in the seed for that code**, never in this run's config edits: the gate would call a
   command that isn't there.
3. **A gap in the plugin itself**: print the `/sdlc:bug` line for the person to type, naming nothing
   about this repo.

**A proposal that would lighten a review** starts `lightens review:` and says what is no longer
checked, here and in the question's preview. Judge the effect, not the edit: a first entry in
`review.sensitive` gives every change that misses it the light depth.

**With nothing worth changing, say so and stop**: ask nothing and write nothing. Never edit
`.sdlc/factory.toml`.

## Drafting a seed

Take one id for each, and draft it as it will be appended to the register:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry --count <seeds>
```

```
## [<id>] [idea] <what the code would do, in a few words>

<The figure and its n, the code to write, and the exact config lines that land with it, in
backticks. No line but Theme: starts with # or with a word and a colon.>
Theme: <a word the register already uses>
Raised <today's date>.
```

Then go to Step 4 in `SKILL.md`.

## After the yes

Seeds first, while nothing else is uncommitted, since `inbox-commit` refuses beside a config edit:
append them to the register, commit them, and only then edit the config, in Step 5.

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit
```

If it refuses, say what it printed and that the seeds are in the register, uncommitted, then go on
with the config edits, which stand alone. With no config edit, stop there: Step 5 has nothing to do.
