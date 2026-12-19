---
id: 473
slug: unsplit-citation-says-why
tier: 1
impact: patch
stage: shipped
created: 2026-12-19
opened: 2026-12-19T13:26Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-30
depends_on: []
serves: [O3]
origin: host
closes: [472]
fixes: [2026-12-19-30]
---

# 473 — A citation inside a call the evidence check can't split says so, and what to run instead

## Problem

**A cited command inside a longer shell line is refused as never run, with no word of why
(2026-12-19-30, #472).** Since 249 and 263 the evidence check counts a cited command as run when
it is one part of a call the session ran: a stage of a `|` pipeline or one command of a `;`, `&&`
or `||` chain (`command_parts()` in `plugins/factory/scripts/evidence.py`), a `2>&1` aside. A
plain `<cmd> 2>&1 | tail -5; <other>` splits that way today, and a behaviour reviewer citing
`<cmd>` passes. But `command_parts()` keeps a call whole, on purpose, when it holds a `$(…)` or
backtick substitution, a `( … )` subshell, a background `&`, a `|&`, a `<<<` here-string, a
heredoc it can't read or an open quote. A citation of one command inside such a call then matches
no part, and the refusal reads only `the session never ran it; it ran \`<the whole line>\``
(`CITED_NEVER_RAN`): it doesn't say the line couldn't be split, or why, or what to do.

In another repo, a behaviour reviewer's reask came back `VERDICT: PASS` with such a citation, the
round's mend and reask already spent, so the run stopped with way `hand`, though every review was
in. The person and the agent both read the refusal as the check failing to match a command it had
plainly run.

## Outcome

- When a citation matches no run but is, word for word, one command inside a call the session ran
  that `command_parts()` kept whole, the refusal says so: that the call couldn't be split into
  its commands, the reason (a substitution, a subshell, a background `&`, a here-string, a heredoc
  it can't read, an open quote), and to run the cited command on its own and cite that.
- Every other refusal, and every citation that passes today, reads exactly as before; nothing
  that is refused today passes.
- The builder's and behaviour reviewer's prompts (and the resolver's, where it cites) say to run a
  command they will cite on its own, or in a plain `;`, `&&`, `||` or `|` chain, never inside a
  substitution, subshell or background job.
- Tests in `tests/test_evidence.py` cover each reason the call stays whole, a plain chain that
  still passes, and a citation that is in no call at all, still refused as before.

## Adds or removes

Adds a reason to one refusal, and one sentence to the prompts. Removes nothing; splitting such
calls instead would read a part's exit where the shell doesn't give it, which the check refuses on
purpose.

## Approach

Give `command_parts()` (or a sibling beside it) the reason it kept a call whole, without changing
what it returns to every other caller. In `evidence_problems()`, where a citation is about to get
`CITED_NEVER_RAN`, look for a call whose text contains the citation's command as a whole word run
and which stayed whole, and give a new refusal, `CITED_UNSPLIT` (its words in `evidence.py`, said
once beside its kin), naming the reason and saying to run the command on its own. The prompts'
sentence goes where each already says to cite a command exactly as it ran
(`plugins/factory/agents/reviewer-behaviour.md`, `builder.md`, `resolver.md`, and
`plugins/factory/prompts/mend.md` where it repeats the rule). Tests beside the existing parts tests.

## Constraints

- The evidence check stays the one judge (`evidence_problems()`), its rules stated once in
  `evidence.py`'s docstring, which gets the new refusal.
- No citation that is refused today passes, and none that passes is refused.
- Nothing names the repo the report came from.

## Open questions

- Should the substring match be loose (the citation's words anywhere in the call) or only at
  a command boundary the script can still see? This change takes a whole-word run anywhere, since
  it only changes a refusal's words.
