
Resolved:
- **Does `bisect_check` go remote, and by which key?** Yes, as the person decided, by a key of its own, `bisect_remote`. Reusing `land_remote` would run the whole suite at every prefix and fall back to `check`. The red record never leaves this machine: the helper reads the ids here and sends them in the throwaway commit's message, so `gate.yml` still needs no update.
- **What does the record say of a remote run, and what does `gate=` carry?** A `Remote: <key>` line on any attempt a remote decided, with `Scope:` unchanged. `gate=` stays `full`, and the retrospective keeps a `land_remote` seconds figure apart. This replaces the previous draft's `Scope: land_remote`, so the train's, landing's and retrospective's readers of `Scope:` need no change. The same line now marks round attempts decided by `round_remote`, so one rule covers all three.
- **Core's key or the factory's?** The core's, both keys, beside their siblings in `CONFIG_KEYS["commands"]` (scripts/sdlc.py).

Left for you:
- **Intent versus notes.** The intent's Outcome says a remote red is "bisected as today". I read "as today" as the bisect's rules (prefix by prefix, the narrowing, the ejection), which all stay, and took where it runs from your later word in the notes, since the intent left that open. If "as today" meant here, the intent wins and the bisect stays local; otherwise the intent's line could be updated to match.
- **How many shards, and does the 15-minute limit grow?** Still 4 shards and 15 minutes, because nothing in the repo records how long a remote run takes. The first manual run decides. A remote bisect also pays four runners' setup for what may be a few tests.
- **Lint on a remote bisect.** The runners also run `ruff check` and `ruff format --check` on the prefix, which `--failed` with ids skips here. Stopping that means editing `gate.yml`.
- **Overlap with 571.** It is open, at build, and edits `factory.py`'s `check` path and `tests/test_factory_gate.py`. Should this change say `depends_on: [571]`? Under R7's rule, 571's `take_check()` would also write `Remote: round_remote` on an attempt taken from a remote run.
- **GitHub's job limits.** Four jobs per remote gate, and a landing's or bisect's run can queue behind several builders' round gates. If no job starts within 5 minutes, it falls back to running here.
- **Narrowing after a red with several red shards.** The prefix runs the whole check, now remotely. Fixing that would mean the helper printing a total count that `failed_gate.py` reads. Should I file it as a nit?
- **`gate.yml`'s header comment** still describes only the round's gate. Reword it and update the mirror, or leave it?

From the design notes:
- **Taken:** the shape chosen; the accepted macOS gap stated in the docs; the bisect going remote, falling back to the local `bisect_check` on 75 (R3 to R5); every shape turned down, under Alternatives rejected.
- **Not taken:** the earlier part's open points (which tests are platform-bound, and a part for the Windows job's `portable` marker). Your later choice of the whole gate on Linux dropped the split they belonged to, and `check.yml`'s Windows job is unchanged.
- **The seed's own text** (`entry.md`) still describes the dropped split.
- The notes name no image or file I couldn't read.

No nits were offered with this change, and none were taken in.
