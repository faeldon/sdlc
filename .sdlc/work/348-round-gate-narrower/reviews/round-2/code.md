VERDICT: CHANGES

- CHANGE: [correctness] .sdlc/round-tests.py:618: `_arguments()` resolves a passed name only when it is the caller's own parameter. A caller's local or loop variable is kept as a bare name and then looked up in the helper's scope, where it doesn't exist, so the folder reads as scratch. With `def _f(d): d.glob("*.md")`, `lists()` returns False for `skills/ship/SKILL.md` in three cases: `d = ROOT / "skills" / "ship"; _f(d)`, `for d in (ROOT / "skills").iterdir(): _f(d)`, and `r = ROOT; _f(r)`. This leaves the kept parameter fix incomplete, and R3 says a folder is read through the names its scope assigns. Fix: when a passed `Name` is assigned in the calling function, replace it with that function's `_assigned()` values, recursively and guarded by `seen`. Add a local-variable case and a loop-variable case to the listing tests. I found no test in this repo that does this today.

## Notes

**Kept changes:** apart from the gap above, the rework does what was kept: the guide edit reaching `test_feature_map.py`, the three listing shapes, the source readers (including loose comments and the `parking.py` case), and the added tests.

**Nits**
- NIT: tests/test_round_tests.py:915: `PROSE_CAP` is compared after removing this test file, so the pinned figure is one below what the selector really picks; say so in D1 or count it {tests S low}
- NIT: .sdlc/round-tests.py:627: `os.path.join(ROOT, "docs")` reads as a scratch folder, so `os.listdir` on it lists nothing; handle `os.path.join` like `joinpath` {robustness S low}
- NIT: .sdlc/round-tests.py:844: `reads_source()` counts `open(path)` but not `path.open()`, so a test reading a script that way is not a source reader; I saw no such test today {robustness S low}
- NIT: .sdlc/round-tests.py:1016: `lists()` re-parses every test file for every changed path; `select()` took 5.0s for one doc path and 17.9s for six, so parse each test once and reuse it {refactor S low}

For the first two nits: `plan.md` and the test's comment now say this file isn't counted, but D1 still doesn't. The `os.path.join` case still returns False.

**Done well**
- The unreadable cases in `_folders()` and `_exact()` now widen to any depth under the known base, and placing `ROOT` by depth lets the root-only case be tested.
- The source-reader rule is its own function, `reads_source()`, and is tested on both a scratch repo and this one.

**What I ran**
- I read the round 2 gate record: `./round-check.sh`, `Scope: round`, PASS. I ran neither the gate nor any test.
- I used `git diff`, `git status`, `grep` and short Python probes that called `lists()`, `select()` and the `HEAD` version of the selector.
- One probe ran past the foreground limit and was moved to the background automatically. I waited for it to finish.
- The probe scripts were in `/tmp` and are removed. I changed nothing in the worktree.
