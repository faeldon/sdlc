VERDICT: PASS

## Notes

**End-to-end path.** The intent names no single command, so I ran the two things a person would see, on the rebased commit.

- **A parked change with control characters.** In a scratch repo, a change at `stage: build` had ESC, BEL, a C1 CSI and DEL in its park's `RESOURCE:` and `HOLDER:`. `status` exited 0 and printed `parked on db[2J, held by 31mh;`, with none of those characters. `status --json` held none either, but I saw no park text in it, so it says nothing about the stripping.
- **The heat indicator.** It printed 16,656 characters, under the 20k limit. All eight files, every factory module among them, have 24 rows each (12 functions).

**The board.** I didn't start a server, and I didn't check it on the rebased code beyond the shared park reader's tests.

**Suite.** The landing round's gate record, `build/land-1.gate.md`, is a PASS on this build. The named tests for the change also pass.

**`checks.md`, read and not run:**
- **AGENTS.md names shots among the factory's host commands:** I expect exit 0. The diff adds "`shots`, which starts the base branch's `[ui] serve`", and the check collapses whitespace, so line wrapping doesn't matter.
- **Core's park copies and comment name parking.py:** I expect exit 0. Both `factory_records.py` docstrings and the `sdlc.py` comment hold the expected phrases, each on one line, and the old `factory.py`'s `read_park()` wording is gone from the diff's side of `factory_records.py`.

**Already settled or filed.** D1 (12 functions per file instead of 15) is decided. The other places that still describe where the factory runs host commands are already filed in `notes.md`.

**My first two scratch runs.** The first failed because my script looked for the change folder in the wrong place. The second showed no park because the change wasn't at `stage: build`. Both were faults in my script, not in the change.

## Evidence

$ python3 <tmp>/tmp.DwrEgLlbKq/e2e.py "$PWD"
$ uv run --quiet --script .sdlc/function-heat.py > <tmp>/tmp.DwrEgLlbKq/heat.out
$ python3 -c "
import collections, json, sys
text = open(sys.argv[1], encoding='utf-8').read()
print(len(text), 'characters')
print(collections.Counter(json.loads(l)['name'].split('::')[0] for l in text.splitlines()))
" <tmp>/tmp.DwrEgLlbKq/heat.out
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader tests/test_modules.py::test_both_park_readers_read_a_record_alike tests/test_windows.py::test_every_script_is_a_windows_script tests/test_function_heat.py::test_heat_reads_every_factory_module tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
