VERDICT: PASS

No CHANGE lines. The diff changes how the evidence check judges a citation, and none of the four named docs says anything the diff makes false.

## Notes
- NIT: plugins/factory/README.md:580: the parenthetical list of rules the check applies names a run the harness refused. It leaves out the two new rules: a call a hook refused (judged as a run, passed by a `! ` citation) and doubled backslashes read once. Both are in `evidence.py`'s docstring, which the list points to, so the list is illustrative. Add them only if you want the list to be complete. {docs S low}
- NIT: docs/REFERENCE.md:1764: the `by_cause` examples don't name the new `hook-refused` cause. The list ends with "and the rest", so this is not false. {docs S low}
- Done well: the change's rules go in `evidence.py`'s docstring, and the builder, resolver and behaviour-reviewer prompts tell the agent what to do. The new mend cause is added to `factory.py` and to its pinned copy in `factory_records.py`.
- Read: AGENTS.md, plugins/factory/README.md at 570–592, REFERENCE.md at 1758–1772, and the full diff, by `git diff` and `git status`. I did not read `intent.md`, `spec.md` or `plan.md` for this round, and I ran no checks or commands beyond the reads. The first command I tried was refused because the machine's slots stayed short. I did not read the rest of README.md or CONTRIBUTING.md, only grepped them for evidence-related lines.
