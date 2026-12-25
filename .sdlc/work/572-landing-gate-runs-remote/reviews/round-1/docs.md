VERDICT: PASS

No CHANGE lines. The docs match the diff.

## Notes
- NIT: docs/REFERENCE.md:753-760: this is the older `round_remote` paragraph. It could point to the new `land_remote` and `bisect_remote` paragraph at line 783, so a reader of one finds the other. {docs S low}
- Done well: every place that said landings run `check` in full here now says the remote runs first, and 75 falls back to `check` (REFERENCE.md, CONTRIBUTING.md, `check.sh`'s header, the factory README). The config example, the `Remote:` gate-record line, `gate=full` semantics, the retro `gated.seconds` split and the `remote-gate` machine-use row are each documented once and agree with one another.
- I read AGENTS.md, README.md, the `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` diffs, `check.sh`, and the `Remote:` and `land_remote` lines in `factory.py` and `sdlc.py`. AGENTS.md and README.md name none of the changed keys, so they needed no edit.
- I didn't run the commands the docs describe, because that needs the mirror. I also didn't check that the `Remote:` line sits between `Bisects:` and `Build:` in the record. The `factory.py` docstring at line 7256 says it ends before `Build:`.
