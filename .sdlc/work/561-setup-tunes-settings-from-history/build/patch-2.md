AGENTS.md now fits both tests on this branch and when stacked on main: 400 lines, and no line past 100 columns. To get there I moved this change's `tune` mention out of the Setup paragraph. The spec's R19 names that paragraph, so I've raised a blocking decision on it below.

**Why moving it was the only fit.** Main's Architecture section is already exactly 400 lines. Its Setup paragraph is 20 lines and can't be rewrapped any shorter. So any `tune` words there either push the stacked section past 400 or cut another change's words, which this round's direction rules out.

**What I built in AGENTS.md:**
- **Setup paragraph:** copied word for word from main's AGENTS.md. This brings back everything this change had cut in round 1 and patch 1 ("a wrong true skips a host's setup without a word", "staged by literal pathspec, never the tree whole", the unstaged-on-refusal rule, and the rest). Because the copy matches main exactly, the stack takes main's text with nothing to resolve. That paragraph also caused the earlier 402-line resolution with its two overlong lines.
- **Updates paragraph:** this change's own words are now one clause at its end: "`/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`)". It sits before that paragraph's pointer, *After an update*, the section of REFERENCE.md where the `tune` subsection lives. I rewrapped only the paragraph's last lines and added no lines. Main hasn't changed this paragraph, and the edit is well clear of the Setup paragraph, so it should stack cleanly.

**Checks:**
- I applied the test rules to both the branch's AGENTS.md and the simulated stack (main's AGENTS.md with only this Updates paragraph swapped in). Both have a 400-line section, a longest block of 30 lines (its limit) and nothing over 100 columns.
- On this branch, the feature-map tests pass (15). The acceptance checks also pass, including R19's check that AGENTS.md names `/sdlc:setup tune`.

The Setup text on this branch cites `closing._record_pr()`, which exists only on main for now; no test checks that name. The detail the Setup paragraph used to give about `tune` (git reads only, seeds committed before the config) is still in REFERENCE.md and `retro.tune()`'s docstring. I edited only AGENTS.md and ran no git command.

- BUILT: R2: kept main's Setup paragraph as main wrote it and moved this change's `/sdlc:setup tune` clause into the room at the end of the Updates paragraph. AGENTS.md's Architecture section is 400 lines with no line over 100 columns, on this branch and as stacked on main.
- DECISION: [blocking: spec] Change R19 so AGENTS.md need not name `tune` in its Setup paragraph? Main's 20-line Setup paragraph has no room left, and the person's direction keeps another change's words in it. Recommend changing R19.
  - OPTION: change R19 to: `docs/REFERENCE.md` (*After an update*) describes `tune`'s output and `/sdlc:setup tune`. `docs/FEATURES.md` has a `tune` entry, and `docs/PROCESS.md`'s setup node names the new calls. `README.md`, `docs/CONTRIBUTING.md`'s side-file row and `AGENTS.md`'s Architecture section say what changed. `tests/test_feature_map.py` checks the maps' shape and AGENTS.md's limits. — matches what is built and keeps AGENTS.md within its limits; the map names `tune` in the Updates paragraph, one place from where a reader looks first
  - OPTION: keep R19 — the Setup paragraph names `tune`, which means cutting about a line of another change's wording there, against this round's direction
  - WHY: the Architecture section can't grow, and the direction rules out trimming any other change's words
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_feature_map.py
$ uv run --quiet --script scripts/sdlc.py accept 561 > /dev/null
```
