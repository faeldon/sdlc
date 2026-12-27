# Build — the person's words

Read when the person gives words for a change at `stage: build` that answer no question asked,
answers a finding, asks to stop a change's running agent, or says something about the queue (an
instruction, its rank, name or check, or that it is done).

## Words for a running change

When the person gives words for a change at `stage: build` that answer no question you asked
them (*keep the screen in this change, build it in mock mode*), they are a direction. `Write`
them, as they gave them, on one line, to that change's `.sdlc/work/NNN-slug/runs/tell.md`, then
have the script write them into its ledger, as `- [x] R<n> (person, direction): <their words>`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction
```

Never `Edit` `decisions.md` for a direction. Say back which change the words are for, the `words`
the script reports it wrote, exactly, and that they reach its builder at its next step. When their
words don't name the change and more than one is building, ask which first. Never put the words on a
command line, never record words they neither gave nor approved as shown, and never add your own
reading of them unasked. A refusal from `tell` is reported. At `stage: test` write none: point them
to `/sdlc-factory:decide`, or to a restart's `yes, <words>`.

**A clarified text.** The builder reads a direction with none of your context. When the person's
words lean on what it can't see (a rendering shown in chat, an earlier `R<n>` they change without
naming it, a "this" or "the tighter version" nothing in `decisions.md` points to), offer a
clarified text in their place; otherwise record their words as given. The clarified text stands
alone: it names the `R<n>` or requirement it replaces or builds on, and says what a rendering it
refers to looks like. Ask in an `AskUserQuestion` dialog whose options record either text, each
with the exact lines it records as its `preview`:

- **record the clarified text**: `- [x] R<n> (person, direction): <the clarified text>`, then
  `  - CLARIFIED FROM: <their words>` under it;
- **record my own words**: the plain line.

A typed answer is a correction: show the corrected text in a new dialog of the same shape, and
record nothing until a record option is chosen. A dismissed or empty answer records nothing; say
so. On the clarified option, `Write` the approved text to `runs/tell.md` and their words, as they
gave them, on one line, to `.sdlc/work/NNN-slug/runs/tell-from.md`, then run:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction --clarified
```

Say back the `words` and `clarified_from` it reports, exactly.

## Words to stop a change's agent

When the person asks to stop a change's running agent (*stop 431's builder*, *kill that review*),
run `factory.py stop <NNN> [--role <role>]`, the script as every command here runs it, naming the
role when more than one of the change's sessions runs, as reviewers do. No rule of this skill grants it, so the harness
asks the person before it runs: it ends a running session. Never run it on your own reading of a
session, however long or costly it looks; only on the person's words, for the change they name.
When their words don't name the change and more than one is building, ask which first.

Say back what it reports: `ended`, or the line saying the request stands, and a refusal as it is.
Once the stopped `agent` has exited, read the script once (step 2) so the stop is recorded as the
person's: its `stop`, way `rerun`, is theirs, and this run leaves it at `stage: build` until they
rerun `/sdlc-factory:build NNN`, whose yes runs the stopped step again. A direction they give before
that rerun is recorded as *Words for a running change* says, and reaches the stopped role at its next
step.

## A finding's answer

When the person answers a finding while the change is at `stage: build`, `Write` their words, as
they gave them, to `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to <D>
```

Show the person the `words` it reports it wrote, exactly. An answer that needs a sentence of context
to stand alone gets *A clarified text*, above: its options preview the ticked line, with
`  - CLARIFIED FROM: <their words>` last in the finding's indented lines, and it is recorded with
`tell <NNN> --to <D> --clarified`.

## Words about the queue

When the person tells you something about the queue rather than one running change (*hold 431
until we've read 430's design*, *land 430 alone first*), it is an instruction: a line of the
supervisor ledger, which outlives this session's context. So is a word on a line already there: its
rank, its name, how to check it, or that it is done.

`Read` `${CLAUDE_PLUGIN_ROOT}/skills/instruct/SKILL.md` whole and follow it in place, from its Step
0, its question included: never send the person off to type the command, and never record a line, or
a change to one, that they haven't seen as it will be recorded and said yes to. Where it has a hold
or a direction recorded first, record it here, by this skill's own rules: `hold.md`, or *Words for a
running change*, above.

Read the open lines, ranked first, with:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
```

A `stale` line names a `lands:` change that was dropped: ask the person whether to close it, as that
skill asks.
