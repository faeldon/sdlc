VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:57: the new paragraph says every Tier 2 seed whose `After:` seeds are taken "skips the spec-writer", and that its question "offers the hold alone". That is false when the group holds a nit. The spec-writer then runs as usual (build `SKILL.md`: "A nit needs the spec's `Nits taken in:` line"), `start` refuses a Tier 2 with no spec draft, and the question is the ordinary one with the hold put first. Edit: "…and a Tier 2 whose group holds no nit skips the spec-writer. Its question then offers the hold alone, …".

## Notes

- NIT: docs/REFERENCE.md:864: a hold-only Tier 2 waiting on your yes shows on the board as "a Tier 2 has no spec draft yet", not "waits for your yes", because `seed_draft()` needs `runs/spec-draft.md` for `waits`. The sentence could say so; whether the card should instead read as waiting is a code question this pass doesn't settle. {docs S low}

**Done well:**
- `docs/REFERENCE.md` documents the `next_up.seeds` fields, and they match `_standings()`: `state`, `change`, each `After:` seed's `id`, `title`, `open` and `change`, and `depends_on`.
- The same paragraph correctly says that a dropped change no longer counts as taking an `After:` seed.
- The `status --json` help text now names `seeds`.

**Read:**
- The change's `intent.md`, `spec.md`, `plan.md` and `decisions.md`. D1 is an open default, and I raise nothing new on it.
- The diff outside the tests.
- The relevant parts of `docs/REFERENCE.md`, `README.md` and `plugins/factory/README.md`, found by grep over those, `AGENTS.md` and `docs/CONTRIBUTING.md`. `AGENTS.md` was also in my context in full. I did not read the other three docs the prompt names end to end.
- `seed_draft()` in `scripts/factory_records.py`.

I found nothing in `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` that this diff makes false. I did not run the gate or any tests.
