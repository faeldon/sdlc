# Idea — the grilling

> What `/sdlc:idea` reads once the person takes Step 1's offer to grill an unclear idea. `SKILL.md`
> names this file in its Step 1, and holds the WAIT that approves what the grilling settles, filed
> as the entry's design notes.

## What it is for

An idea told in a line leaves decisions open. Whoever builds it later has to guess each one, or
the factory's run stops to ask, long after anyone remembers the discussion. The grilling settles
them now, while the person is here, in a few rounds of plain text.

## The decisions, as a tree

Read the idea for every decision it leaves open: what it would do and for whom, where its edges
are, what it leaves out, and how anyone would see that it works. Some hang on others: whether a
tag survives a draft being reopened only matters once drafts carry tags. Lay them out as a tree,
each decision below the ones its answer depends on, so a round never asks what an earlier answer
could still change.

## Facts are looked up, never asked

A question the repo can answer (what a command does today, what a file holds, whether a key or a
flag exists) is a fact, not a decision: never put it to the person. Before the round that needs
facts, look each one up with an agent of its own, all of them in one message, each with
`subagent_type: "Explore"` and never another type. An agent's prompt holds the question and the
paths to start from, and nothing of what the person said beyond what the question needs.

Each answer comes into the round as a fact, citing the path it was read from. The agents read the
checkout this session is in, so the path shows which code it was. An agent that fails, or finds
nothing, leaves a decision instead: put it in that round, saying it couldn't be looked up.

## A round

Each round is one message of plain text, never a dialog. It lists the facts looked up since the
last round, each with its path, then numbers the decisions that depend on no decision still open,
and only those, each with a recommended answer and one line on why:

```
Looked up:
- <fact> (<path>)

1. <decision>? Recommend <answer>: <why, one line>.
2. <decision>? Recommend <answer>: <why, one line>.

Reply yes to take every recommendation, a number and your answer to change one (2: <answer>),
or file now to stop here.
```

A decision that neither a lookup nor the person can settle, only trying it (whether a thing is
possible at all, which of two approaches holds up, how a Claude Code built-in behaves), keeps its
recommendation and is marked in the round with what would settle it, so the person can still
decide it there:

```
3. (needs a spike: <what would settle it>) <decision>? Recommend <answer>: <why, one line>.
```

End the turn there, and read the reply:

- **A bare `yes`** takes every recommendation in the round, each as the person's decision.
- **A number with an answer** changes that one decision to the person's answer. With a yes beside
  it (`yes, but 2: <answer>`), the rest take their recommendations; without one, a decision the
  reply doesn't answer is put again in the next round.
- **`file now`**, or any words saying to stop, stops here.

The next round puts the decisions those answers opened, now that nothing above them is open, and
the facts they need, looked up first.

## When it stops

- **Nothing is open:** say so, and go on to Step 3.
- **The person says to file now:** every decision still unanswered stays open, its recommendation
  kept as a recommendation.
- **After the third round,** with decisions still open: offer to file what is settled, in plain
  text, the rest kept open in the notes. A fourth round runs only when the person asks for one.
- **A decision that needs a spike, whose answer decides whether the idea is worth filing at
  all:** the grilling stops there, and nothing is filed. Say so, naming the decision and what
  would settle it: the person settles it by trying, in a session of their own, then runs
  `/sdlc:idea` again with what that showed. A spike on a filed seed, `/sdlc-factory:spike <id>`,
  is there only with the factory enabled, and only once the seed is filed.

A grilling that shows the idea describes something already broken stops there: it is a bug, and
`/sdlc:bug` files it, as Step 1 says. One that shows an open entry already covers it goes back to
Step 0's offer to sharpen that one instead.

## What it hands Step 3

Nothing is filed or kept on disk by the grilling. What it settled is held in this session, and
reaches the person again only in Step 3's draft, as the entry and its notes, which the WAIT
approves. Step 3's row for a grilling keeps three kinds of line apart:

- each decision the person settled, as theirs, a bare yes to a recommendation included;
- each fact an agent looked up, as looked up, with its path;
- each decision still open, its recommendation written as a recommendation, never as the
  person's; one only trying could settle keeps its mark, the bullet opening with `(needs a
  spike: <what would settle it>)`, as Step 3's template shows. One the person decided in a round
  is decided, with no mark. The mark is only a line in the notes, which the WAIT approves with
  the rest; with the factory enabled, `/sdlc-factory:build <id>` offers the spike before its
  spec.

When the settled tree shows several things that could each be built and landed alone, Step 3
recommends the split, saying why.
