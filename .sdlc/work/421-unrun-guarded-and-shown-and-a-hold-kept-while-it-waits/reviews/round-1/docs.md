VERDICT: CHANGES

- CHANGE: [context] AGENTS.md:133-134: it says the factory's `start --for build` "on an approving hold that doesn't start" adds `RELEASED:` to `runs/held.md`. After this diff, `cmd_start()` leaves the hold unspent when its only reason is that it still waits on its changes (`only_waiting()`), and such a hold doesn't start either. Edit it to "on an approving hold that doesn't start for a reason other than still waiting on its changes (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`, …" and keep the rest of the sentence.

## Notes

- NIT: plugins/factory/README.md:70: the inserted sentence leaves this line running well past the paragraph's wrap width, so rewrap it {docs S low}

Done well: the factory README is updated in every place a reader would look: the hold paragraph, the `runs/held.md` row, the `runs/unrun` row (including the deleted-after-vouched case) and the `runs/edited.md` row. AGENTS.md's `verdicts` paragraph already names `runs/unrun` among the watched files.

I read `intent.md`, `plan.md` (Tier 1, so no spec), `decisions.md` and the non-test diff. I checked AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md by grep for holds, `RELEASED`, `runs/unrun` and verdict display, and read the relevant passages: AGENTS.md:112-139, REFERENCE.md:990-1069, and the factory README's hold and per-command-slot sections. REFERENCE.md's board and hold text still holds.

Two later confirmation greps exited 75 (machine slots short, on the first try and on the retry) and never ran. I used the saved output of the earlier grep and direct reads instead, and nothing in this verdict rests on the commands that didn't run.
