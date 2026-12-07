VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:899: the new evidence paragraph says `scripts/evidence.py` is "loaded and bound the same way", but the paragraph that explains that way (`landing.py`'s, line 904) comes after it. The autopilot paragraph above already did this. Moving both below the landing paragraph would fix it, and "beside it" there would need to read "beside `factory.py`". {docs S low}
- NIT: plugins/factory/README.md:360: the rewrapped bullet leaves one line well past the width of the lines around it, from "docstring. A verdict or decision that follows prose" onwards. {docs S low}
- NIT: .sdlc/function-heat.py:36: not a doc, but the retrospective's function-hotspot list names `factory.py` and `landing.py` and not `evidence.py`. The functions that moved, which this change calls the most reworked, would drop out of that indicator. {retro S med}

**Done well**
- The factory README's *Shown, not said* bullet and the `AGENTS.md` sentence now keep only what a person acts on and point to one place for the rules.
- `evidence.py`'s docstring covers every rule the old bullet stated, including the chain-part exit rule, `set -o pipefail`, multi-line and `! ` citations, and the case where no record can be trusted.
- `test_the_docs_point_to_the_evidence_module` stops either doc from naming the module's internal functions again.

**Not raised**
- `docs/CONTRIBUTING.md`'s file table has no row for `evidence.py`. That is the open default D2 in `decisions.md`, and nothing in the table became false.

**What I read**
- **Change files:** `intent.md`, `spec.md`, `plan.md` and `decisions.md`.
- **Diff:** `git status`, the diffs of `AGENTS.md`, the factory README, `landing.py`, `run_state.py`, `test_modules.py` and `test_windows.py`, and the new `evidence.py`. I did not read the `factory.py` diff or the other test diffs line by line.
- **Docs:** `AGENTS.md` as loaded in context. I searched `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for evidence and module references and read the matching sections, not each file end to end. I also read the affected parts of the factory README.
- **Searches:** the removed function names across the factory's agents and skills, `docs/`, `README.md` and `.sdlc/`. No doc that this change had to update still names them.
