VERDICT: PASS

## Notes
- The diff makes no doc false. It only changes how release paths are passed to git and how `_git()` reads git's output, plus the `_handoff()` JSON printing.
- No doc names the release's pathspec handling, `--literal-pathspecs` or `_json_text`. `AGENTS.md` and `docs/REFERENCE.md` say nothing about UTF-8 that the diff changes.
- `AGENTS.md:438` (every text-mode `subprocess.run` names `encoding="utf-8"`) still holds, because `_git()` keeps its `encoding="utf-8"`.
- Nothing the diff adds needs a new doc line. Each function's docstring covers its own rule, and `_git()`'s docstring was updated.
- NIT: scripts/sdlc.py:1240: the docstring's "(617)" tag follows the repo's habit of citing the change number. {docs S low}
- Done well: the `_git()` docstring now says why stderr is discarded.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` (the last two only by grep for pathspec and UTF-8 terms). I also read `intent.md` and the scripts diff. I ran no commands beyond `git` reads and `grep`.
