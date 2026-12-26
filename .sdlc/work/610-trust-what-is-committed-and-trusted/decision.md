DECISION: READY

**Why:** All five reviewers passed in round 1. The gate record is green. The leak scan now reads committed text, and its tests fail on the old code. The drop reader's `TRUSTED` filter and the `there()` skip already existed or stay, as `plan.md` explains. One real fault is left, in the helper `there()`. It sits outside the named function, so `notes.md` carries it.

**Open items**
- `there()` in `post_verdict()` and `post_notes()` matches any earlier verdict or notes on the issue, not the one being posted. A stopped re-triage can lose its new verdict. This is `notes.md`'s one unticked line, raised by the builder and the behaviour check.

**Decisions to confirm**
- D1–D6 are agent findings. They need nothing from the person, and the landing shows them.

**What the person should see at the landing**
- SHOWN: The title says an unreachable skip goes, but `_post_once()`'s `there()` is reachable and stays. `test_a_stopped_verdict_posts_once` reaches it, so the title no longer matches what the change does.
- SHOWN: Nit 2026-12-26-31 was already done by 590's patch round, so this change builds nothing for it. The existing test pins the filter.
- SHOWN: The change touches `train.py`, which `[review] sensitive` names. The landing question will show that.

**For the person at ship**
- Start with `plugins/factory/scripts/train.py: pushed_leaks()` and `_pushed_texts()`. They add the committed-text read, and hits are the union of both reads, so no hit is lost.
- No published interface changed.

- IMPACT: patch — the landing's leak scan now also reads committed text, so it only gets stricter.

- UNDONE: `there()` matches too much: `post_verdict()`'s is `number in verdicts(home)`, any verdict on the issue, and `post_notes()`'s is `ident in seen["notes"]`, any notes for the entry. A run stopped after `sending` but before a *new* verdict (or new notes) was posted, on an issue that already holds an older one, reads the older as this one and never posts it. `there()` should compare the parsed verdict (or the notes' text) with what this call posts. Outside the named function, so left here. → seed: `there()` in triage's verdict and notes posters should compare what this call posts, not any earlier verdict or notes
