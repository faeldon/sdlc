VERDICT: PASS

The factory README is the one doc this diff makes false, and the diff already updates it. Lines 296–301 now say that a citation counts as run when it is a part of a call that ran. They also state the builder and resolver exit limit and name `command_parts()`. They stay consistent with the code (`_part_exit()`, `_part_run()`) and with the intent's constraints.

I grepped `README.md`, `docs/*.md` and `AGENTS.md` for claims about an exact-match rule, "never ran it", `_command_key` and `evidence_problems`. The only hit that could be affected is the `AGENTS.md:357` sentence, and it stays true: `evidence_problems()` still judges the evidence alone, against the session's record.

## Notes
- NIT: plugins/factory/README.md:301: the new sentence leaves a short orphan line before "A reply with no record…", and it was not reflowed to match the neighbouring lines. {docs S low}
- Done well: the README states the safety limit, that `pytest … | tail` never passes a failed pytest, in the same place as the rule. It uses the same wording as the docstrings, and nothing is duplicated into the context docs.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` (by grep), the factory README's evidence section, the diff, and `intent.md`. I ran no commands beyond `git` reads and grep.
