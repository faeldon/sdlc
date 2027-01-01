# Build — a patch round

Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision stands. It says
how the patch round is shown, asked and run.

## A patch round — what a built change doesn't follow yet

The landing's scripts never edit code, so a patch round builds what the change doesn't follow yet:
an answer that changed after its last build, a line a landing review kept, or a small change the
person wants. The decision and the stage stay as they are. A landing train under a person's or an
auto yes runs rounds of its own, in place, up to 3 a change (`/sdlc-factory:land`'s Step 3); one
that stopped on a fourth round, a loop or changed terms comes here, with the lines its rounds left
unbuilt offered as kept lines. `patch` refuses a change a train holds live.

Show the change's title, then each answer, kept line and carried fix as `start`'s `preview` words
it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:

> `Approve, on the full terms show the details prints? (yes / yes, <words> / show the details / no)`

With `patch.words_required` its answers are `(yes, <words> / show the details / no)`: a plain yes
builds nothing. After a
yes with words, write them at the end of `decisions.md` (`Write` it with a `# Decisions` heading
first when it doesn't exist) as `- [x] R<n> (person, patch): <their words, as they gave them>`,
`<n>` one past the highest `R` there, and pass `--words R<n>`; without words, leave it out. The
words never go on the command line, only their id. Then open the round (skip this when
`patch.running` says one is open):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch <NNN> --words <R1>
```

On a refusal, show it and stop. With `unmade`, show each line of `unmade_said` as it reads: edits
outside the change's folder that no patch round owns, on a change a train put back, which the
landing refuses until each is dealt with as its line says. A path a round changed and that changed
after it ended is to be put back as that round left it, never removed, and one there before a round
opened that the round changed is to be copied outside the worktree and removed before the next
round opens, for that round to add it back, or left out: this round opened with it there, so it
can't add it back itself. The round opens all the same. Then take the round's steps, each named by its reading's
`next`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN>
```

- `build`: `agent <NNN> --task patch`, in the background.
- `gate`: `gate <NNN> --patch`, in the background.
- `fix`: `agent <NNN> --task patch-fix`, in the background.
- `review`: each role in `missing`, all together in the background,
  `agent <NNN> --task patch-review --role <role>`. No arbiter runs: a `CHANGES` stops the round, and
  the next patch round is offered them as kept lines.
- `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
- `done` or `stop`: record its end, then report it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record
```

Report `NNN-slug: patch round <k> done, ready to land`, with whether a review read it and the
`landing` the record printed, as facts, as Step 4 of `SKILL.md` reports them, the call left to the
person; or the stop's why and `/sdlc-factory:build NNN` as the way on. Autopilot never opens or steps a patch round.
