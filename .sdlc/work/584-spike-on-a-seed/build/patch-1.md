# Patch round 1 on 584: both answers built

Both of the person's answers are now built, and the full gate (`factory.py check 584`) is green on the tree as it stands. I ran no git command and committed nothing.

## D1: the spike skill's write grant is narrowed
- **The grant:** `plugins/factory/skills/spike/SKILL.md` no longer grants plain `Write`. Its one write grant is now `Edit(.sdlc/reports/spikes/*/findings.md)`, the findings path the brief prints. A path rule is written as `Edit(...)`, which Claude Code applies to `Write` as well. That is the form your own settings use.
- **Not tested here:** no test in this repo can show that the live harness lets `Write` through on that rule without a prompt. The first real spike will show it.
- **The skill text:** a fourth rule in Step 2 says that writing any other file asks the person first, and why: a spike reads untrusted text and runs the suite. "Three rules hold" now says "Four".
- **The test:** `test_the_spike_writes_only_its_findings_unasked` checks the skill grants no plain `Write`, `Edit` or `NotebookEdit`, and that its one edit rule names `SPIKES/*/SPIKE_FINDINGS`. It went red first on the old plain `Write` grant.

## D2: a spike row's `why` is fixed words and the exit
- **The fix:** `_spike_row()` no longer copies what `sdlc.py branch-figures` printed. It keeps the command's reason only when it equals one of its two known reasons, which it rebuilds itself from the spike's state: "metrics.transcripts is off", or "no transcript entry is on <branch> since <time>". Any other case writes `sdlc.py branch-figures failed (exit N)`. Its docstring says so.
- **The tests:**
  - The test at `tests/test_factory_spike.py:561`, `test_a_spike_row_holds_only_names_and_numbers`, now checks that `why` holds no path, through a new helper `_no_path`. It rejects an absolute path, the temporary folder, the home folder, the user name and a traceback.
  - A new two-case test, `test_a_spike_row_why_is_fixed_words_and_the_exit`, covers the other ways to get no figures:
    - the command fails and prints a traceback naming the home folder;
    - it exits 0 with a reason of its own that names a path.

    In both cases `why` must equal the fixed words. Both failed on their assertion against the old code, which wrote `can't read /Users/…/x.jsonl`, and both pass now.
- **The docs:** both listings of the row in `plugins/factory/README.md` now say the reason is in fixed words.

## Tests run
- `tests/test_factory_spike.py` with `tests/test_skills.py`: 701 passed.
- `tests/test_factory_spike.py` after `ruff format`: 40 passed.
- The acceptance check *The spike is documented* passes.
- Full gate: green.

- BUILT: D1: the spike skill's plain `Write` grant is replaced by `Edit(.sdlc/reports/spikes/*/findings.md)`, so writing any other file asks the person first; Step 2 says so, and `test_the_spike_writes_only_its_findings_unasked` pins it.
- BUILT: D2: `_spike_row()`'s `why` is one of its two known reasons, which it words itself, or `sdlc.py branch-figures failed (exit N)`, never the command's output; the test at `tests/test_factory_spike.py:561` checks `why` holds no path, and `test_a_spike_row_why_is_fixed_words_and_the_exit` covers a failed run and a reason that names a path.

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_spike.py
$ uv run --quiet --script scripts/sdlc.py accept 584
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 584
```
