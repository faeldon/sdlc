DECISION: READY

**Why:** All three outcomes are built and tested: multi-line citations, latest-run judging, and the piped part with its new wording. Each reviewer returned `VERDICT: PASS`, and the gate record is green. The only open items are two cosmetic nits and two notes left for later. Nothing departs from the intent, and no spec or contract is in question.

**Open items**
- NIT (code reviewer, docs reviewer): `plugins/factory/agents/reviewer-behaviour.md:98-99` has a spliced sentence that leaves one line over the wrap width. Rewrap it.
- NIT (code reviewer): say in `_part_exit()`'s docstring that a non-zero exit under `pipefail` is read as the cited stage's own exit.

**Decisions to confirm**
- SETTLED: D1: The intent's Outcome names `set -o pipefail` as one of the two ways to cite a piped command, and the refusal wording follows it. The code reviewer and the behaviour reviewer both confirmed `_pipefail()` follows it, and `test_a_piped_part_says_how_to_cite_it` pins both directions.

**For the person at ship**
- Look first at `_pipefail()`, `_piped()` and `_part_exit()` in `plugins/factory/scripts/factory.py`, then at `_expected_run()` and `_part_run()`, which now decide by place in the record.
- Then look at `cited_commands()` and `_still_open()`, which carry the multi-line reading.
- No published interface is touched.

- IMPACT: patch — the factory's evidence check no longer wrongly refuses correct multi-line, re-run or piped citations. Nobody holding the previous release has to do anything differently.

**Undone items**
- UNDONE: Under `set -o pipefail` a red pipeline is read as each stage's red (263). That is right for a plain citation (it fails either way), but a negated `! X` citation whose pipeline failed in a later stage (`set -o pipefail; X | head`, `head` failing) would pass. No reply has cited one; if one ever does, read a non-zero pipefail exit as telling only for the last stage. → seed: Read a non-zero pipefail exit as telling only for the last stage in a negated citation
- UNDONE: `_pipefail()` counts only a `set` reached unconditionally (every separator before it `;` or none); `cd wt && set -o pipefail && X | tail` is read as no pipefail and refused with the pipe's advice. Conservative on purpose: an `&&` before the `set` could skip it. → dropped: the refusal is deliberate, since an `&&` before the `set` could skip it, and the refusal's advice already says how to cite the command.
