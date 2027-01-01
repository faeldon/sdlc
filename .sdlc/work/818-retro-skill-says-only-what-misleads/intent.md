---
id: 818
slug: retro-skill-says-only-what-misleads
tier: 1
impact: none
stage: shipped
created: 2027-01-01
opened: 2027-01-01T15:09Z
updated: 2027-01-01
shipped: 2027-01-01
idea: 2027-01-01-9
depends_on:
serves: [O7, O5]
origin: self
---

# 818 — The retro skill explains only the figures that could mislead

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The retro skill is the plugin's largest: about 12,000 tokens, all of it read on every run. Over a
third of that, about 4,400 tokens, is Step 0's list of what each part of `sdlc.py retro`'s output
holds. Most of the list repeats what the output already says: the names of its fields, and the `n`,
`why`, `note` and `missing_because` beside the figures. `docs/REFERENCE.md` describes the same
fields again.

Some of it does matter. A figure can be read wrongly in ways its name doesn't show: a review whose
state is `unknown` is not a clean review, and a finding on the same file as a bug is not proof that
the review saw the bug. Those rules are buried among the field lists, and several are said twice,
once in Step 0 and again in the Step 2 pass that uses them.

## Outcome

- Step 0 no longer lists the output's fields. Each rule that stops a figure being misread is still
  in the skill, said once, where the figure is used.
- The skill is at least 11,000 bytes smaller than the 48,282 it holds after 813, and a test keeps it
  from growing back.
- `sdlc.py retro` prints exactly what it printed before. The text is cut, not moved somewhere that
  is also read on every run.
- **Moves O7:** the tokens of every `SKILL.md`, side file and agent prompt fall by about 2,800.
- **Moves O5:** each retrospective reads that much less before it starts.

## Adds or removes

Removes prose. It adds one test, a size budget like the ones ship and setup have.

The seed proposed having the script print what a block means beside the block. This doesn't: every
run would still read the text there, so it would move the tokens without saving them.

## Affected

- **Area:** the retro skill.
- **Files & components:** `skills/retro/SKILL.md`, `tests/test_skills.py`, `tests/test_findings.py`,
  and `docs/REFERENCE.md` only where a fact cut from the skill is not already there.
- **Downstream:** every host's `/sdlc:retro`. Its steps, its question and what it writes stay as
  they are.
- **Contracts:** none. The WAIT, `allowed-tools` and the output's shape don't change.

## Constraints

- No rule about reading a figure is lost. Where a test pins one, the test follows the rule to where
  it now lives; it is not deleted or weakened.
- Nothing is moved into a side file that every run would read.
- Steps 4 to 7, the question and the out-of-scope list keep their words.

## Open questions

None.

## Approach

Replace the list under "What `retro` gives:" in Step 0 with two short parts:

1. **How to read the output:** the top-level names group the figures, each pass in Step 2 names the
   ones it reads, and `docs/REFERENCE.md`, *Retrospectives*, describes any field whose name isn't
   enough. Then the rules that hold everywhere, once each: a null is unmeasured, never zero, and its
   `why` or `missing_because` is beside it; `unknown` is never good news or bad; a figure is read
   with its `n`, and a small `n` or a `greyed` one is a hint; check `process.underneath.changed`
   before reading any trend.
2. **What a name doesn't say,** one line each, only for the figures no pass already covers.

Move each other rule into the Step 2 pass or the later step that uses the figure, unless it is
already said there. At least these must survive, each once:

- `rework` is only what someone declared. `rework_questions` are questions, never counted.
- A change with no `origin:` is `unknown`, never `self`.
- `hosts`: never name one, and `setup_recorded` is the version its setup last recorded, not the one
  it runs.
- `bugs`: `on_paths` is never evidence that the review saw the bug; a `review` of `unknown`, or a
  null `names`, is never a clean review; `unattributed` and `unknown_details` make the figures lower
  bounds; the approvals in `by_approval` are never folded together; a `not_yet` version isn't judged.
- `by_way`: a change built by hand is missing its dollars, never $0.
- `follow_through`: a `same_title` is a question, never a count.
- `direction` and `milestones`: a `vanished` seed left with no record, a `dropped` one was retired on
  purpose.
- `metrics`: stops are upper bounds; the kinds of `extra`; `uncaptured` changes are not guessed at;
  dispositions count only the `answered` changes; `in_change` is not the follow-up `rework`.
- `spend`: an `unrecorded` change is in no call or word figure.
- `architecture`: what null `lines` mean, with and without `gone`.
- `changes`: a null `release` means its users haven't had it.
- `product`: what each `why` of an `uncited` goal means; `evidence` is passed through unread.
- `harness`: a wrap is never proposed for adoption, since `elsewhere` is unmeasured.
- A `problems` entry is reported, never guessed around.

Then set the budget test beside `test_survey_s_skill_stays_under_its_budget`, in bytes, at the size
the skill comes to rounded up to the next 500, and never above 37,500. List the cut facts that
`docs/REFERENCE.md` lacked and add them there, in its own words.

To prove nothing was lost, the builder's report gives a table with one row for each of the old
list's bullets: what was kept and where it is now, and what was cut and where else it is said (a
field's own name, a key in the output, or a REFERENCE.md line).
