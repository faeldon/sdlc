VERDICT: PASS

No doc says anything false after this diff, and I found nothing the diff adds that a reader needs and can't find.

The prompt listed no stale lines, so I searched for them myself. A search for `acknowledge`, `a look as seen` and `answered seen` across `README.md`, `docs/`, the factory README, `AGENTS.md` and `.sdlc/SDLC.md` found none left over. The two `seen` hits in `docs/REFERENCE.md` (lines 1024 and 2019) are correct. They describe a look answered `seen` before the new choices and the `looks` metric's `seen` bucket.

The diff updates these docs to match its behaviour:
- **`docs/REFERENCE.md`:** the Needs-you texts, the escalation-cleared rule, the `looks` metric buckets, and a new "What the approver shows, and what it asks" bullet.
- **`plugins/factory/README.md`:** the `decide` description, the `[autopilot.debt_weights]` `look` key, and autopilot's "none of its calls is yours" paragraph.

## Notes
- NIT: docs/REFERENCE.md:1011-1024: the "needs you" sentence is one very long run-on and hard to scan {docs S low}
- Done well: the new REFERENCE bullet says each behaviour once, and the factory README points to it instead of repeating the detail. The deprecated `look` weight is annotated in place instead of being removed.
- I read the diff of `docs/REFERENCE.md` and `plugins/factory/README.md`. I grepped `README.md`, `docs/CONTRIBUTING.md` and `AGENTS.md` for look, seen and ESCALATE wording. I ran no other commands. I did not check line-by-line that the REFERENCE text matches `factory.py`'s exact strings.
