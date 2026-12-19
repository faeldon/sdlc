DECISION: READY

**Why:** Every requirement (R1–R11) has a named test or a `checks.md` section, and all five reviewers returned PASS in round 1. The gate record for that round is `GATE: PASS`. The builder's one full-run failure, a board test, was fixed afterwards. The round's gate run is the first full check of that fix. The guards that keep an unread finding from landing unseen are unchanged. These are the `finding` landing signal, autopilot's hold, and `ask` and `verdicts` listing open findings. The tick runs only for `land --by person`, and only on the finding ids that `train --begin` recorded.

**Open items:** none. The reviewers' two nits and one docs nit are not CHANGEs, and `notes.md` doesn't exist.

**Decisions to confirm:** none. There is no `decisions.md`, so no ledger line is open.

**Judgement on the walk-through:** the builder's person-run walk-through is not standing in for a test the repo could run. R8 and R9 are tested through a real train in a scratch repo. They cover the tick and its refusals, the byte-exact ledger edit, and the `Findings seen:` paragraph including a rerun. R6 covers `Findings to read:` and the question's clause through `land-check`.

- SHOWN: the `finding` landing signal is kept, so a batch holding an unread finding is never `clear` and `land --by auto` stays refused. The landing's question is the only place the person reads it. — this is why the card leaving Needs you doesn't mean unattended landing.
- SHOWN: the card still shows `N open finding(s)` on its meta line, but the finding no longer moves it out of Ready. — the person would otherwise expect it in Needs you.
- SHOWN: `test_the_card_names_its_unbuilt_answers` and `test_two_needs_keep_the_first_state_and_count_the_rest` were re-fixtured, because a READY change now has no decide step. — the edits to existing tests are deliberate.
- SHOWN: the security reviewer's nit: a finding whose own words contain ` → decided: ` is shown cut short at the landing. After the tick it is also left out of `Findings seen:`, because its answer no longer equals `seen at landing`. The code reviewer's nit: `_see_findings` rewrites `decisions.md` through `splitlines()`, which would alter lines other than the ticked ones in a CRLF file or one with no final newline. The factory writes LF files with a final newline, so neither affects normal runs.
- PERSON: the maintainer walks through the spec's Verification in a scratch host with the factory.
  1. Build a change whose builder raises a `- FINDING:` up to READY.
  2. Check it sits under `■ Ready` with its `1 open finding` line.
  3. Check `/sdlc-factory:land` shows `Findings to read:` and the clause.
  4. After the yes, check `→ decided: seen at landing` in the ledger and `Findings seen:` in `git log -1`.

**For the person at ship:** look first at `needs_of()` and `decide_step()` in `scripts/sdlc.py`. Then look at `_see_findings()`, `land_message()` and the `--begin` recording in `plugins/factory/scripts/landing.py`. The landing question's yes now also records findings as seen. That is the Tier 2 contract the spec names, and the question's own clause words it. No published interface was touched beyond what the spec names.

- IMPACT: patch — a change with only an open finding no longer sits in Needs you, and the landing lists the finding and records it as seen. Nobody holding the previous release has to do anything differently.

There are no unticked `- [ ]` items in `notes.md`, so I give no `- UNDONE:` lines. No irreversible paths were named, so I give no `- RECOVER:` lines.
