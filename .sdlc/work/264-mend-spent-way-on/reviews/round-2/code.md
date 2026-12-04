VERDICT: PASS

Both changes kept from round 1 were made in `docs/REFERENCE.md`. I only read the diff and the file. I ran no tests or commands.

- **Needs-you stop texts (around line 715):** The line now lists `stopped: rerun to ask an agent afresh` and `stopped: ship it by hand` after the `again` text.
  - `again` is described as a mend whose reply still has to be read.
  - `afresh` is described as the rerun whose yes starts one fresh paid session of the role.
  - A note says that once a role's reask is used too, the only step is `/sdlc:ship NNN`. I placed it at the ~line 698 passage on the `→` line.
- **`mending` description (around line 698):** It now reads "A `mend` or `reask` stop its supervisor is answering (`agent --task mend` or `--task reask` has recorded it in `runs/step.md` as a mend)". The `→ the factory is mending the <role>` line is marked as applying to either, and the timeout text also covers a reask.

## Notes
- NIT: docs/REFERENCE.md:703: the added `wait for it` line runs past the file's wrapped width (about 100 columns), and so does line 722. Rewrap both. {style S low}
- Done well: the rework kept the earlier wording of each text and added only the new distinctions.
