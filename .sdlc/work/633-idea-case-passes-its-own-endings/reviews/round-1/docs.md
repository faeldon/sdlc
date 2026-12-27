VERDICT: PASS

No doc in the four I was given (AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md) is made false by this diff. A grep of README.md, docs/ and AGENTS.md for `asks-the-question` and `evals/idea` found no mention of the grader or the case's prompt. The diff touches only `evals/idea/graders/asks-the-question.md`, `evals/idea/prompt.md` and `tests/test_evals.py`, so no command, flag, key, path or default changed. The new test pins the grader to the skill's wording, so nothing further needs saying in a doc.

## Notes
- NIT: docs/CONTRIBUTING.md (*The skills' cases*): docs {docs S low}. The new `test_the_idea_case_passes_both_filing_questions` could be named there as a test that ties a case's grader to the skill's wording. I left it out because the test's docstring already says so.
- Done well: the grader's change is narrow. The test covers both forms of the filing question and still fails the grill offer, as the intent says it should.
- Read: the diff and `git status`, `intent.md` (the other `.sdlc/work/633-idea-case-passes-its-own-endings` files weren't read; this is Tier 1) and AGENTS.md (which was already in context). I only grepped the other docs (README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md). I ran no commands beyond `git` and `grep`.
