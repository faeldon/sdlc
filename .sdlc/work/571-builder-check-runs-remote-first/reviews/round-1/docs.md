VERDICT: CHANGES
- CHANGE: [context] docs/CONTRIBUTING.md:92: It lists `factory.py check` among the gates that get "a gate's share of the machine's pool" for `SDLC_CPUS`. The diff makes `check` try `round_remote` first, holding an agent's share, so that is no longer always true. Edit it to say `factory.py check` gets a gate's share only when it runs `check` here, after `round_remote` exits 75.
- CHANGE: [context] docs/CONTRIBUTING.md:140-141: The sentence now runs to a very long line, and the `./check.sh --round --remote` aside is awkward (the line also reads "exits 75, which it runs first since 571)"). Rewrite it so that plain `./check.sh` leaves nothing out, with `factory.py check` listed beside CI, the landing's gate, ship and the hand gate. Add a short clause that it first tries the remote round gate. Reflow the lines to the repo's wrap width.
- CHANGE: [context] docs/REFERENCE.md:762: The edited line is overlong, so reflow it. This is a formatting fix, not a content one.

## Notes
- NIT: plugins/factory/README.md:384 {docs S low}: "voided too by a new `round_remote`" is terse. Say what voids the pass, for example the command changing on the base branch.
- Done well: the diff updates each doc that said `factory.py check` always runs `check`. These are README 381, REFERENCE 631-635 and 755-762, and builder.md. It also records the `remote-gate` slot weight.
- Read: the diff, `intent.md`, and the docs the prompt names. I also read the surrounding passages in REFERENCE.md (the `remote-gate` rows and the 2657 retro figures) and in the factory README. I found nothing else stale.
- Not checked: the REFERENCE.md ledger and retro figures (2657) say a remote run is a `Scope: round` attempt, and I read that as consistent. I did not read the code path in `factory.py`.
