VERDICT: PASS

The README's "`<k>` the next number" and REFERENCE's `R<k>` wording both stay true. The diff fixes `amend_spec()`'s count, so `<k>` is now one past the highest id in any shape. Neither doc contradicts that, and nothing in the diff is something a reader needs and couldn't find quickly.

## Notes
- NIT: plugins/factory/README.md:839: "`<k>` the next number" could say "one past the highest `R<n>` id in `## Requirements`, in any shape". The bug came from the vague wording, so the exact rule is worth stating. {docs S low}
- Done well: the new `REQ_ID_RE` comment and the `amend_spec()` docstring name the shapes and the bug id, so the rule is said once, in the code.
- Read: AGENTS.md (the `amend` mention at line 415), docs/REFERENCE.md (line 2404), plugins/factory/README.md (lines 683 and 836–845), docs/FEATURES.md (line 83), `intent.md`, and the diff of `factory.py` and the tests. I did not read README.md or docs/CONTRIBUTING.md closely. I found no mention of requirement numbering in either with a grep for `amend`.
