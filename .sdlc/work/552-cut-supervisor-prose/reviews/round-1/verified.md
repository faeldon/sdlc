- KEPT: code: C1: plugins/factory/skills/build/seed.md:68: S4 dropped "then the run, as Step 1 shows it", and on a seed the preview puts the intent and Requirements first and cuts at 40 lines. The run's lines, the per-role models among them, can then be cut and never shown, although the closing line says "shown above". Put the step back, printing the uncut run lines when the preview is cut.
- KEPT: test: C2: .sdlc/work/552-cut-supervisor-prose/checks.md: *Orienting keeps its reads and its pointer* greps multi-word phrases one line at a time, so a rewrap of `orienting.md` would fail the check with the words still there. Join the lines and squeeze the spaces first, as *The docs say what orienting holds* does.
- KEPT: docs: C3: plugins/factory/README.md:354: the README says the build shows how far behind the branch was, but the new Step 1 shows `behind` only for a `held` run. Fix the README line, or keep the count in Step 1.

## Notes

- **What I ran:** read-only `git diff`, `git show` and `grep`, plus file reads of the spec, plan, checks, gate record and `factory.py`. I ran no tests and no `checks.md` commands. My first shell call was refused because the machine's slots stayed short, so I read those files directly instead.
- **C1 is narrower than the reviewer said.** The gate, rounds and `max_runs` are still in the question's `details`, behind `show the details`. The per-role models and efforts are only in the preview. I did not render a real Tier 2 seed preview, so how often the cut reaches them rests on reading `seed_preview()`.
- **C2 was listed as `untouched`, but that does not apply.** This change writes `checks.md`, so the problem isn't pre-existing. The check passes today, because each of its phrases sits on one line. I kept it because it says a run would stop on it, and the fix is one line.
- **C3:** neither `build_preview()` nor the new Step 0 text shows the count for a branch that was rebased or fast-forwarded.
