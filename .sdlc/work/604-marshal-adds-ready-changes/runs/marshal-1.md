I ruled to put 604 last: **619, 621, 604**. I didn't check the actual diffs; this rests on the sizes, paths and overlaps in the prompt.

**604 goes last.** It is by far the largest change (+985 −140). It touches two sensitive files, `landing.py` and `train.py`, and it changes the train code itself. That makes it the change most likely to need patch rounds or a put-back. On top of the stack, a patch or put-back leaves the other two standing, with no re-stack under them.

**The "overlapped first" rule doesn't change that here.** 604 is the only change the others overlap, but 619 and 621 don't overlap each other. So putting 604 first would avoid no conflicts; it would only push them into the smaller changes. Stacked last, 604 resolves its own overlaps once:
- with 619: `docs/REFERENCE.md`, `plugins/factory/README.md`, `factory.py`, `run_records.py` and `tests/test_land.py`
- with 621: `scripts/sdlc.py`

**619 goes before 621.** They are about the same size, but 619 touches nothing sensitive. 621 touches `closing.py`, `register_github.py` and `trackers/github.py`, so it is the riskier of the two.

None of the three depends on another, so any order is allowed.

RULING: ORDER 619-retro-times-every-gate, 621-setup-and-github-follow-ups, 604-marshal-adds-ready-changes
WHY: 604 is the largest and riskiest change (sensitive landing.py and train.py) and the only one the others overlap, so stacked last it resolves both overlaps once, and a patch or put-back there disturbs nothing below; 619 touches nothing sensitive, so it goes before 621.
