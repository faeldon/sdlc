# Ship — assumed decisions

`preflight`'s `branches` names this file when its `decisions` part lists an open line in the
change's `.sdlc/work/NNN-slug/decisions.md`: a call an agent of the optional `sdlc-factory` plugin
raised that no one has answered, whether or not its run reached its approver. A run that stopped
before then (an evidence stop, a third red gate) has no `decision.md`, so `factory.md` isn't
named, and this file alone shows what the build assumed.

The ledger's lines: `- [ ]` open, `- [x] … → decided: <answer>` the person's, and two marks that
are neither decided nor assumed, `→ superseded by D<m>` (a default a later one replaced) and
`→ settled by the approver: <reason>`. A `default` line is a call the build went ahead on; a
`blocking` line is one it stopped for; a `look` line is the approver's reason, never asked here.
Indented `- OPTION:` and `- WHY:` lines under a line are its alternatives, the default first, and
why the agent chose it. `preflight`'s `assumed` and `blocking` lists hold each open one, with its
id, who raised it, and, for a default, its `options` and `why`.

## Step 0

**An open blocking line stops ship.** `preflight` lists it under `decisions`' `blocking` and in
`problems`: the build stopped for an answer it never got, so there is no default for a yes to
confirm, and the code may need rebuilding on the answer. Say which, and stop. When `config`'s
`factory.enabled` is true, name `/sdlc-factory:decide <NNN>`, where the person answers it; else
say that the line needs their answer, ticked as `- [x] … → decided: <their words>`, before ship
runs again. An open box the ledger can't read is a problem too: say so and stop.

## Step 4

**Assumed decisions.** Show every decision in `decisions.md` still unticked: each is an
assumption the build rests on that the person hasn't confirmed, and the approval below confirms it
or sends the change back. Show each open default with its `- OPTION:` and `- WHY:` lines as the
ledger holds them, the default first, under its id and who raised it. A line marked `→ superseded
by D<m>` is no assumption the build rests on: show it as one line beside D<m>, the default that
replaced it (`D2, superseded by D4: …`), never as its own open item. When `factory.md` is named
too, a default the approver carried to the landing has its `- CONFIRM:` reason beside it there.

The question confirms each one as shown, and `preflight --question` and `--preview` read them for
themselves, so none can be left out. A default the person wants otherwise is an "edit the message"
answer: note their words, and ask again with `--changed D<n>` for it, on both the question and the
preview. A changed default whose code must change to match is a finding of ship's own, with its
`Fix:` line when the edit is plain, or `open` when it isn't, and asked as any other.

## Step 6

After the yes, before `ship`: tick each default the person changed, in place, with their answer,
`- [x] D<n> (<by>, default): <question> → decided: <their words>`, the indented lines under it
kept. Their words go in the file, never on a command line. Then `ship` takes `--confirmed` with the
rest, `--confirmed D2,D3`, the ids the question confirmed as shown, which the script ticks in the
landing's own form. It refuses while a default or blocking line is still open, and a refusal means
one was missed: ask, never tick a line to get past it.
