VERDICT: CHANGES
- CHANGE: [context] docs/REFERENCE.md:1509-1511: The new sentence reads "an idea or a bug left under another title or kind has its issue's title and summary rewritten too, but on an issue someone filed or a change has taken, whose words are theirs." The "but on" clause can be read as saying the rewrite happens on those issues. The code (`_Run.retitle()`) does the opposite. It leaves a filer's issue, a change's issue and an issue whose body lacks this seed's marker alone. Reword it as "…rewritten too, except on an issue someone filed or one a change has taken, whose words are theirs."

## Notes
- NIT: docs/CONTRIBUTING.md:634: `edit_holder(number, add, remove, body, title)` hides that all five are optional. The next line does say body and title are optional. {docs S low}
- Done well: the tracker interface line in CONTRIBUTING.md and the "no longer recorded as sent" sentence in REFERENCE.md match the code. The explanation of the sends record, and its new `SETS` rules, sits in the module docstring and isn't repeated in the docs.
- Read: the diff, `intent.md`, AGENTS.md, CONTRIBUTING.md and REFERENCE.md (the changed hunks only). I didn't read README.md in full, because the diff doesn't touch anything it describes. I ran no commands.
