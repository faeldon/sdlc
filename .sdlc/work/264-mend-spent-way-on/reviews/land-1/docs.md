VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:~700: the line "wait for it`, and stays off Needs you until the agent replies or runs past its 3-hour timeout. A factory run parked on a host resource" runs well past the wrap width after the edit. Reflow it. {docs S low}
- NIT: docs/REFERENCE.md:~722: the sentence listing `status` ways on is now very long. Splitting it into a list would be easier to read. {docs S low}
- Done well: the diff updates AGENTS.md's factory paragraph (the `reask` and `hand` ways, `reasked()`, "never reasks an agent" for autopilot), the factory README's stop-way table and `runs/stopped.md` line, and REFERENCE.md's board and status wording. They all describe the same `rerun` → `reask` → `hand` progression.
- Read: AGENTS.md, docs/REFERENCE.md and plugins/factory/README.md diffs. I grepped README.md and docs/CONTRIBUTING.md for `reask`/`mend` and found nothing stale. No stale lines were named.
- Not checked: I did not run the code to confirm each quoted status string against `factory.py`. I took them from the diff.
