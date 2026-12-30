VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:2102: the list of `train` flags names `--eject`, `--stop`, `--patch` and `--aside` but not the new `--way direct`. It is described at line 281, so this is only a pointer. {docs S low}
- Done well: the diff updates every place that states the changed rules. AGENTS.md has the landing paragraph, the push invariant and the autopilot refusal. REFERENCE.md has a new "A direct train" paragraph and the `pr-check` `direct` part. The factory README, `land/SKILL.md`, `pr.md`, `resume.md` and PROCESS.md are updated too. The claims I checked match the diff: `direct_reading()` is shared with close, `pr-check` reports `direct` and is null with the key unset or a base that lands here, and `train --way` takes `direct` only. The AGENTS.md text on a train landing directly and on autopilot being refused (`train.way_refusal()`) is consistent with REFERENCE.md.
- I found nothing stale and no PREEXISTING issue.
- I read the diffs of AGENTS.md, REFERENCE.md, PROCESS.md, the factory README and the land skill files, plus the `closing.py` and `factory.py` hunks, and `intent.md`. I did not read `landing.py` or `train.py` line by line. I took the doc claims about `_direct_close()`, `way_refusal()` and `left_direct` from the docs and the intent. If any of those names doesn't exist in the code, the docs are wrong there.
