DECISION: ESCALATE

**Why:** Round 2 is all `VERDICT: PASS`, the round gate is green, and all four changes kept from round 1 were made and tested. One Medium from the security reviewer is still open in code the rework didn't touch. It can make `train --aside` report success while set-aside code stays in place, so a person should decide on it before it lands.

**Open items**
- security (round 1, Medium, not raised again in round 2): `plugins/factory/scripts/train.py` `_set_aside()` passes paths to git as pathspecs, with no `--literal-pathspecs`.
- docs (nits, minor): the README `handback` row doesn't mention the `landing` block, and a few lines run past the wrap width. These are filed as minor in `findings.md`.
- code (nit, minor): `landing_facts()` has two near-identical dict builders. This is also filed as minor.

**Decisions to confirm**
- D1 is a `finding` line from the builder. It asks nothing of the build, so it isn't a reason to escalate. Its yes records it as seen. It matches the `notes.md` item below.

**Other reasons to escalate**
- ESCALATED: look: `plugins/factory/scripts/train.py: _set_aside()` (the four git calls at about lines 1456–1468) — a path holding `*`, `?` or `[` (for example `app/[id]/page.tsx`), or starting with `:(`, is read as a pathspec. It can match other files in the change's worktree, so `--aside` can report success while set-aside code stays in place. The fix is `--literal-pathspecs` on each call, as `landing._stage()` and `closing.py` already do. Accept as built, file it, or send it back.
  - RISK: medium: a wrong match leaves set-aside code in the worktree while the train believes it was set aside.

**Seen at the landing**
- SHOWN: R1 (the person's revise) dropped nits R20 and 2026-12-27-4, and 2026-12-27-2 from R19. The build follows it, and the whole-line rule is kept for the new EVIDENCE readers — so the person can see their revision was applied.
- SHOWN: Round 2's security reviewer ran no tests, and the test reviewer ran only four tests by name. The round gate (`./check.sh --round --remote`) is the full run, and it is green.

**Acceptance check you asked about:** "The docs name the paired rounds" needs no rewrite. It already joins whitespace through `j() { tr -s '[:space:]' ' ' < "$1"; }`, so a rewrap can't fail it. Every grep is positive and `-F`, so it can't pass vacuously. It does not compare against `"$SDLC_BASE"`, and it doesn't need to. It would fail only if a change stacked below it rewords one of those exact phrases, which is unlikely. The other check, "The build skill reports the landing facts", is also whitespace-joined and positive.

**For the person at ship:** look first at `train.py`'s `_set_aside()` and `_round_step()`'s `aside` branch, then at `_pair_rerun()` and `_pair_step()`. The new tests are in `tests/test_train.py` and `tests/test_patch_round.py`. No published interface is touched beyond what the approved spec names.

- IMPACT: minor — a train can now pair the rounds of two changes a marshal's two-change `FAULT` proves, and `train --aside <NNN>` is new.

- UNDONE: `train._put_back()` ignores `landing._amend_record()`'s refusal. A change whose train round left code edits outside its folder (a round stopped on its third red gate, or ejected while running) keeps `runs/land-step.md` dirty, and `git reset --keep` refuses: `--eject` exits "couldn't put <change> back", and `--stop` reports it as a problem (581's own running-round case asserts only its exit). This predates 614; 614's R11 test ejects before the builders run, so it never meets it. Worth a change of its own: refuse naming the round's edits, or carry them. → seed: train put-back refuses naming the round's code edits, or carries them
