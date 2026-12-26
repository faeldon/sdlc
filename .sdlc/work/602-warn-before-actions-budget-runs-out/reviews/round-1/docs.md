VERDICT: PASS

I found nothing in the docs that the diff makes false, and nothing a reader needs that is missing.

## Notes
- NIT: plugins/factory/README.md:~480: the new `SDLC-REMOTE-WARN` sentence runs into "A bisect's red next to a green ejects" on one overlong line, so the paragraph reflows badly. {docs S low}
- NIT: docs/REFERENCE.md:~860: the new `SDLC-REMOTE-WARN` paragraph sits mid-paragraph, between the remote-rule text and `commands.build`, with no break. A blank line would make it easier to find. {docs S low}

Done well:
- The three docs say the same thing in the right places. CONTRIBUTING covers this repo's remote gate, REFERENCE gives the host-facing contract of the signal line, and the factory README covers the mechanism and the file it writes.
- I checked the specific claims against the code, and they match:
  - `WARN_DAYS = 3`.
  - The `SDLC-REMOTE-WARN:` line format.
  - The `admin:org` requirement.
  - `budget [--fresh]`.
  - The `WARNING_CUT` of 300.
  - `check` printing the warning on stderr.
  - `remote_warning` in the gate's JSON.
  - `status` showing the warning under `■ Machine`.
- The factory README's list of what `sdlc` reads and writes of the factory's now includes `REMOTE_WARNING`.

I read AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, the factory README diff, `intent.md`, and the diffs of `sdlc.py`, `run_records.py`, `factory.py` and `remote_gate.py`. I ran no commands beyond reading and grep.

I did not check whether the CONTRIBUTING text matches `remote_gate.py`'s cache and billed-minutes file names (`remote-gate-billing.json`, `remote-gate-billed.jsonl`). I took them from the docs alone.
