VERDICT: PASS

The end-to-end path is the change's own tests, because the spec names no other command. Those tests passed. Both `checks.md` checks should pass. I read the spec's wording only through `intent.md` and `checks.md`. I didn't open `spec.md` or `factory.py`.

## Notes
- **End-to-end path:** the behaviour is the #369 reproduction, where a READY decision is followed by an answered default and a resumed builder. The `-k` selection ran 12 tests and all passed. That includes the `decision_is_in` and `build_after_the_decision` cases.
- **Gate:** I read `build/round-1.gate.md`. It says `GATE: PASS`, with `./check.sh` exiting 0. I didn't rerun it.
- **Check "The build skill says what an answer after the decision does":** I expect it to pass. Its three phrases each match once inside the `decide` bullet. I ran its `span()` helper as written in `checks.md`, and each grep returned 1.
- **Check "The factory README says what an answer after the decision does":** I expect it to pass. All three README phrases match once each, and each count printed 1.
- **My first span run:** my first run used an awk anchor with the wrong indent (1 space instead of 3), so it printed 0 for the three SKILL.md counts. That was my typo, not a defect in the change. The `decide` bullet starts at line 704 and the `direct` bullet at line 748. The corrected run matches `checks.md`.
- **Bash retries:** two Bash calls (`ls`/`cat`, and one span run) exited 75 because the machine's slots stayed short for about 300 seconds. I reran both, and they ran on the retry.

## Evidence

$ export SDLC_CPUS=2; uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_decisions.py tests/test_factory_loop.py -k "decision_is_in or after_a_restart or build_after_the_decision or 369"

$ S=plugins/factory/skills/build/SKILL.md; span() { awk '/^   - \*\*`decide`\*\*:/{on=1} /^   - \*\*`direct`\*\*:/{on=0} on' $S | tr -s '[:space:]' ' '; }; span | grep -c 'An answer after the decision.'; span | grep -cF '`decided` refuses once `decision.md` is in'; span | grep -cF '`/sdlc-factory:decide <NNN>` asks that line'

$ S=plugins/factory/skills/build/SKILL.md; span() { awk '/^ - \*\*`decide`\*\*:/{on=1} /^ - \*\*`direct`\*\*:/{on=0} on' $S | tr -s '[:space:]' ' '; }; span | grep -c 'An answer after the decision.'; span | grep -cF '`decided` refuses once `decision.md` is in'; span | grep -cF '`/sdlc-factory:decide <NNN>` asks that line'; for p in "A default you answer after the approver's decision never resumes the builder" "A builder report written after the approver's decision is a \`stop\` too" 'its way out is `/sdlc:ship <NNN>`'; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "$p"; done

$ grep -n 'decided` refuses\|An answer after the decision\|decide <NNN>` asks that line' plugins/factory/skills/build/SKILL.md

$ grep -n '`decide`\*\*\|`direct`\*\*' plugins/factory/skills/build/SKILL.md

$ ls .sdlc/work/406-no-build-after-the-decision-goes-unreviewed/
