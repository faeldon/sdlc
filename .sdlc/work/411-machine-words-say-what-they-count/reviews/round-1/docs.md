VERDICT: PASS

I couldn't run `git diff` or `grep`. Every Bash call exited 75, because the machine's slots stayed short for about 300 seconds each time. I reviewed with `Read` alone, so I never saw the `docs/REFERENCE.md` hunks or the diffs of `scripts/sdlc.py` and `scripts/board.html`.

## Notes
- NIT: docs/REFERENCE.md:327-328: this passage says the step "falls back to its fixed weight" with no reading, but not that a mid-wait fallback is announced once. The README (line 372) says it. {docs S low}
- The README's *One machine budget* paragraph (lines 366-375) matches the intent.
  - "under the default `gate_jobs` a gate on its fixed weight never starts ahead of it" is now qualified.
  - A mid-wait fallback "says so once, with its new slot count, where it said it was waiting".
  - Both claims agree with the plan in `intent.md`.
- I found no remaining stale claim in the REFERENCE section "The machine's share: `SDLC_CPUS`" (lines 297-366). Its "a gate on its fixed weight still holds one of the first `gate_jobs` slots" is true under any `gate_jobs`.
- I read `AGENTS.md` and `intent.md`, `plugins/factory/README.md` lines 355-394, and `docs/REFERENCE.md` lines 1-400. I did not read `docs/CONTRIBUTING.md` or the top-level `README.md`.
- Three things would settle what I couldn't check:
  - A `grep -n "by measured fit\|by fixed weight\|slots by"` over the docs, to confirm no doc quotes the old Machine-line words.
  - The `docs/REFERENCE.md` diff, to confirm its three changed lines.
  - Whether the `docs/REFERENCE.md` diff touches the Machine-line example. I saw no such example in lines 1-400, so any mention of it sits past line 400.
