---
name: decide
description: Walk the person through one factory change's open decisions and assumed defaults at stage test, one at a time — each with its background, the default, the alternatives the agent weighed and why it chose the default — and after one approval record their answers in the change's decisions.md and say what the change needs next. Use after a factory run escalates, when status says a change needs its defaults confirmed, or to answer a READY change's defaults carried to the landing before it lands. Not for a run still building (the supervisor asks its own blocking decisions), not for more than one change at once, and never to rebuild, ship or land a change.
argument-hint: "[NNN] [D<n>,… — a settled or carried call to answer now]"
allowed-tools:
  - Read
  - Edit
  - AskUserQuestion
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ask *)'
disable-model-invocation: true
---

# Factory decide — the person's open calls on one change, one at a time

A factory run leaves the calls its agents couldn't make in the change's ledger,
`.sdlc/work/NNN-slug/decisions.md`: blocking decisions the supervisor didn't get to, and defaults the
build went ahead on. The approver settles the defaults it can from the spec, the code and the
rounds, carries to the landing those the build follows that the person can weigh from its
question (`- CONFIRM:`, on a READY: the landing's yes confirms them, so this skill shows them and
asks none unless the person names it), and escalates the rest, with any other reason it escalates for: a `look`, filed in the
ledger for the person to decide (accept it as built, file it in the register, or send it back for
a fix), a request to reconsider the approach, filed as a blocking line asking for a restart, or a
`gate`, which the hand gate clears once it is green on the change as it stands. What the approver
only shows (`- SHOWN:`, `- UNCHECKED:`) is no item here: the landing shows it. This skill asks the person what is left, on one change, one item
at a time, with what they need to judge it in front of them, and records their answers where the
supervisor records its own: `- [x] … → decided: <answer>`.

**It answers nothing itself.** Every answer is the person's, chosen or typed. A line the approver
settled (`→ settled by the approver:`) is its call, and a default it carried is the landing's yes
to confirm: each is shown here as one list and never asked, unless the person names it
(`/sdlc-factory:decide NNN D3`) to answer it now, which overturns a settled call they disagree with.
It starts no agent, and rebuilds, ships and lands nothing: it says which of those comes next.

## Step 0 — What is open (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ask <NNN>
```

When the person named settled or carried calls to answer now (`D3,D5`), the ids alone, run `ask`
with them instead, which puts each back among the items, or refuses one that is neither and says
what it is:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ask <NNN> --take <D3,D5>
```

`config` gives no key this skill reads; it is run so a broken `.sdlc/factory.toml` is said first.
A refusal is said, naming the change, with what the person can do instead, and the skill stops:

- **Not at `stage: test`.** At `build` or `design`, a run is still building it: its blocking
  decisions are asked in the session running `/sdlc-factory:build`, so answer them there, and run
  this again once the run reports the change ready to land. At `plan`, the change hasn't been
  built yet. At `shipped` or `dropped`, there is nothing left to decide.
- **A number that names no change**, or one `ask` can't find: say what it said, and that
  `/sdlc:status` lists the open changes, and those that need deciding under `■ Needs you`.

Otherwise `ask` prints `decision`, the approver's,
`items`, each open line in id order (`id`, `kind`, `source`, `reply`, `question`, `options`, `why`,
`escalated`, `confirm`, for a settled call taken back its `settled` reason, and for a look its
`risk` and `choices`), `settled`, the defaults the approver settled with its reasons, `carried`,
the defaults carried to the landing's yes (`id`, `text`, `default`, `reason`), and `gate`: each
`gate` reason with whether it is `cleared`, and the hand gate's `record`, or null with none.

Tell the person about each uncleared `gate` reason, naming the change: what the approver said, and
that once they have fixed it, the hand gate run from the change's worktree (the command `ask
--answered` names in `then`), green on the change as it stands, clears it; an edit after makes it
stale. Run nothing for it: the gate is the person's own command, never this skill's.

`ask` also prints `autopilot`: each line the factory's autopilot answered while the person was
away (`id`, `kind`, `question`, `answer`), its calls and never theirs. Whenever it holds any, show
them first, naming the change, under their own heading, `Autopilot's calls`, one line each (`D2
(blocking): Keep drafts 30 days or forever? → 30 days`), none of them asked. A call the person
disagrees with is fixed forward: a new seed through `/sdlc:idea`, or a revert once the change has
landed; never an edit of the ledger here.

Show first, naming the change: the approver's `decision`; the `settled` list as one block (`The
approver settled these: D3: Log the draft id? (spec R4 forbids it)`); and the `carried` list as
another (`Carried to the landing's yes: D4: Page at 50? → 50 (the spec shows 50)`), none of
either asked. Say that `/sdlc-factory:decide NNN D<n>` answers one of them now. With no `items`,
say that nothing else is open on `NNN-slug` and stop.

## Step 1 — Ask each item in a dialog of its own (writes nothing)

For each item in order, read what it needs to be judged: the reply that raised it (`reply`, under
the change's folder), around its `- DECISION:` line, and the part of `spec.md` (or the intent's
Approach, at Tier 1) it touches. Then ask it with `AskUserQuestion`, one item to a dialog, never two
items and never two changes in one: the question's text says the change's `NNN-slug`, who raised
it in which round (`source`), the background in two or three sentences of your own from what you
read, the question as the agent put it, the approver's reason it is the person's (`escalated`),
or, for a default carried to the landing, its reason the landing's yes is enough (`confirm`), the
default and why it was chosen (`why`), and each alternative with its notes. Its options:

- With `options`: the default first, labelled as its option text, then at most three alternatives,
  each its option text, its notes as the option's description. Any more are listed in the
  question's text, for the person to type.
- With no `options` (a ledger from before them, or a bare line): `keep the default` and `change it`.
  For `change it`, ask what they want instead, as text.
- A settled call taken back (an item with `settled`): the question also gives the approver's
  reason. Its options are its alternatives, each its option text (`change it` with none), then
  `leave it settled`, which records nothing and leaves the line as the approver settled it.

- A `look` item (`kind: look`, the approver's reason in `question`, its `reply` `decision.md`): read
  the decision around it, and ask what to do with it. The question names what to look at: the
  reason's text before ` — `, the file, function or contract the approver put first (the whole
  reason, when it has no ` — `), then why, and its `risk`: the severity and what breaks if it is
  wrong (`risk` null is a look filed before risks, so say none was given). Its answers are the
  three `choices`, in order, each with what it records as its description:
  - `accept as built` records `accepted as built`: the person takes it as it is.
  - `file it` records `file as seed: <title>`, or `file as bug: <severity>: <path>[, <path>…]:
    <title>`, a severity from the process doc's Bugs section: ask which and its words, as text.
    The landing holds it in the change's `entries.md`, and close files it in the register.
  - `fix it` records `fix: <words>`: ask what to change, as text. The build doesn't follow it yet,
    so `ask --answered` says `rebuild`, and a patch round builds it.

  A look is never answered for them, and never by an agent; autopilot leaves it for them too.
- The approver's `## Reconsider the approach` line (`kind: blocking`, its `source` the approver's,
  its question `reconsider the approach — <the section's first sentence>`): show the whole section
  from `decision.md` with it. Its answers are its two options, `restart`, which sends the change
  back for another build from its spec, and `keep as built`, which keeps the build and its other
  answers.
- A `finding` item (`kind: finding`, what an agent told the person in `question`, its `reply` the
  report that raised it): it asks nothing of the build and stopped nothing, but no person has
  read it yet. Show its words and who raised it, and ask whether they have read it: `seen`, or
  their own words on it, as text. A finding is never answered for them, and
  never by an agent; an answer to one sends nothing back to the build.

When an item asks the person to approve something kept outside the repo (a design, a board, a
document), the question also asks which version they approved, as text: one token with no spaces,
the version as the host names it (a design tool's version id, a doc's revision, a commit). Never
offer, guess or fill one in; with none given, the answer is recorded without one.

For a blocking item, the first option is the agent's recommendation, marked as such in its
description. Hold each answer: the option the person chose, or their words when they typed one.
Never fill in an answer they didn't give; an item dismissed, empty, timed out or refused is left
open, and said so. These dialogs collect answers and record nothing.

## Step 2 — WAIT for explicit approval

Show each answer under its id, the question and what the person chose: `D2: Page the drafts
list at 50? → 50, the default kept`, or the alternative, or the words they gave. Then ask literally:

> `Record <n> answers in NNN-slug's decisions.md as shown? (yes / change one / no)`

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and each answer as shown
above, under its id as the `preview` of each yes option. A preview past 40 lines keeps its approving
part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds
them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty,
timed out or refused is a no. If the tool is unavailable or refused, ask the same text, answers in
parentheses, right after what the preview holds, and stop.

On `change one`, ask which, ask that item again as in Step 1, and come back to this question. On
`no`, record nothing and stop.

**Do nothing more until the person says yes.**

## Step 3 — Record the answers, and say what's next

`Edit` each answered line in `decisions.md`, that line alone, from `- [ ] D2 (...)` to
`- [x] D2 (...)`, with ` → decided: <answer>` at the end of it, its indented `- OPTION:` and
`- WHY:` lines under it left as they are. A settled call the person overturned is already ticked:
replace its ` → settled by the approver: <reason>` with ` → decided: <answer>`, and add
`  - OVERTURNED: <reason>`, the approver's reason as it was, as the last indented line under it,
so the ledger keeps both calls and the build follows the person's. The answer is exactly `the assumed default, confirmed`
when the person kept the default; the option's text when they chose an alternative (or, on a
blocking line, the recommendation); and their own words, as they gave them, for anything typed.
A look's answer is exactly what its choice records: `accepted as built`, `file as seed: <title>`,
`file as bug: <severity>: <path>[, <path>…]: <title>`, or `fix: <words>`; a finding's is `seen`, or
the words they gave on it.
A version the person gave goes after the answer as ` @ <version>` (`→ decided: approved @
fig-v12`), so the builder is told to build from it and a build naming another is flagged; an answer
they typed already ending ` @ <token>` is written as typed, and is read as versioned. The preview
of the WAIT shows each answer with its version.
Then pass the ids, never the words, which go on no command line:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ask <NNN> --answered <D2,D3>
```

Say its `next` in the person's words, naming the change:

- `decide`: some items are still open (one dismissed, or left out): `/sdlc-factory:decide NNN`
  again takes them.
- `rebuild`: an answer isn't the default the build assumed, so the build doesn't follow it yet;
  or a default kept was a reviewer's or the approver's, which no builder round after it says it
  built (`unbuilt`, each by its id, source and question): confirming it chose something the code
  doesn't do yet. One that names a builder default the build follows (`D<n>`, kept, confirmed or
  settled) is built with it, and never `unbuilt`. Name each `unbuilt` line, and say so.
  Run `then`, `/sdlc-factory:build NNN`, for a READY and an ESCALATE alike: its patch round builds
  the answers on the change's branch, its decision standing (an escalation with more than answers
  open is sent back for another build instead), and the change lands after.
- `restart`: the person asked to reconsider the approach. Run `then`, `/sdlc-factory:build NNN`:
  it sends the change back for another build from its spec, never a patch round.
- `gate`: every item is answered, and a `gate` reason isn't cleared yet. `then` names the hand
  gate's command, for the person to run from the change's worktree once its fault is fixed.
- `ship`: every answer kept what was built. `/sdlc-factory:land`, from the main checkout;
  `/sdlc:ship NNN` from its worktree only for a change land refuses.

Start none of them yourself.

## Out of scope

- A run still building: its supervisor asks its blocking decisions in its own session.
- More than one change in a run: `/sdlc:status` lists which need deciding.
- Answering, settling or ticking anything the person didn't answer, or a line the approver settled
  that the person didn't name and overturn.
- Rebuilding, shipping, landing or committing the change.
