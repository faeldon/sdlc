# Build — the person's words

Read when the person gives words for a change at `stage: build` that answer no question asked,
answers a finding, or says something about the queue (an instruction, its rank, name or check, or
that it is done).

## Words for a running change

When the person gives words for a change at `stage: build` that answer no question you asked
them (*keep the screen in this change, build it in mock mode*), they are a direction. `Write`
them, as they gave them, on one line, to that change's `.sdlc/work/NNN-slug/runs/tell.md`, then
have the script write them into its ledger:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction
```

It appends `- [x] R<n> (person, direction): <their words>` to `decisions.md` and removes the
words file. It records the write as the person's, so an agent session running meanwhile is never
stopped for it. Never `Edit` `decisions.md` for a direction. Say back which change the words are
for, the `words` the script reports it wrote, exactly, and that they reach its builder at its next builder step (a rework, a fix, an answer, a mend,
or the `direct` step `verdicts` then names). When their words don't name the change and more than
one is building, ask which first. Never put the words on a command line, never record words they
neither gave nor approved as shown, and never add your own reading of them unasked. The builder
raises a direction that contradicts a numbered requirement as a blocking decision, and at Tier 2
one that asks for what no requirement covers as a blocking decision offering `add a requirement:
…`; each comes to the person as any `decide` does. A refusal from `tell` is reported, and nothing
is written. At `stage: test` write none: point them to `/sdlc-factory:decide`, or to a restart's
`yes, <words>`.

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

It writes both lines in one write, recorded as the person's, removes both files, and reports
`words` and `clarified_from`: say both back, exactly. It refuses a `runs/tell-from.md` that is
missing, empty, over one line or the same as the clarified text, and a plain `tell` while
`runs/tell-from.md` still holds words: write it empty, or rerun with `--clarified` and both files
fresh.

## A finding's answer

When the person answers a finding while the change is at `stage: build`, `Write` their words, as
they gave them, to `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to <D>
```

It ticks the finding with their words, and refuses any line that isn't an open finding. Show
the person the `words` it reports it wrote, exactly. An answer that needs a sentence of context
to stand alone gets a clarified text, offered, asked and recorded as *A clarified text* under
*Words for a running change*, above, says: the dialog's options preview the ticked line and its
`  - CLARIFIED FROM: <their words>` line, last in the finding's indented lines, and on the
clarified option `Write` the approved text to `runs/tell.md` and their words to
`runs/tell-from.md`, then run `tell <NNN> --to <D> --clarified`.

## Words about the queue

When the person tells you something about the queue rather than one running change (*hold 431
until we've read 430's design*, *land 430 alone first*, *refactor the deploy handling*), it is an
instruction, and it goes in the supervisor ledger, in the git common dir, where it outlives this
session's context. Record it only on the person's words or on a text they approved as shown,
never on a reading of yours they didn't approve. Record the mechanism first where one
carries its effect: a hold through `hold` (`hold.md`), a direction through `tell`, a
seed's wait as an `After:` line through the register's skills. Then `Write` their words, as they
gave them and of any length, to `.sdlc/reports/instruction.md` in the main checkout. Draft
how-to-check words from what the repo already has (a command, a file, a count `status` gives),
show them to the person beside their words, and `Write` them, as shown, to
`.sdlc/reports/instruction-check.md` there; with none, write no file. Draft a short name too, one
line that says what it is for (*Build the newer milestones*), show it beside the words with the
check, and `Write` it, as shown, to `.sdlc/reports/instruction-name.md` there: the board and the
update show it in place of the words, which are kept as given. Then run:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --rank <n> --names <ids>
```

When their words lean on what a later session can't see (as *A clarified text* under *Words for
a running change* says), you may offer a clarified text instead. Show the clarified text, their
words and the how-to-check words in one `AskUserQuestion` dialog, its options recording the
clarified text or their own words, each previewing the line it records; a typed correction is
shown again, and a dismissed or empty answer records nothing. On the clarified option, `Write` the
clarified text to `.sdlc/reports/instruction.md`, their words, as they gave them, to
`.sdlc/reports/instruction-from.md`, and the how-to-check words to their file, then run:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --clarified --rank <n> --names <ids>
```

The line's `words` is the clarified text, and its `clarified_from` their words. It refuses a
from-file that is missing, empty or the same as the clarified text, and a plain `instruct` while
the from-file still holds words.

`--rank` is the rank the person gave it, 1 at the top, which makes it a focus item; leave it out
for a standing instruction, applied as written. `--names` is the change numbers and seed ids it
names, comma-separated, left out when it names none: `start` shows a line beside each change or
seed it names. It appends a line with the next `S<n>` and removes the files it read. Say back the
`id`, `name`, `words`, `rank`, `check` and `clarified_from` it reports, exactly. Never put the words
on a command line, never record words they neither gave nor approved as shown, and never edit the
ledger. A refusal is reported, and nothing is written.
When the person re-ranks a line (`none` unranks it), or gives it new how-to-check words through
the check file, or a new name through the name file (a line written with none, too, once they
have seen the name you drafted), leaving `--rank` out when the rank stays:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n>
```

When the person says a line is done (you may propose it, never decide it):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
```

Read the open lines, ranked first, with:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --list
```

A `stale` line, written before ranks, names a `lands:` change that was dropped: ask the person
whether to close it.
