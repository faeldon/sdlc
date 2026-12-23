VERDICT: PASS

The change does what the intent says. In a new scratch host repo, a Tier 2 spec whose only `<…>` lines sat inside a code fence showed as `spec` with no `~` in `status`, passed `vet --strict`, and was stamped by `ship`. With the fence markers removed from the same spec, `vet --strict` reported `spec.md is still the template`.

The intent names no command to run end to end, so I used `new`, `status`, `vet --strict` and `ship` on that scratch repo.

- FINDING: `_scaffold_left()` in `scripts/sdlc.py` still reads inside fences. From the code, not from a run: a written spec whose fenced example quotes one of the spec template's own prompt lines word for word would still be refused as `template text left`. The intent's case, placeholder lines of the author's own, is fixed.

## Notes

- **`checks.md`:** this change has none, so there was no check to read.
- **Factory copy:** I did not run `write-spec` itself. `test_the_scaffold_rule_is_sdlc_s_own` passed; it compares `_scaffold()` with `is_unfilled()` on fenced and unfenced texts.
- **`checks.md` template:** `test_is_unfilled_reads_the_checks_template_s_fenced_prompt` passed, so the untouched template still reads as unfilled. That exception is the builder's D1 in `decisions.md`, still open as a default.
- **Suite:** the gate record for round 1 is a PASS with `Scope: round`. I did not run the whole suite.
- **Evidence:** all the commands below were run again for this reply, in a new scratch directory. The last `vet --strict` exits 1 as expected, because the fence markers had been removed.

## Evidence

```
$ mktemp -d
$ S=<tmp>/tmp.oeIegz9wyM; W=<path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; mkdir "$S/host" && cd "$S/host" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W/scripts/sdlc.py" new reopen-drafts --tier 2 --title "Reopen drafts"
$ cd <tmp>/tmp.oeIegz9wyM/host && printf -- '---\nid: 001\nslug: reopen-drafts\ntier: 2\nimpact: patch\nstage: plan\ncreated: 2026-12-23\nupdated: 2026-12-23\norigin: self\n---\n\n# 001 — Reopen drafts\n\n## Problem\n\nA closed draft cannot be reopened.\n\n## Outcome\n\nA closed draft can be reopened.\n\n## Adds or removes\n\nOne command.\n' > .sdlc/work/001-reopen-drafts/intent.md && printf -- '---\nid: 001\nslug: reopen-drafts\nkind: spec\n---\n\n# 001 — Reopen drafts · spec\n\n## Requirements\n\n- R1. `drafts reopen N` prints this layout:\n\n```markdown\n<what the review says overall>\n<each finding on its own line>\n```\n' > .sdlc/work/001-reopen-drafts/spec.md && printf -- '---\nid: 001\nslug: reopen-drafts\nkind: plan\n---\n\n# 001 — Reopen drafts · plan\n\n## Files to change\n\n- `drafts.py`: the command.\n' > .sdlc/work/001-reopen-drafts/plan.md
$ cd <tmp>/tmp.oeIegz9wyM/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py status && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
$ cd <tmp>/tmp.oeIegz9wyM/host && printf '# Findings\n\nBehaviour check: skipped, scratch repo\nDocs review: skipped, scratch repo\n' > .sdlc/work/001-reopen-drafts/findings.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
$ cd <tmp>/tmp.oeIegz9wyM/host && perl -ni -e 'print unless /^```/' .sdlc/work/001-reopen-drafts/spec.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
$ cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence tests/test_sdlc.py::test_is_unfilled_reads_the_checks_template_s_fenced_prompt tests/test_factory_agent.py::test_the_scaffold_rule_is_sdlc_s_own
```
