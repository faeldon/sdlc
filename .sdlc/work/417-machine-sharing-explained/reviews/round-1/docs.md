VERDICT: PASS

No doc this diff touches now says something false, and the new page isn't something a reader needs and couldn't find. The diff adds `plugins/factory/MACHINE.md`, one link in `plugins/factory/README.md`'s *One machine budget* bullet and one in `docs/REFERENCE.md`'s *The machine's share*.

## Notes
- NIT: docs/REFERENCE.md:~303: the inserted link wraps onto an overlong line, and the lines after it are ragged. Rewrap the paragraph. {docs S low}
- NIT: plugins/factory/MACHINE.md: the page quotes the strip and `waiting for …` messages as the code prints them today. Change 411 is rewording the strip, so those quotes need checking when 411 lands. {docs S med}
- Done well:
  - MACHINE.md says up front that it defines no rule and that the README and REFERENCE win where they disagree. That keeps the contract in one place.
  - The worked case matches the incident in the intent.
  - Both links are one-way pointers, so no rule text was duplicated into the context docs.
- Read: `AGENTS.md`'s factory paragraph, `intent.md`, the full diff and MACHINE.md.
- Spot-checked: `CAUSE_WORDS` in `scripts/sdlc.py` matches the cause words MACHINE.md gives: `slots full`, `memory pressure`, `cores busy`, `cause unknown`.
- Not checked: I tried to confirm the remaining names in `factory.py`. Those names are `_cpu_busy`, `_waiting_cores`, `fit_weight`, `cpu_reading`, `take_plan`, the `waiting for …` strings and the `machine-*.jsonl` files. The shell call exited 75 twice, after 301s each time. The machine's slots stayed short, so the command didn't run. I didn't retry.
- To settle the unchecked names, grep `factory.py` for the listed names and strings. `./check.sh` also covers tests that cite the docs.
