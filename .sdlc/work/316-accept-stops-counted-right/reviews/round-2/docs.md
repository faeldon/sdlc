VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1672: the edited line runs well past the wrap width of the lines around it; rewrap it, along with the edit above {docs S low}

The long line is now at `docs/REFERENCE.md:1674`, at 162 characters against about 100 for the lines around it. It starts "resolved conflicts (`landing`)".

**Done well:** the kept change is in. The `accept_stops` text now says that a loop's attempt recorded before its `By:` line existed can't be told from a person's, and is counted. That matches `landing_accepts()`, which leaves out only attempts marked `By: precheck`, `By: train` or `By: autopilot`.

**Read:** the `docs/REFERENCE.md` diff and lines 1660–1682, with a line-length check; the diff of `factory.py`, `landing.py` and `factory_records.py`; and `git status`. The change folder has no `decisions.md`.
