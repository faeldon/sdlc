VERDICT: PASS

The docs still tell the truth after this diff. The factory README's states table now has a `handback` row, and `done` is now `test` only. The step list near line 756 names `handback`. Both match `loop_state()`.

## Notes
- NIT: plugins/factory/README.md:756: the added `handback` makes the line much longer than its neighbours, so rewrap it {docs S low}
- Done well: the table row says who runs the step (`factory.py stage <NNN> test`, by the supervisor or autopilot). It also says when the loop stops naming it.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, the factory README, the build SKILL.md, intent.md and the diff. I ran only greps. I found no other docs naming the step list or `done`.
