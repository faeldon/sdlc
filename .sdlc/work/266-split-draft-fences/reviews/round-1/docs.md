Internal behavior fix; no doc names the split rule.

VERDICT: PASS

## Notes
- Done well: the change is internal to `split_draft()`, and its docstring records the new rule and the issue number, so no other doc needs an edit.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, plus the diff and `intent.md`. I grepped README.md, docs/ and the factory README for `split_draft` and `fence`. No doc describes the split rule. The one factory README hit, line 713, is about an unrelated check.
