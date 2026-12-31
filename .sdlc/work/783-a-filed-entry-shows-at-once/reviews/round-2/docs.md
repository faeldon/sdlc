VERDICT: PASS

The docs are true after this diff. I checked them against the code in `fresh()`, `_wrote()` and `_touched()`. The five-minute window is `REGISTER_EVERY`. An issue leaves `wrote` once the listing shows it as read. An issue that can't be read keeps the listing's copy. `docs/REFERENCE.md` says all three. The module docstring in `scripts/register_github.py` carries the new `wrote` mechanism, so the docs have no gap there.

## Notes
- NIT: docs/REFERENCE.md:1570-1596: the diff re-wraps the whole "Every write is recorded first…" paragraph, though only a few sentences changed. The real edits are easy to miss in the diff. {docs S low}
- NIT: docs/REFERENCE.md (the cache paragraph): "each reading reads the issues it touched directly" is about `fresh()`. A show-only reader inside the five minutes gets the copy that `fresh()` saved after the write. The sentence is true in effect. {docs S low}
- Done well: the cache paragraph says an entry just written shows at once, and it states the limits: five minutes, and an unreadable issue keeps the listing's text. The R1 rewording, "With nothing in dispute, a run's checks read no issue more", matches what the code now does.
- I read `docs/REFERENCE.md`'s register passage and the diff of `scripts/register_github.py`. I did not read AGENTS.md, README.md or CONTRIBUTING.md in full. I ran no commands beyond `git diff`.
