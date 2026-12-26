VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:~488: the new `SDLC-REMOTE-WARN` sentence runs the line past the wrapped width, right before "A bisect's red…". Re-wrap it. {docs S low}
- NIT: docs/REFERENCE.md:~861: the new `SDLC-REMOTE-WARN` paragraph starts directly after the "…each step's switch." line with no break. It's readable as is, but it is a new topic. {docs S low}

Done well:
- CONTRIBUTING.md, *The round gate off this machine*, gives the mechanics: the cache and log files, the 3-day window, the `admin:org` token requirement, and the `budget --fresh` command to clear the warning after a raise. Its constants match `tests/remote_gate.py` (`WARN_DAYS = 3`, `BILLING_FILE`, `BILLED_FILE`, the `budget [--fresh]` argument handling).
- REFERENCE.md gives the host-facing contract: the signal line, its 300-character cut, that it never changes a verdict, and where `status` shows it. The factory README names `REMOTE_WARNING`, the `remote_warning` JSON field, and the `status` reader in its list of what `sdlc` reads of the factory's files. Each rule is said once and the other docs point to it.
- I found nothing stale. The `_spike_names` change touches no doc line.

I read AGENTS.md (the sections the diff touches), the CONTRIBUTING, REFERENCE and factory README hunks, and the `sdlc.py`, `factory.py`, `run_records.py` and `remote_gate.py` diffs. I didn't read README.md closely, because the diff doesn't touch anything it covers. I ran no commands.
