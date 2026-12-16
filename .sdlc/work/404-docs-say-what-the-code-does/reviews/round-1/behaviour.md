VERDICT: PASS

The spec names no end-to-end command, since this change only edits words. I checked the closest path: the guard's deny reason, which its own tests exercise, and the pinned wording in each edited doc.

## Notes
- The first read-only `cd … && ls` call was refused: "the machine's slots stayed short for 301.4s, so the command didn't run". I read `intent.md` and `checks.md` with the Read tool and ran the later greps and the guard tests without trouble.
- I didn't read the gate record, `build/round-1.gate.md`, so the full-suite result isn't part of my evidence.
- I did not run any `checks.md` command. For each, I ran its pattern as an ad-hoc grep or awk, and each matched.
  1. **REFERENCE.md names the audit vet:** I expect it to pass. None of the three old phrases remain, and `never a \`vet\` problem` is at line 880.
  2. **README risk signals:** I expect it to pass. The normalised text contains `behind` and a person's step.
  3. **README config block:** I expect it to pass. `mode` is at line 921 and `[light]` at line 929, so `mode` comes first.
  4. **checks template note:** I expect it to pass. It contains "already passed only as stacked in its train".
  5. **spec-writer wording:** I expect it to pass. The phrase "naming the test or check that would fail without it" is there.
  6. **REFERENCE.md guard bullet:** I expect it to pass. It contains "reword it so the step's name isn't in command position".
- `scripts/guard.py` changes only the deny reason's text and its docstring. `tests/test_guard.py` now pins "only mentions" and "command position". The decision logic is untouched.
- `plugins/factory/agents/builder.md` carries the same checks-template note as `templates/checks.md`. I take this to be the builder-brief copy that the suite pins.
- `tests/test_guard.py` passes: 114 tests.

## Evidence
$ cd <path-to-clone>/.claude/worktrees/404-docs-say-what-the-code-does && git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) --stat | tail -15; grep -nE '`check` reports|never a `check` problem|^`check`\), that print' docs/REFERENCE.md; grep -n 'never a `vet` problem' docs/REFERENCE.md | head -2

$ cd <path-to-clone>/.claude/worktrees/404-docs-say-what-the-code-does && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'passed on the build as it stands, a person'"'"'s step, a change at least `[land] behind` commits behind the base branch'; awk '/^```toml/{n++} n==1 && /^\[light\]/{l=NR} n==1 && /^mode = "auto"/{m=NR} END{print m, l}' plugins/factory/README.md; tr -s '[:space:]>' ' ' < templates/checks.md | grep -cF 'already passed only as stacked in its train'; grep -cF 'naming the test or check that would fail without it' plugins/factory/agents/spec-writer.md; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'reword it so the step'"'"'s name isn'"'"'t in command position'; git diff HEAD~1 -- scripts/guard.py tests/test_guard.py plugins/factory/agents/builder.md

$ cd <path-to-clone>/.claude/worktrees/404-docs-say-what-the-code-does && uv run --group dev pytest tests/test_guard.py -q -n 0 2>&1 | tail -3
