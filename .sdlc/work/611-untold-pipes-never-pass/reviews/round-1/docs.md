VERDICT: PASS

No doc says something false after this diff. The only doc line the diff touches is the factory README's `command-run` paragraph (`plugins/factory/README.md`, about line 585), and the diff already updates it.

## Notes
- NIT: plugins/factory/README.md:~587: the `command-run` paragraph now says one stage line per captured run, with a key-only line when the capture never ran. It doesn't say that an untold piped run no longer outranks a told one, or that a non-final cited pipe is judged on its own stage. The README's *Shown, not said* section may already cover this, and I didn't check it. {docs S low}
- Done well: the README edit says how the stage file works (one line for each run, scratch file removed with it) without restating the code.
- Read: `intent.md`, the full diff stat, the README diff, and the four prompt docs (AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md). I grepped for pipe, stage-exit and "outrank" wording across the docs. I also checked `docs/FEATURES.md`, whose `command-run` line only says "stage exits recorded" and still holds.
- Not read: `spec.md`, `plan.md` and the code diffs in `evidence.py` and `factory.py`. The verdict rests on the intent and the grep.
