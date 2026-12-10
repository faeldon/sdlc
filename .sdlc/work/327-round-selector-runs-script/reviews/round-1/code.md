VERDICT: CHANGES

- CHANGE: [correctness] .sdlc/round-tests.py:316: `_strings()` reads no attribute, so a script path held on a loaded module is missed. `tests/test_autopilot.py:2144` runs `subprocess.run([factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args], …)`, and `starts_script()` returns False for that file. A script change therefore doesn't run it by rule (e), although the intent's first Outcome says a call whose arguments name a script's path selects the file. Read `<module>.FACTORY_SCRIPT` and `<module>.__file__` as a script's path, for example an `ast.Attribute` branch for those two names that returns a value `_names_script()` accepts. Add that shape to `RUNNERS` in `tests/test_round_tests.py`, and re-measure the counts in `notes.md`.

## Notes

- NIT: .sdlc/round-tests.py:339: `joinpath` is in `PATH_CALLS`, but a call's arguments are unioned, never `/`-joined, so `ROOT.joinpath("scripts", "app.py")` and `Path(ROOT, "scripts", "app.py")` are not read as scripts (probed: both False, while the `/` form is True); join them in order, as the `ast.Div` branch does, and add one case {robustness S med}
- NIT: .sdlc/work/327-round-selector-runs-script/notes.md:20: `test_board_browser` is listed as only saying `--script`, but its fixture runs `tests/fixtures/board/build.sh`, which runs `uv run --script sdlc.py gate` (line 67), so rule (e) no longer picks a file that does start a script, through a shell fixture; correct the sentence {docs S low}
- NIT: .sdlc/round-tests.py:311: when `_joined()` hits its 256 guard it stops before the remaining segments, which drops the file name at the end of a path, so "what's kept still widens" is not true; treat the overflow as naming a script, or reword the comment {robustness S low}

**Optional:** an argv built from a parameter is not read. A local `def go(script): subprocess.run([sys.executable, str(script)])` called with a script path returns False. `notes.md` already says this, and the intent's rule doesn't require it, so I haven't asked for a change.

**Done well:**
- The tests cover both sides of the rule, with a case for each item the intent's Outcome lists.
- Name lookup is scoped, so a path assigned in another function doesn't leak into a git call.
- The notes say plainly that the total selection barely shrinks.

**What I ran:**
- I read the round-1 gate record, which passed with exit 0.
- I ran no tests.
- I ran inline, read-only probes that load `.sdlc/round-tests.py` and call `runners()` and `starts_script()` on this repo's test files and on small snippets.
- I used `git diff`, `git status` and `grep`.
