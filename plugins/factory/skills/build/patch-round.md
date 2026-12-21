# Build — a patch round

Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision stands. It says
how the patch round is shown, asked and run.

## A patch round — what a built change doesn't follow yet

A change at `stage: test` keeps its decision when an answer changes after its last build round, a
landing review keeps a change, or the person wants a small change made: the landing never edits
code, so `start` gives `patch` and its patch round builds them on the change's branch, the decision
and the stage left as they are. `patch` names `round` (k), `answers` (each id, its source, question
and the answer the build doesn't follow), `kept` (a landing review's or an earlier patch review's
lines), `carried` (a fix a landing from before the patch round asked for, its id and words),
`words_required` (nothing to build: the yes needs the person's words), `review` (whether a review
is due on a sensitive path, and the base branch's `[patch] review_lines`) and `running` (a round
already open, which the yes goes on with). `fresh` holds it, as a run stopped part way. `--model
fable` on it is refused: its builder is resumed.

Show the change's title, then each answer, kept line and carried fix as `start`'s `preview` words
it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:

> `Yes opens patch round <k> on NNN-<slug>: the builder, resumed, builds the answers D4, D6, left
> uncommitted with the decision and stage as they stand.`
> `Approve, on the full terms show the details prints? (yes / yes, <words> / show the details / no)`

Its details:

> `Patch NNN-<slug> in patch round <k>: the builder, resumed, builds the answers D4, D6, the base
> branch's round check (<command>) gates it (up to 2 fixes), reviewed only past <lines> lines or on
> a sensitive path, the decision and the stage stand, all left uncommitted?`

With `words_required` its answers are `(yes, <words> / show the details / no)`: a plain yes builds
nothing. After a
yes with words, write them at the end of `decisions.md` (`Write` it with a `# Decisions` heading
first when it doesn't exist) as `- [x] R<n> (person, patch): <their words, as they gave them>`,
`<n>` one past the highest `R` there, and pass `--words R<n>`; without words, leave it out. The
words never go on the command line, only their id. Then open the round (skip this on `running`):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch <NNN> --words <R1>
```

It writes `build/patch-<k>.ask.md`, vouched (each answer, kept line and direction, the worktree's
tree as the round opens and its untracked paths), and nothing else. It refuses, writing nothing,
in an agent's session, under autopilot, while a round runs, and wherever `start` gave no `patch`:
show the refusal and stop. Then take the round's steps, each named by its reading:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN>
```

Its `next` is one step, its `why` and `problems` the script's words:

- `build`: the builder, resumed on the answers, kept lines and direction,
  `agent <NNN> --task patch`, in the background. Its report is `build/patch-<k>.md`, with a
  `- BUILT: D<n>: …` line for each answer it built and its `## Evidence`; an answer it doesn't say
  `BUILT` for stays one the build doesn't follow.
- `gate`: `gate <NNN> --patch`, the base branch's `[commands] round_check` (else `check`), told the
  paths that differ from the round's opening tree, recorded in `build/patch-<k>.gate.md`.
- `fix`: the builder, resumed on its red gate, `agent <NNN> --task patch-fix`; at most two fixes,
  and a third red gate stops the round.
- `review`: each role in `missing`, the run's full depth, all together in the background,
  `agent <NNN> --task patch-review --role <role>`, each reading the round's diff alone. A review is
  due only on a `[review] sensitive` path or past `review_lines` lines added and removed (0:
  always). No arbiter runs: a `CHANGES` stops the round, and the next patch round is offered them
  as kept lines.
- `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
- `done` or `stop`: record its end, then report it (Step 4):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record
```

`done` writes `build/patch-<k>.done.md`, saying whether it was reviewed, and its snapshot; `stop`
writes `build/patch-<k>.stop.md` with its why. Neither starts an approver or touches
`decision.md`, `spec.md` or the stage. Report `NNN-slug: patch round <k> done, ready to land` or
the stop's why and `/sdlc-factory:build NNN` as the way on; a round no review read stays an
`unreviewed` signal at the landing, and a change a train put back takes the round's paths into its
landing commit when it lands again. Autopilot never opens or steps a patch round.
