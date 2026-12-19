VERDICT: PASS

## Notes
- Each requirement has code and a test that would fail without it:
  - `_split()` returns the reason a call was kept whole. `command_parts()` still returns the same parts as before.
  - `_unsplit_run()` and the new `CITED_UNSPLIT` refusal say why a citation inside such a call never ran. The refusal comes only after the old checks, so nothing refused today now passes.
  - The builder, resolver and behaviour agent prompts and the evidence mend prompt carry the "never inside a substitution, a subshell or a background job" sentence. The `tests/prompts` fixtures match.
  - The tests cover all nine reasons and both roles. They also cover a `!` citation, a plain chain that still passes, a partial-word match that keeps the old wording, and the mend cause staying `never-run`.
- The gate record `build/round-1.gate.md` is green.
- This only changes the wording of a refusal and doesn't narrow any reader of agent text, so I didn't ask for tests built from real replies.
- NIT: plugins/factory/agents/reviewer-behaviour.md:143: the new sentence left one line well over the file's ~100-column wrapping; rewrap the paragraph. {style S low}
- NIT: .sdlc/work/473-unsplit-citation-says-why/intent.md: the Outcome puts the tests in `tests/test_evidence.py`, but they went into `tests/test_evidence_record.py`, next to `_parted`. That's the better home, so only the intent text is stale. {docs S low}
- Done well: the refusal names the whole call, the reason and the fix in one line. Reasons are named constants, and the whole-word edge match avoids false attributions.
- Ran in the foreground: `uv run --group dev pytest tests/test_evidence_record.py -q -k "kept_whole or other_citations or never_inside"` gave 4 passed. I didn't run the gate or any `checks.md` section.
