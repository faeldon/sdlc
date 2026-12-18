VERDICT: PASS

No doc is false after this diff, and the new behaviour is documented where a reader would look for it.

## Notes
- NIT: docs/REFERENCE.md:1175-1181: the new `cpu` sentences sit in a very long line, and one run-on paragraph now carries the board strip, the admission caveat and the card example. A short split would read better. {docs S low}
- NIT: docs/REFERENCE.md:1177: it says the `status` line ends `· cpu <load>/<cores>`. That is true for the `■ Machine: …` line. When only the `rules` note is shown, with `used` at 0, the code prints `■ Machine · cpu …`, which no doc mentions. It's a rare path. {docs S low}

Done well:
- REFERENCE.md, factory README.md and MACHINE.md all state the same rule. The CPU reading is only present after a step admitted by measured fit, and nothing is shown without it.
- The examples (`cpu 11.7/10`, `, stalled`) match what the `sdlc.py` and `board.html` diffs print.
- AGENTS.md's mention of the machine reading is still true as written.
- Nothing was added to AGENTS.md. That fits the "high bar" rule, since the detail is already in the docs the pointers lead to.

I read AGENTS.md (via grep), docs/REFERENCE.md, plugins/factory/MACHINE.md and plugins/factory/README.md, plus the `sdlc.py` and `board.html` diffs and `intent.md`. I ran no commands beyond `git` reads and `grep`.

I didn't read README.md or docs/CONTRIBUTING.md in full. A grep of README.md and docs/ found no other mention of the machine-reading file.
