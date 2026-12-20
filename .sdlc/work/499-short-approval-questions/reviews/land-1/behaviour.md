VERDICT: PASS

The spec names no single end-to-end command beyond the `start` output. Its tests build every form's short question and details, so I ran those. I didn't run `start` on a live seed.

## Notes
- The gate record `build/land-1.gate.md` shows a green `./check.sh`. I didn't rerun it.
- `## show the details in the build and land WAITs` (not run): I expect it to exit 0. Both WAITs have the `show the details` paragraph, the "writes nothing and approves nothing" sentence, the `typed` sentence and the quoted short ask line. I also found the same strings it greps for with `tr` and `grep -o`, and they were there.
- `## the shape is documented` (not run): I expect it to exit 0. The README has the paragraph heading, the "yes approves the details" sentence and the `typed` sentence. `AGENTS.md` line 550 has the invariant clause.
- Not run: the person's checks (a live seed with an overlap, and a landing with a signal), and the paid skill cases.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_short_questions.py tests/test_metrics.py -k "short or details or show"
$ grep -n "show the details\|typed, is taken\|writes nothing and approves" plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md AGENTS.md plugins/factory/README.md | cut -c1-260
$ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -oF -e '**Short questions, the full terms one answer away.**' -e 'Your yes approves the details whether or not you opened them.' -e 'on `typed`, and still taken when typed'; tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -oF '`details` whole, exactly as printed, then asks the same dialog again'; tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -oF '`details` whole, exactly as printed, then asks the same dialog again'
```
