VERDICT: PASS

The change kept from last round was made. `docs/REFERENCE.md:1682-1686` now carries the requested sentence: the split is by the version at close, a change that spanned an upgrade counts under the later one, a line naming more than one version is `mixed`, and none is `unrecorded`. The "only partly ran on" promise is gone. This agrees with `_plugin_version()` in `scripts/retro.py`, with *Metrics* (`docs/REFERENCE.md:2068`) and with `scripts/closing.py:541`.

The reworked end of the paragraph is also true. The report shows the table headed by version at close after the tier table, or one line when no change with dollars recorded a version.

## Notes

- NIT: docs/REFERENCE.md:1693: the edited paragraph's last lines are unevenly wrapped, with one far longer than the lines around it; rewrap it (and line 1684) {docs S low}

The nit is still true. The long line is now line 1691, at 121 characters against about 95 for its neighbours.

**Done well:** the new text says plainly what "version at close" does and doesn't tell a reader, so nobody is likely to tie a cost rise to a version the change only closed on. It also points to *Metrics* for the trailer instead of restating it.

**Outside the named docs:** `docs/FEATURES.md:189` says `Sdlc-Runtime` records the "plugin version the change ran on". This change didn't edit that line or make it false, and FEATURES.md isn't one of the docs I was given, so I haven't filed it.

**Read:**
- The diff of `docs/REFERENCE.md`, `scripts/retro.py` and `tests/test_retro.py`.
- `intent.md` and `decisions.md`. The change folder has no `spec.md` or `plan.md`, as expected for Tier 1.
- The head of `build/round-2.gate.md`, which records PASS from `./round-check.sh` with round scope.
- `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, searched by grep for the affected keys and terms. I read `docs/REFERENCE.md` around the changed paragraph.

**Commands run:** `git status`, `git diff`, `sed` and `awk` for line lengths, and `grep`. I ran no tests or gate.
