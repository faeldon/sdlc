VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:2279-2284: the new credential sentence sits mid-list. It splits "the main checkout and the change's checkout … written `<path-to-clone>`" across a clause break. A semicolon or a separate sentence would read better. {docs S low}

What is done well:
- The factory README's new paragraph after the `[evidence]` block matches the reworked code. Each of these points checks out against the diff:
  - Cleaning happens before the cut in `cmd_accept` and `cmd_gate`.
  - The kept lines are cleaned again.
  - `_pr_red_attempt` cleans the red check names through `cleaned_block`.
  - A test id's `::` is not read as a secret's name.
  - A text that only names a key's end line is left whole.
- The README's `bisect_check` warning about a test id holding `<redacted>` is a useful new fact. It is said in one place only.
- The `[evidence]` comment in the sample `factory.toml` and the `run_records.py` row in CONTRIBUTING.md both describe the wider scope correctly.

I read `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and `plugins/factory/README.md` for the changed hunks. I also read the `AGENTS.md` and `README.md` hits, and the diffs of `scripts/sdlc.py`, `scripts/run_records.py` and `landing.py`.

I ran no commands beyond reading and grep. I did not run the tests, so I am trusting the code changes to match the docs by reading them alone.
