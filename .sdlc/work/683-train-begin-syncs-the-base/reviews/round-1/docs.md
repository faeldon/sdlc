VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:3403: the survey `--paths` sentence runs past the file's wrapping width. Rewrap it. {docs S low}
- NIT: plugins/factory/README.md:2080: the `pull-base` clause makes that line far longer than its neighbours. Rewrap it. {docs S low}
- NIT: plugins/factory/skills/land/SKILL.md:244: the `pull` sentence is one long line. Rewrap it. {docs S low}

Done well:
- The new `pull-base` command is documented in each place a reader would look for it. AGENTS.md adds it to the existing pull exception instead of starting a new item. REFERENCE.md covers its exit codes and JSON (`{pull, line}`), and covers `train --begin` running it before pr-check, with the pull never counted as a move. The factory README, `land/SKILL.md` and `land/pr.md` match `landing.py` and `sdlc.py`. That includes land-check letting a base that is only behind through, and a refusal carrying the pull's line.
- The survey change is documented too: REFERENCE.md and the skill's `argument-hint` both show the bare `<path>` argument.

Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I also read the diff to `plugins/factory/README.md`, the land skill files, `landing.py`, `sdlc.py` and `intent.md`.

I found nothing stale in README.md or CONTRIBUTING.md. The only mention of `pull_base` or `pull-base` I looked for in them was a grep, which found none. I ran no commands beyond the greps and the diffs.
