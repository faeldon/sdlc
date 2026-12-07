I built 300's three outcomes in this worktree and left them uncommitted. The tests I ran all pass, but the history of 288 and 293 shows the placeholder matching would not have saved either of their mends.

**What 288 and 293 actually did.** The reply and the evidence record are both already written through `_placeholders()` with the same root. So a command run by the main checkout's or a worktree's absolute path already reads `<path-to-clone>/…` on both sides. In their first runs, both reviewers ran a variable and then cited the value it held:
- **288** ran `S=<path>/scripts/sdlc.py; … uv run --quiet --script $S config`, but cited `… <path-to-clone>/.claude/worktrees/288-…/scripts/sdlc.py config`.
- **293** ran `… e2e.py "$PWD"`; its first reply isn't in history any more, so its citation is my inference.

No path matching can read a value back to its variable. So the brief now says to cite the variable as it ran (D1 below).

**Slices built:**
1. **The path placeholder.**
   - `_cloned()` and `WORKTREE_RE` are new in `plugins/factory/scripts/evidence.py`. `_command_key()` now rewrites any worktree path under `.claude/worktrees/` to plain `<path-to-clone>`, on both sides, for a whole command and for each part of one.
   - `evidence_problems()` now reads the reply's citations through `factory._placeholders(text, root)`, as the record was written, so a raw path cited also matches.
   - A `<path-to-clone>` standing for `/opt/…`, `<home>/…` or a sibling folder still never matches.
2. **The negated pipefail.** `_part_exit()`, `_part_run()` and `_expected_run()` now carry a `negated` flag. Under `set -o pipefail`, a non-zero exit no longer tells for a `! X` citation when `X` is an earlier stage of the pipeline. An exit 0 still tells, a last stage's exit is still its own, and a plain citation is read as before.
3. **The brief and the docstring.** `plugins/factory/agents/reviewer-behaviour.md`'s Evidence paragraph now allows `<path-to-clone>` for the main checkout's path or the worktree's, and nothing else. It also says to cite a variable as you ran it (`$S`, `"$PWD"`), never the value it held. The module docstring gains a "Paths (300)" rule and the negated-pipefail rule.

**Tests added:**
- `test_a_placeholder_citation_matches_its_checkouts_run` proves outcomes 1 and 2: worktree and main paths, cited raw, as the placeholder, or as part of a chain, are judged on their run, while other paths still never ran. It was red before the change: "the session never ran it".
- `test_a_negated_pipefail_red_tells_only_the_last_stage` proves outcome 4. It was red before: no problem was found.
- `test_the_behaviour_brief_names_the_placeholder_form` proves outcome 3. It was red before the brief was edited.
- `<path-to-clone>` is added to `test_the_evidence_docstring_holds_the_rules`, and `_cloned` and `WORKTREE_RE` to `EVIDENCE_NAMES`.
- Outcome 5 rests on the existing evidence tests, all still green: 963 passed across the evidence, modules, agent, nothing-local, depth, skills and prompts test files. Ruff check and format are clean on the changed files.

**plan.md** was written before the code. The only change since is the extra names in `tests/test_modules.py`. There is nothing in `notes.md`.

- DECISION: [default] Treat "cite a variable as it ran" in the brief as the fix for what 288 and 293 actually hit, and leave variable expansion unmatched by the check. Going ahead with that unless told otherwise.
  - OPTION: brief only — the reviewer cites what it ran; the check stays exact and can't be fooled by a guessed value
  - OPTION: also expand simple `VAR=value;` assignments in the record before matching — catches 288's shape, but a new parser for shell variables, and a citation could match a value the shell never used
  - WHY: the intent asks that a citation never borrow another command's run, and expanding variables is guesswork about what the shell did
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_modules.py tests/test_factory_agent.py tests/test_nothing_local.py tests/test_factory_depth.py tests/test_skills.py tests/test_prompts.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_modules.py
