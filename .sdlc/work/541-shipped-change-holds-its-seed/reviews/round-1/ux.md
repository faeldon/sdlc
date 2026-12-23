VERDICT: PASS

- PREEXISTING: scripts/sdlc.py:15373: `status`'s `■ Bugs` figures still read `a["open"]` alone, so a bug whose fix has shipped but not closed is still counted as open and pointed at `/sdlc:bug`, while Next up now counts it as being built.

## Notes

**Read**
- Both board screenshots (1280×800 and 390×844), `intent.md`, `plan.md`, `decisions.md`, the builder's round-1 report and the gate record. The gate passed on `./check.sh --round`, and the part of the record I read shows no test count.
- `next_up()`, the status printer, `analyze()`'s `holding`, `change_dirs()`, the board's `register()`, the factory's `not_open()`, the intent skill's standing step, and the changed passages in `docs/REFERENCE.md` and `guide/process.md`.

**States the screenshots don't show**
- Neither shot opens the Seeds drawer or shows a seed held by a shipped change. I judged that from the code: the board passes `holding` into the same `next_up()` call as `status`, so its count, groups and next item leave the seed out.
- At both widths the Seeds button and its count are visible and nothing about the layout is new. A register that can't be read still returns a `problem` message.
- `status --all` lists the held seed as `id title — NNN-slug`, so the person can match it to the change waiting to close.
- A change stopped mid-rebase is still found by `change_dirs()`, so its seed stays held.

**Smaller findings**
1. `plugins/factory/scripts/factory.py:11916` says `already taken by open change NNN-slug` even when that change has shipped. The person isn't told it only needs closing, or landing again if a train put it back. The refusal is correct and `status` shows the next step, and the intent's Approach chose no new wording.
2. `skills/intent/SKILL.md:62` describes `building` as "an open change already takes it", which has the same gap in the reason the person is given.

The seed that comes after a shipped change's seed is already recorded as D1 and D2, so I haven't raised it again.

**Done well:** `status`, `status --json` and the board all take the same list into one ranking, so they can't offer the person different answers about whether a seed is free.
