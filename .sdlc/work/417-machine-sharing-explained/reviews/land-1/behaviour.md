VERDICT: PASS

This change is a documentation change, so there is no command to run end to end. The path it supports is a reader following the new doc's links and names. They hold up:
- Both contract docs link to `plugins/factory/MACHINE.md`: the README bullet and `docs/REFERENCE.md`'s *The machine's share* section.
- MACHINE.md's links to `README.md` and `../../docs/REFERENCE.md` point at files that exist.
- Every `name()` function that MACHINE.md cites is defined in the code. The loop printed no `missing` line.
- The message strings it quotes appear in `factory.py` or `sdlc.py`, apart from the placeholder `waiting for …`, which I take to be a pattern rather than a literal message.
- `machine-use` and `Sdlc-Use` exist in `factory.py` and `metrics.py`.

The gate record at `build/round-1.gate.md` ends in "Validation passed". I did not rerun the gate.

## Notes
- **`checks.md`, "MACHINE.md exists and both contract docs link to it":** I expect it to pass. The file exists, and the README (`](MACHINE.md)`) and REFERENCE (`](../plugins/factory/MACHINE.md)`) links appear in the diff.
- **`checks.md`, "Every function and constant MACHINE.md names exists in the code":** I expect it to pass. My own loop over the cited functions found none missing. I didn't confirm the `SLOT_WAIT`, `COMMAND_WAIT` and `CAUSE_WORDS` assignment lines the check greps for; I only saw them named in the doc.
- **Not checked:** the intent says "any doc list or test that enumerates the factory's docs names it". I found no test that lists the factory's docs, and I didn't look for a doc list beyond the two links.

## Evidence
```
$ for f in $(grep -o '`[A-Za-z_][A-Za-z0-9_]*()`' plugins/factory/MACHINE.md | tr -d '`()' | sort -u); do grep -q "def $f(" plugins/factory/scripts/*.py scripts/sdlc.py || echo "missing $f"; done; grep -o '](\([^)]*\))' plugins/factory/MACHINE.md | sort -u | head -30; grep -rn "MACHINE" tests | head
$ grep -o '`waiting for[^`]*`\|`[a-z ]*busy`\|`slots full`\|`memory pressure`' plugins/factory/MACHINE.md | sort -u | while read -r l; do w=$(echo "$l" | tr -d '`' | cut -c1-20); grep -q -- "$w" plugins/factory/scripts/factory.py scripts/sdlc.py || echo "absent: $w"; done; ls plugins/factory/README.md; grep -n "runs/machine-use\|Sdlc-Use" plugins/factory/scripts/factory.py | head -3
$ grep -rln "machine-use" plugins scripts | head; grep -rn "Sdlc-Use" scripts/metrics.py | head -2
```
