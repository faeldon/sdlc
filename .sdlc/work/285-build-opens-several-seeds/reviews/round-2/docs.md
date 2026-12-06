VERDICT: PASS

Both context changes from last round were made. The behaviour finding was fixed in the code too: `main()` now skips a list `id`, and a test runs `seed` through the CLI.

## Notes
- NIT: README.md:98: it covers `/sdlc:intent` batches only, with no pointer to build's multi-seed form. The factory README covers it. {docs S low}
- Done well: the factory README's `open-seed` exception is worded the same as AGENTS.md's. The `taken_by` sentence sits beside the `building` key it extends.
- Read: AGENTS.md, README.md, `docs/REFERENCE.md` lines 653–659, `plugins/factory/README.md` lines 832–838, and the `main()` guard in `factory.py`. I ran grep and `git diff --stat` only. I did not run the new CLI test.
