VERDICT: PASS

The one doc this change touches is `docs/REFERENCE.md`, at about line 3698 in the stops and `command=` paragraph. It is now true to the diff. The new sentence says a reply typed after a command counts as it would with no command before it. It also says the command's output (`<local-command-stdout>` and `<local-command-stderr>`) is never the person. That matches `summarize()` and `read_events()`. The behaviour is described in the `metrics.py` module docstring, whose event shape now lists `started?`.

I found no other statement in `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` that this diff makes false. A grep for slash-command and `local-command` wording turned up only the REFERENCE.md lines. I ran no commands beyond reading the diff and grepping.

## Notes
- NIT: docs/REFERENCE.md:3700: the paragraph doesn't say that the waits before and after a command add up to the wait with no command. The intent lists this as an outcome. It is only worth a clause if readers of the totals ask. {docs S low}
- Done well: the doc edit is a short addition in the one place that already defines `command=` and stops. It restates nothing from the module docstring, and it names the two output tags exactly.
- Docs read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` (by grep only) and `docs/REFERENCE.md`. I also read `intent.md`.
