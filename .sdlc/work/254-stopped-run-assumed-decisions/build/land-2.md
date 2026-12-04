`scripts/sdlc.py` had no conflict markers when I opened it, so I made no edits. Git still listed it as unmerged, and the working file was already merged. It parses, and 254's changes are all there, applied on top of the earlier side's version. I read that from the diff against that version, not from the earlier changes' own diffs.

- **254 (this change):** all of its `sdlc.py` additions are present:
  - `_ledger_refusal` and `_tick_confirmed`
  - the `--confirmed` option on `ship`
  - the `assumed.md` branch and the `decisions` part in `preflight`
  - `_assumed_clause` and the `assumed` and `changed` arguments to the question
  - the `assumed` and `changed` arguments to the ship preview, and `--changed`
- **Earlier side (257 to 260):** the diff against that version removes only 20 lines, all from 254's own edits: docstring rewordings and call signatures that 254 extended. Nothing that side added is deleted. The only parts of 257 to 260 I looked at in the file were these lines, so I did not separately check that their `sdlc.py` additions survive. I did not run a full-suite check.

I noticed nothing else to leave alone.

## Evidence

$ grep -n '<<<<<<<\|>>>>>>>' scripts/sdlc.py
$ python3 -c "import ast;ast.parse(open('scripts/sdlc.py').read())"
$ uv run --group dev pytest -q -n auto tests/test_preflight.py tests/test_ship_ledger.py tests/test_archive.py tests/test_modules.py tests/test_skills.py
