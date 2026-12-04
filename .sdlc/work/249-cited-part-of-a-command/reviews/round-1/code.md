VERDICT: PASS

## Notes

- NIT: `plugins/factory/README.md:299`: the new paragraph leaves a short, ragged line before "A reply with no record…", so the paragraph needs re-wrapping. {style S low}
- Done well:
  - `command_parts()` falls back to the whole command on anything it can't split safely: substitutions, heredocs, a `&`, an open quote.
  - `_part_exit()` keeps the guarantee that a failed `pytest … | tail` is never passed. The tests cover pipelines, `;`, `||`, mixed chains and the exit-masked cases.
  - A whole-command match is judged before any part match.
  - The 248 round-2 `behaviour.md` is pinned as a fixture and reports no evidence problem.
- Correctness: every requirement in the intent has code and a test. I traced `a || b`, `a && b || c`, `a || b && c` and `x; a && b` through `_part_exit()` by hand, and each gave the right answer.
- Contract: `RUNS_THE_CHANGE` is `("behaviour",)`, the exit-lenient role, so `elif role in RUNS_THE_CHANGE: continue` is correct even though the name reads backwards. The no-record fallback (`read_evidence()`) is unchanged.
- Decisions D1–D3 are open defaults and I reviewed against them. I agree with all three.
- Gate: `build/round-1.gate.md` is PASS. I ran no tests myself and relied on the gate's record.
