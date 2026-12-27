---
id: 642
slug: evidence-informs-never-stops
tier: 2
impact: patch
stage: shipped
created: 2026-12-28
opened: 2026-12-27T16:21Z
updated: 2026-12-28
shipped: 2026-12-28
idea: 2026-12-28-1
depends_on:
closes: [641]
serves: [O7, O6]
origin: self
---

# 642 — The evidence check informs the reviewers and never stops a build

## Problem

The factory stops a builder's report, and a resolver's, when a command its `## Evidence` cites
can't be matched to a green run in the session's evidence record (`plugins/factory/scripts/evidence.py`,
`_judged()`, read by `factory.py verdicts` as a `stop` with `way: mend`). The supervisor then runs a
mend session to rewrite the report, and a second failure in the round needs a paid reask. The guard
was meant to keep a false claim of success (a red suite called green, stale text called gone) from
reaching the reviewers and the person.

An audit of every builder stop in history with mend cause `red-run`, `never-run` or `no-exit`
(59 stops across 51 changes, plus 638, 639 and 640 on 2026-12-27: 62) found it never caught one:

- 41 were true claims cited in a form the check couldn't read: a run behind a pipe or a `;` chain,
  a backgrounded run with no exit, grep's "found nothing" exit 1 cited without `! `, a deliberate
  red run to prove a test can fail followed by a green one in a wider run (640), a command under a
  `cd`-led chain.
- 17 were the check misreading the record: 13 a command after a heredoc in the same call (fixed
  later by 352), and 607's two, where the record wrote a `git grep`'s exit 1 as 0, so a true "no
  stale docs" citation was refused and the change sent to a paid reask.
- 3 can't be told, the refused report not kept; every sign points to a miscite.
- 1 was false (431): a stale line still claiming a test failed after the person's fix made it pass.
  False in the safe direction; nothing broken would have reached review.

Every one of those changes then passed its round gate and its reviewers. Each stop cost a mend
(30 seconds to 11 minutes, about $0.15 to $0.20 apiece, on 2026-12-27) and some a full paid reask
(431, 554, 607 twice). Meanwhile the rules have grown back after 550 cut them: 582, 607 and 611
added pipes, chains and recorded stage exits, `evidence.py` is 1,763 lines again, and the builder's
prompt carries a paragraph on how to cite. The round gate already runs the full suite on every
build before any reviewer reads it, and the test reviewer already checks that tests can fail.

The person's rule, from the discussion: working, high-quality code matters more than following a
process step that adds no value to it. Showing proof is more valuable than only saying, but proof
is neither necessary nor sufficient for working code; "shown, not said" is read that way.

## Outcome

- No builder or resolver report is refused, and no change stops or is mended, for what its
  evidence citations say or how they are worded. `verdicts` never names a mend or a reask for
  evidence, and the evidence mend causes (`red-run`, `never-run`, `no-exit`, `part-run`) are no
  longer written.
- The builder's and the resolver's reports no longer carry a `## Evidence` citation section: each
  says in prose what it ran and what it saw. Their prompts, and the prompts that restate the rules
  (`mend.md`, `patch.md`, `resolve.md`, `train-resolve.md`), lose the citation instructions.
- The evidence record stays as it is: written by the script from each session's own stream,
  redacted, vouched and committed.
- The code and test reviewers and the approver are pointed at the record beside the report they
  read, and told that a claim it contradicts is a finding like any other. A reviewer's finding that
  cites the record is the only thing that acts on it.
- `evidence.py` keeps the record's writing and loses the citation matching and judging that only
  served the stop, with the tests that pinned them; the module is measurably shorter.
- The factory README's *Shown, not said* principle is reworded to the person's reading.
- `./check.sh` passes.
- **Moves O7:** the citation rules, and the prompt text that served them, leave; what the plugin
  says to the model gets smaller.
- **Moves O6:** factory changes stop less often for nothing the person or the code needs: the next
  retrospective shows no evidence mends.

## Adds or removes

Almost all removes: the citation judge, the stop and mend it drives, its mend causes, the citation
section and its instructions in five prompts, and the tests that pin them. It adds one line to the
reviewers' and the approver's prompts pointing at the record they can already open. Removing the
record too would save little (the script writes it for free) and would leave a reviewer nothing to
check a claim against.

## Affected

- **Area:** the factory's evidence check, its stop and mend, the agents' prompts, and what reads
  the mend causes.
- **Files & components:** `plugins/factory/scripts/evidence.py`; `factory.py` (`verdicts`, the
  mend), `landing.py`, `patch_round.py`, `run_state.py` and `train.py` where they call the judge or
  name its causes; `scripts/run_records.py`, `scripts/retro.py`, `scripts/sdlc.py`,
  `scripts/closing.py` and `scripts/board.html` where they read mend causes or never-ran findings;
  `plugins/factory/agents/builder.md`, `resolver.md`, `reviewer-code.md`, `reviewer-test.md`,
  `approver.md`; `plugins/factory/prompts/mend.md`, `patch.md`, `resolve.md`, `train-resolve.md`;
  `plugins/factory/skills/build/SKILL.md`; `plugins/factory/README.md`, `docs/REFERENCE.md`,
  `docs/FEATURES.md`, `docs/RETRO-SCORECARD.md`; `tests/test_evidence.py`,
  `tests/test_evidence_record.py` and the tests that drive an evidence stop.
- **Downstream:** every factory run (fewer stops); the board and `status`, which show a mend; the
  retrospective, which counts evidence mends and never-ran findings; committed records from past
  runs, which every later reader must still read.
- **Contracts:** the evidence record's format and its vouching in the records ledger; the
  `Sdlc-*` trailer and metrics contract if a mend count is recorded there; `KEPT_APART` and the
  module pins in `tests/test_modules.py`; the copies `run_records.py` holds; the tests that pin a
  skill's side files and allowed tools.

## Constraints

- The record and its vouching don't change: a record already committed reads as before.
- A report that never ran anything at all, and a reply that won't parse (no verdict, no decision
  line), still stop as they do: those are not citation judgements.
- The behaviour reviewer's own check, that its latest run started a call and gave an exit
  (`RAN_NOTHING`, 563), stays as it is in this change.
- The retrospective still reads past windows: history that holds evidence mend causes is still
  counted for those windows, never misread.

## Open questions

- ~~Does the resolver's report lose its citations the same way, read by the landing review that
  already re-reviews a resolved conflict?~~ Resolved: yes; nothing judges its citations today, so
  only its prompt changes (spec R10, R11).
- ~~What does the retrospective count in place of the evidence mend causes: nothing, or reviewer
  findings that cite the record, so a rise in false claims would show?~~ Resolved: reviewer
  findings that cite the record, `record_findings` (spec R9).
- ~~Which of `evidence.py`'s readers outside the judge (the never-ran findings, `run_records.py`'s
  copies, the board's mend label) go, and which stay to read past records?~~ Resolved: the writers
  go, every reader of past records stays, and the board's mend label is generic (spec R7, R8,
  Design).
- ~~Is a reviewer told to read the record always, or only where the report's claims carry the
  change (a deep diff, a sensitive path)?~~ Resolved: always, in one line (spec R11).
