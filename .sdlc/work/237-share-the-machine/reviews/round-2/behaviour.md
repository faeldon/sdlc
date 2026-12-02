VERDICT: PASS

The round-1 failure is fixed. `checks.md` now matches every literal with `grep -F`, so BSD grep no longer reads `$` and `{` as a regex. The `README.md` literals are checked too.

## Notes
- **Last round's kept change:** the rework changed no paths, but `checks.md` already has the fix, so nothing is raised again.
- **The one check, "The docs name the share and the memory wait (R14)":** I expect it to pass. I did not run it. I looked for each literal in a separate grep (see Evidence) and found all of them:
  - REFERENCE.md has the heading `### The machine's share: `SDLC_CPUS``, which the regex `.s share: .SDLC_CPUS.` matches. It also has `pytest -n "${SDLC_CPUS:-auto}"` (line 240), `the machine stayed short` (855) and `the slot wait and any memory wait before it` (1464).
  - `plugins/factory/README.md` has `SDLC_CPUS` (207), `"${SDLC_CPUS:-auto}"` (209), ``parks on `memory` `` (212) and `cores / gate_jobs in SDLC_CPUS` (500).
  - `docs/CONTRIBUTING.md` mentions `SDLC_CPUS` twice.
- **Gate:** `build/round-2.gate.md` shows the gate green, ending in "Validation passed".
- **End-to-end path:** the spec's path is the docs and the `SDLC_CPUS` share. I did not run the full suite and read the gate record instead.

## Evidence
$ cat .sdlc/work/237-share-the-machine/checks.md; echo "exit: $?"
(the check text: nine `grep -q`/`grep -qF` lines joined by `&&`, as read above)
exit: 0

$ tail -8 .sdlc/work/237-share-the-machine/build/round-2.gate.md; echo "exit: $?"
(plugin validator output ending `✔ Validation passed`)
exit: 0

$ git status --short | head; git log --oneline -3
(M AGENTS.md, check.sh, docs/CONTRIBUTING.md, docs/REFERENCE.md, plugins/factory/README.md, factory.py, pyproject.toml, scripts/sdlc.py, tests/conftest.py, tests/factory_helpers.py; HEAD d188b58 Close 235-tests-robustness-nits)
exit: 0

$ grep -nE "machine.s share|the machine stayed short|slot wait and any memory wait" docs/REFERENCE.md; grep -nE 'SDLC_CPUS|parks on|cores / gate_jobs' plugins/factory/README.md | head -20; grep -c SDLC_CPUS docs/CONTRIBUTING.md; echo "exit: $?"
(REFERENCE.md lines 226, 853, 855, 1464; README lines 207, 209, 212, 500; CONTRIBUTING count 2)
exit: 0

$ grep -nF 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md; grep -nF '"${SDLC_CPUS:-auto}"' plugins/factory/README.md; grep -nF 'parks on `memory`' plugins/factory/README.md; echo "exit: $?"
(REFERENCE.md 240; README 209 and 212)
exit: 0
