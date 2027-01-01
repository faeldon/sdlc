---
name: survey
description: Survey the costliest tests and the code they pay for — from the last committed retrospective report and git, Explore agents read the test files, the test harness and the code units you rank by, a second one tries to refute each finding, and after one approval a report under .sdlc/reports/ lists the Tests and Code findings with corrected figures, then prints one /sdlc:idea line per theme for you to type. Use when the retrospective says tests are due a look, or when you choose. Not for bug hunting (/sdlc-factory:review), not for filing a seed (/sdlc:idea), and never for editing a test or the code.
argument-hint: "[--unit <unit>] [--tests N] [--code N] [--paths <path>…] [<path>…]"
allowed-tools:
  - AskUserQuestion
  - Read
  - Write
  - Agent(Explore)
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py survey *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py survey-report *)'
disable-model-invocation: true
---

# Survey — read the costliest tests and the code they pay for

Bad test design is often bad design in the code under test, so this skill reads both. Readers
alone overstate, so a second reader tries to refute each finding before it reaches the report.
Where the code's design causes test cost, the code changes first.

**Read-only but for its report.** It edits no test and no code, files no entry, commits nothing,
and runs no host command.

## Step 0 — The reading list (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config
```

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py survey <args>
```

`<args>` are this skill's arguments as given. `survey` reads the last committed retrospective
report and git, never the suite. Its `tests` are ranked by the report's seconds, which
`retro.test_times` gives, or are the drifted tests, each with its `failures`: the recorded gates
its kept cases failed in and the last, null when nothing is recorded, a minimum from gate records
alone; its `code` units by the `--unit` rows `retro.indicators` gives; `cost` says which is
unmeasured. When `question` is null, say `why` and stop.

## Step 1 — Show what would be read

Show `preview` as printed. When `code` is empty and `units` isn't, say that `--unit <unit>` ranks
code units by one of them.

## Step 2 — WAIT for explicit approval

Ask `question` as `survey` printed it:

> `Survey <test files> and the test harness, <code units> by <unit>, at most <runs> agent runs? (yes / change the scope / no)`

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in
them an option in that order, labelled as written, `header` the skill's name, and `survey`'s
`preview` as printed as the `preview` of each yes option. A preview past 40 lines keeps its
approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
text, answers in parentheses, right after what the preview holds, and stop.

`change the scope`: ask which paths, counts or unit, run `survey` with them, and ask again.

## Step 3 — Read, then try to refute

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py survey-report
```

It prints `report`, the path the report goes to.

Spawn the readers in one message, each an `Agent` call with `subagent_type: "Explore"`: one per
file in `tests`, one for the test harness (the shared setup those files use) when `harness` is
true, and one per unit in `code`. A reader's prompt holds only its rows from the reading list and
their paths (a unit's also its `paid_by` files), never a host command's output or
`retro.evidence`, and tells it to run no command and write nothing. Each finding it returns names
its list (Tests or Code), its file or unit, what is wrong, the change, and the figure it would
save, in the unit of the row it rests on. A finding that changes production code also says what
the fix would break and what still covers the behaviour.

Then spawn the checkers in one message, each an Explore agent too: one per reader, given its reply
and the whole reading list. Each checker tries to refute each finding and gives a verdict, `holds`,
`in part` or `does not hold`, with a corrected figure.

## Step 4 — Write the report

`Write` it to the printed `report`:

- `# Survey <date>`: the retrospective report's date and age, the unit ranked by, the runs made,
  and the findings counted by verdict;
- `## Tests` and `## Code`: each finding with its verdict and the corrected figure, never the
  reader's;
- `## Unread`: `unread`, and any reader that returned nothing;
- `## Seeds`: the themes, each drawn from findings that hold or hold in part.

With `cost.code` unmeasured, the report proposes no structure seed: no Code theme.

## Step 5 — Report and stop

Give the report's path and the findings counted by verdict, then print one line per theme for the
person to type:

`/sdlc:idea <theme>: <what to do> (findings in <report path>)`

A code theme is printed before any test theme whose cost it causes, and that test line says it
follows the code theme. Then stop: it files nothing and commits nothing.

## Out of scope

- Editing a test or the code, or filing an entry: the person types each `/sdlc:idea` line.
- Running the suite or any host command: `retro.test_times` and `retro.indicators` run at the
  retrospective, and reach this skill only through its committed report.
- Bug hunting on standing code: `/sdlc-factory:review`.
