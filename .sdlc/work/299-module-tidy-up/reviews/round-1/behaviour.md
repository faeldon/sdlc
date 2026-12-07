VERDICT: PASS

## Notes

**End-to-end path.** The intent names no single command, so I ran the two things a person would see.

- **A parked change with control characters.** I built a scratch repo whose `runs/parked.md` had ESC, BEL, a C1 CSI and DEL in `RESOURCE:` and `HOLDER:`. `status` exited 0 and printed `parked on db[2J, held by 31mh;`. Neither it nor `status --json` held any of those characters.
- **The heat indicator.** It exited 0 and printed 16,656 characters, under the 20k limit. All eight files, every factory module among them, have 24 rows each (12 functions).

**The board.** I didn't start a server. By reading `scripts/board.py`, its card takes the park from `factory_records.park()`, the same reader `status` uses, so the stripping applies there too.

**Other outcomes.**
- The named tests pass for the control characters in both readers, every script being in the Windows list, and every factory module being in the heat indicator.
- The suite's result is the round 1 gate record: attempt 2 passed. Attempt 1 failed on the line-length test for `AGENTS.md`, which the builder fixed.
- By reading the diff, `_checked_now()` writes the same time format as both lines it replaces, and `text_of()` reads the same way as the three lines it replaces in `specifying()`.
- The host-command sites I found in `factory.py` (check and build, worktree setup, UI serve and shoot) are all named in the `AGENTS.md` paragraph.

**`checks.md`, read and not run:**
- **AGENTS.md names shots among the factory's host commands:** I expect exit 0. The diff adds "`shots`, which starts the base branch's `[ui] serve`", and the check collapses whitespace, so line wrapping doesn't matter.
- **Core's park copies and comment name parking.py:** I expect exit 0. Both `factory_records.py` docstrings and the `sdlc.py` comment hold the expected phrases, each on one line. The old `factory.py`'s `read_park()` wording was replaced.

**Open default.** D1 in `decisions.md` (12 functions per file instead of 15) is the builder's, and I don't raise it again.

## Evidence

$ python3 <tmp>/tmp.apDEsXiEre/e2e.py "$PWD"
$ uv run --quiet --script .sdlc/function-heat.py > <tmp>/tmp.apDEsXiEre/heat.out
$ python3 -c "
import collections, json, sys
text = open(sys.argv[1], encoding='utf-8').read()
print(len(text), 'characters')
print(collections.Counter(json.loads(l)['name'].split('::')[0] for l in text.splitlines()))
" <tmp>/tmp.apDEsXiEre/heat.out
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_a_park_s_control_characters_reach_no_reader tests/test_windows.py::test_every_script_is_a_windows_script tests/test_function_heat.py::test_heat_reads_every_factory_module tests/test_function_heat.py::test_this_repos_rows_stay_under_the_evidence_limit
