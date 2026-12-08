
Resolved from the code:
- **Is one reading one process?** Not always. The skill and the tests read in process, and only `train --run` reads in a subprocess per step (`_run_loop()` → `_run_one(main, ["train"], main)`). So the memo is a scope around `_train_reading()`, not process-wide.
- **Where do the repeated `rev-parse` calls come from?** Mostly `_rebasing()` and `current_branch()` (`rev-parse --git-path`, four calls between them per change per use), `_landing_commit()` and `_base_command()`'s config read at the base branch, repeated for every change and every key.
- **Do all of the reading's git calls go through `_git`?** No. `landing.py` has 11 direct `subprocess.run(["git", …])` sites, so the design routes the ones a reading reaches through one runner.
- **Which serial-suite figure?** The sum of junit `time` attributes from this repo's own `retro.test_times` command (`.sdlc/config.toml`), which is how the retro's 2,899 s was read. No 48-minute serial run is needed.
- **Which slow tests are in scope?** Six. The intent names five, and the register entry it takes in adds `test_unchanged_checks_run_as_stacked_without_a_stop` (28.2 s), which falls within the intent's "28 to 35 seconds".
- **Nits:** the intent takes in none (two ideas, 2026-11-22-48 and 2026-11-20-50), so the spec has no `Nits taken in:` line.

Left for the person:
- **R2's bound: at most half of today's git count for a driven train of three.** A tighter bound pins more of the gain but may push the build towards the `cat-file --batch` design rejected above. A looser one lets the count creep back up.
- **R8's line: 15 seconds per test on the build's machine.** "Well under 28 to 35" is the intent's phrase, and 15 is my reading of it. Timing lines vary by machine, which is why R8 is a `checks.md` section run once at accept, not a gate test.
- **Who decides a drifted test's removal: the review, or you?** The register entry says the review decides. The spec has the builder record each verdict and the review weigh it, with a test of unclear intent left in and asked about rather than removed (Boundaries, Ask first). Say if you'd rather approve each removal yourself.
