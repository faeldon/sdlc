The exit summary's `next` key is already `reading.get("next_landing")`, so the doc is correct for the exit JSON. That is a separate emit from `done()`, whose `next` is the step name.

- DROPPED: docs: C1: plugins/factory/skills/land/resume.md:56: wrong key `next` — the doc says "exit JSON", and the exit summary (train.py ~3219) sets `"next": reading.get("next_landing")`, so `next` is right there. The `out["next_landing"]` at ~869 and `done()`'s `next=step` belong to the per-step reading, which resume.md line 61 describes as "its reading's `next`".

## Notes
I read resume.md and train.py and ran nothing. The doc could say outright that the exit JSON's `next` differs from the reading's `next`, but that is a clarity nicety, not a defect.
