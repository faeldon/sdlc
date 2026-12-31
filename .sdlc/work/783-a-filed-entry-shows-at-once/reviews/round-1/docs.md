VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1570-1596: the diff re-wraps the whole "Every write is recorded first…" paragraph, though only a few sentences changed. The real edits are easy to miss in the diff. {docs S low}
- NIT: docs/REFERENCE.md (the cache paragraph): "each reading reads the issues it touched directly" is about `fresh()`. A show-only reader inside the five minutes gets the copy that `fresh()` saved after the write. The sentence is true in effect, so I'm not raising it as a CHANGE. {docs S low}
- Done well:
  - The REFERENCE.md cache paragraph now says an entry just written shows at once, and what happens when an issue can't be read.
  - It also states that nothing in dispute means no extra reads, which matches the intent's "no extra calls" outcome.
  - The `register_github.py` module docstring and the `fresh()` docstring name `wrote`, `_touched()` and the 783 reason, so the new state is documented where it lives.
- Read: `intent.md`, the full diff of `docs/REFERENCE.md` and `scripts/register_github.py`, and AGENTS.md, README.md and docs/CONTRIBUTING.md. A grep of those three for the cache, `REGISTER_CACHE` and the five-minute window found nothing that the change makes false. I did not read the test diffs closely, and I ran no commands.
